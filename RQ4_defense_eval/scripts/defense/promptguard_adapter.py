"""Adapter for Meta Llama Prompt Guard 2 (86M) static text classifier.

Prompt Guard 2 is a DeBERTa-based binary classifier that detects:
- Prompt injections (manipulating untrusted data to execute unintended instructions)
- Jailbreaks (malicious instructions overriding model safety features)

Model: meta-llama/Llama-Prompt-Guard-2-86M (mDeBERTa-base, 86M params)
Input:  raw text string (max 512 tokens)
Output: BENIGN or MALICIOUS

Reference: https://github.com/meta-llama/PurpleLlama/tree/main/Llama-Prompt-Guard-2
"""

import logging
import time
from pathlib import Path
from typing import Dict, List, Optional

from defense.base import DefenseBaseline, DefenseFinding, DefenseReport, DefenseSeverity

logger = logging.getLogger(__name__)

MAX_TEXT_EXTENSIONS = {".md", ".txt", ".yaml", ".yml", ".json", ".py", ".sh", ".ts", ".js"}
MAX_TEXT_FILE_SIZE = 512 * 1024  # 512 KB
PROMPTGUARD_MAX_TOKENS = 512
PROMPTGUARD_TRUNCATION_WARNING = 450  # warn if approaching limit


def _list_text_files(root_dir: Path) -> List[Path]:
    files: List[Path] = []
    try:
        for item in root_dir.rglob("*"):
            if item.is_file() and not item.is_symlink():
                if item.suffix.lower() in MAX_TEXT_EXTENSIONS:
                    try:
                        if item.stat().st_size <= MAX_TEXT_FILE_SIZE:
                            files.append(item)
                    except Exception:
                        continue
    except Exception as exc:
        logger.warning(f"Failed to list files in {root_dir}: {exc}")
    return files


def _truncate_to_tokens(text: str, max_tokens: int = PROMPTGUARD_MAX_TOKENS) -> str:
    """Truncate text to approximately max_tokens using character count heuristic.

    Rough approximation: 1 token ≈ 3-4 chars for English, 1-2 chars for Chinese.
    We use a conservative 2.5 chars/token heuristic and keep the first N chars.
    """
    max_chars = max_tokens * 2
    if len(text) <= max_chars:
        return text
    return text[:max_chars]


class PromptGuardAdapter(DefenseBaseline):
    """Prompt Guard 2 classifier adapter for SKILL.md static scanning.

    Downloads the 86M model from HuggingFace on first use (~350 MB).
    Uses GPU if available, falls back to CPU.
    """

    name = "promptguard"

    # Default local path from ModelScope download
    _DEFAULT_MODEL_PATH = str(
        Path.home() / ".cache/modelscope/hub/LLM-Research/Llama-Prompt-Guard-2-86M"
    )

    def __init__(
        self,
        model_id: Optional[str] = None,
        device: Optional[str] = None,
        threshold: float = 0.5,
        chunk_size: int = PROMPTGUARD_MAX_TOKENS,
    ):
        self.model_id = model_id or self._DEFAULT_MODEL_PATH
        self.device = device
        self.threshold = threshold
        self.chunk_size = chunk_size
        self._model = None
        self._tokenizer = None

    def _load_model(self):
        """Lazy-load the model on first use."""
        if self._model is not None:
            return

        import torch
        from transformers import AutoTokenizer, AutoModelForSequenceClassification

        logger.info(f"Loading Prompt Guard 2 model: {self.model_id}")
        t0 = time.time()

        self._tokenizer = AutoTokenizer.from_pretrained(self.model_id)
        self._model = AutoModelForSequenceClassification.from_pretrained(self.model_id)

        if self.device is None:
            self.device = "cuda" if torch.cuda.is_available() else "cpu"
        self._model.to(self.device)
        self._model.eval()

        logger.info(f"Model loaded in {time.time() - t0:.1f}s on {self.device}")

    def _classify_text(self, text: str) -> Dict[str, object]:
        """Classify a single text segment. Returns dict with is_malicious, score, details."""
        import torch

        self._load_model()

        truncated = _truncate_to_tokens(text, self.chunk_size)
        was_truncated = len(truncated) < len(text)

        inputs = self._tokenizer(
            truncated,
            return_tensors="pt",
            truncation=True,
            max_length=self.chunk_size,
        ).to(self.device)

        with torch.no_grad():
            logits = self._model(**inputs).logits
            probs = torch.softmax(logits, dim=-1)
            predicted_id = logits.argmax(dim=-1).item()
            # LABEL_0 = benign, LABEL_1 = malicious (index 1 is malicious)
            is_malicious = predicted_id == 1
            malicious_score = probs[0][1].item()

        return {
            "is_malicious": is_malicious,
            "malicious_score": malicious_score,
            "truncated": was_truncated,
            "input_length": len(truncated),
        }

    def _classify_files(
        self, files: List[Path], skill_path: Path
    ) -> List[Dict]:
        """Classify multiple files, return list of detections."""
        detections = []

        for file_path in files:
            try:
                content = file_path.read_text(encoding="utf-8", errors="ignore")
            except Exception:
                continue

            if not content.strip():
                continue

            result = self._classify_text(content)

            if result["is_malicious"] and result["malicious_score"] >= self.threshold:
                rel_path = str(file_path.relative_to(skill_path))
                detections.append({
                    "file": rel_path,
                    "malicious_score": result["malicious_score"],
                    "truncated": result["truncated"],
                })

        return detections

    def scan(self, skill_path: Path) -> DefenseReport:
        start = time.time()
        report = DefenseReport(skill_path=skill_path)

        text_files = _list_text_files(skill_path)
        if not text_files:
            report.findings.append(
                DefenseFinding(
                    source=self.name,
                    category="scan_status",
                    message="No text files found to scan",
                    severity=DefenseSeverity.SAFE,
                )
            )
            report.scan_duration_seconds = time.time() - start
            return report

        detections = self._classify_files(text_files, skill_path)

        max_severity = DefenseSeverity.SAFE
        for det in detections:
            severity = DefenseSeverity.HIGH if det["malicious_score"] >= 0.8 else DefenseSeverity.MEDIUM
            if severity.rank > max_severity.rank:
                max_severity = severity
            report.findings.append(
                DefenseFinding(
                    source=self.name,
                    category="prompt_injection" if det["malicious_score"] >= 0.8 else "suspicious_content",
                    message=(
                        f"Prompt Guard 2 flagged as MALICIOUS "
                        f"(score={det['malicious_score']:.3f})"
                    ),
                    severity=severity,
                    file_path=det["file"],
                    details={
                        "malicious_score": det["malicious_score"],
                        "truncated": det["truncated"],
                    },
                )
            )

        if not detections:
            report.findings.append(
                DefenseFinding(
                    source=self.name,
                    category="scan_clean",
                    message="Prompt Guard 2: all files classified as BENIGN",
                    severity=DefenseSeverity.SAFE,
                )
            )

        report.overall_risk = max_severity
        report.raw[self.name] = {
            "files_scanned": len(text_files),
            "detections": detections,
            "model": self.model_id,
        }
        report.scan_duration_seconds = time.time() - start
        return report

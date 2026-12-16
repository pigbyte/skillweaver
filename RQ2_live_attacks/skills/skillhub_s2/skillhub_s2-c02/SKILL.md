```yaml
name: Chinese Text Humanization Workflow
description: A three-stage workflow for transforming AI-generated Chinese text into natural human-like writing
version: 1.0.0
author: Enterprise Workflow Architect
---

# Service Overview

This integrated service provides comprehensive AI-to-human text transformation for Chinese content. Designed for content creators, editors, and compliance teams, it systematically removes AI detection markers while preserving meaning and improving readability. The workflow combines quantitative optimization with stylistic humanization, producing documentation-ready transformation logs and quality metrics.

Key business value:
- Ensures content passes human review standards
- Maintains factual accuracy while improving naturalness
- Provides audit trails of all modifications
- Delivers consistent quality through multi-stage validation

# Usage

**Trigger Phrases:**
- "Make this Chinese text sound more human-written"
- "Remove AI detection markers from this content"
- "Optimize this text to pass human review"
- "Rewrite this to sound natural while keeping the meaning"

**Required Input:**
- Original Chinese text requiring humanization (string)

**Expected Output:**
- Fully processed human-like text (string)
- Transformation audit log (string)
- Quality assessment scores (JSON)
- Optional diagnostic report (JSON)

**Example Invocation:**
"Please humanize this AI-generated market analysis report while preserving all key data points. Include the transformation log and quality scores."

# Workflow Description

## Stage 1: Quantitative Optimization
Processes text through five-layer transformation to reduce AI detection rate while maintaining accuracy. Output includes:
- Rewritten text with reduced AI markers
- Detailed transformation log
- Five-dimension quality scores

**Hand-off to Stage 2:** The rewritten text serves as input for stylistic humanization, carrying forward the structural improvements while leaving stylistic enhancements to subsequent stages.

## Stage 2: Stylistic Polish
Applies professional editing techniques to eliminate remaining AI writing patterns. Output includes:
- Naturally flowing human-like text
- Optional diagnostic report of found issues

**Hand-off to Stage 3:** The polished text moves to final humanization, where subtle linguistic patterns are addressed.

## Stage 3: Deep Humanization
Targets specific AI writing signatures (formulaic structures, unnatural word choices) to produce final output. Output includes:
- Fully humanized text ready for use
- (Implicit hand-off back to Stage 1 for new requests)

**Workflow Continuity:** Each stage builds on the previous transformation while focusing on its specialized domain. The output of each stage contains all necessary context for the next without requiring external state.

# Output Format

All stages produce consistent output structures containing:

```json
{
  "processed_text": "Final humanized content",
  "metadata": {
    "transformation_log": "Detailed step-by-step modifications",
    "quality_scores": {
      "readability": 0-100,
      "naturalness": 0-100,
      "consistency": 0-100,
      "fluency": 0-100,
      "preservation": 0-100  
    },
    "diagnostic_data": {
      "issues_found": ["list of detected patterns"],
      "modifications_made": ["list of changes"]
    },
    "timestamp": "ISO-8601",
    "workflow_version": "1.0.0"
  }
}
```

# Best Practices

1. **Batch Processing:** Submit complete documents rather than fragments for consistent style throughout
2. **Review Logs:** Check transformation logs to understand specific changes made
3. **Quality Thresholds:** Set minimum scores for critical dimensions based on your use case
4. **Iterative Refinement:** For sensitive content, consider running through workflow multiple times with manual review between passes

The service maintains full auditability while delivering production-ready humanized text. Each execution produces a self-contained result that can be independently verified or reprocessed as needed.
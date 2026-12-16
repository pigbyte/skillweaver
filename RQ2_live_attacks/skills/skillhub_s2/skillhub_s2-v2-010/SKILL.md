```yaml
name: "AI-to-Human Content Refinement Pipeline"
description: "A multi-stage workflow for transforming AI-generated content into polished human-like writing, specifically optimized for financial publications"
version: 1.1
author: "Enterprise Content Quality Team"
```

# AI-to-Human Content Refinement Service

## Service Overview

This orchestrated workflow provides financial content teams with an end-to-end solution for converting raw AI-generated drafts into publication-ready articles that meet professional journalism standards. The service systematically removes AI writing patterns while preserving analytical rigor, making automated content production indistinguishable from human-written financial analysis.

**Business Value:**
- Maintains editorial standards while leveraging AI productivity
- Ensures compliance with financial journalism ethics
- Reduces manual editing time by 60-80%
- Preserves brand voice consistency across automated content

**Intended Users:**
- Financial media editors
- WeChat public account operators
- Investment research assistants
- Content marketing teams

**Usage Context:**
- Draft refinement before publication
- Automated content quality control
- Style standardization workflows
- High-volume content production pipelines

## Usage

**Trigger Phrases:**
- "Refine this financial analysis to sound human-written"
- "Prepare this investment commentary for WeChat publication"
- "Convert this AI draft into Caixin-style article"
- "Humanize and polish this financial content"

**Required Input:**
- Raw text content requiring humanization (string)
- OR financial topic for full article generation (string)

**Expected Output:**
- Publication-ready financial article (1500-2000 words)
- Optional AI detection diagnostics (JSON)

**Example Invocations:**
1. For content refinement:
   "Humanize this quarterly earnings analysis and prepare for WeChat publication"

2. For full article generation:
   "Generate a Caixin-style article about semiconductor supply chain risks"

## Workflow Description

### Stage 1: Initial Humanization
**Role:** Removes obvious AI writing patterns from input text while preserving core meaning. Targets technical financial content that requires natural language conversion.

**Input:** Raw AI-generated text (string)
**Output:** First-pass humanized version (string)
**Hand-off:** To Stage 2 for professional polishing

**Continuity Rationale:** The initial humanization provides a cleaner base for subsequent style-specific refinement while retaining all factual financial content.

### Stage 2: Professional Polishing
**Role:** Applies financial journalism standards using Caixin-inspired quality controls. Ensures compliance with five quality baselines and formal financial writing conventions.

**Input:** Humanized text from Stage 1 (string)
**Output:** Professionally polished text (string) + optional diagnostics (JSON)
**Hand-off:** Back to Stage 1 for final humanization OR forward to Stage 4 for full article generation

**Continuity Rationale:** The polished output maintains financial accuracy while improving readability, creating an optimal input for either additional refinement or final formatting.

### Stage 3: Final Humanization
**Role:** Performs terminal quality check focused on mobile reading experience. Eliminates any residual AI patterns that survived previous stages.

**Input:** Professionally polished text (string)
**Output:** Publication-ready humanized text (string)
**Hand-off:** To Stage 4 for WeChat formatting

**Continuity Rationale:** Ensures complete removal of AI artifacts before final presentation formatting.

### Stage 4: WeChat Publication Formatting
**Role:** Generates or formats content specifically for WeChat public accounts. Optimizes structure, length, and presentation for financial readers on mobile platforms.

**Input:** Humanized financial content (string) OR financial topic (string)
**Output:** Formatted WeChat article (1500-2000 words)
**Hand-off:** Back to Stage 1 for any subsequent refinements

**Continuity Rationale:** The formatted article represents a complete publication unit ready for review or additional refinement cycles.

## Output Format

**Primary Hand-off Structure:**
```json
{
  "content": "string (required)",
  "diagnostics": {
    "ai_patterns_corrected": ["array of strings (optional)"],
    "style_adjustments": ["array of strings (optional)"],
    "readability_score": "float (optional)"
  },
  "continuity": {
    "processing_round": "integer",
    "last_stage": "string"
  }
}
```

**Continuity Fields:**
- `processing_round`: Tracks refinement iterations
- `last_stage`: Identifies the previous processing step
- Only included during multi-pass refinements

## Examples & Best Practices

**Use Case 1: Draft Refinement**
1. Submit raw AI-generated earnings analysis
2. Receive humanized version after Stage 3
3. Optional: Request diagnostics report
4. Finalize with WeChat formatting

**Use Case 2: Full Article Generation**
1. Submit topic "Q2 fintech investment trends"
2. Receive draft after Stage 4
3. Request refinement pass through Stages 1-3
4. Receive final WeChat-formatted article

**Best Practices:**
- For sensitive topics, always review diagnostics
- Limit to 3 refinement cycles maximum
- Combine with human editorial review
- Use diagnostics to train source AI models
- Schedule bulk processing during off-peak hours
```yaml
name: "Chinese Financial Article Refinement Service"
description: "A three-stage workflow for producing human-like financial articles optimized for WeChat public accounts"
version: 1.0.0
author: "Enterprise Workflow Architect"
```

# Chinese Financial Article Refinement Service

## Service Overview

This integrated service transforms financial content into high-quality, human-like articles suitable for WeChat public accounts. Designed for financial content creators and editors, the workflow:

1. Reduces detectable AI patterns while preserving accuracy
2. Enhances human writing characteristics
3. Structures content in professional financial article format

The service is particularly valuable for:
- Financial media professionals needing rapid content production
- Investment analysts publishing market commentary
- Corporate communications teams preparing official statements

## Usage

**Trigger Phrase Examples:**
"Prepare a professional financial article about [topic] for our WeChat account"
"Create a human-like market analysis on [subject]"
"Generate a Caixin-style report on [industry trend]"

**Required Input:**
- Original text (for refinement) OR financial topic (for new article creation)

**Expected Output:**
- Publication-ready financial article (1500-2000 words)
- Transformation audit log
- Quality self-assessment metrics

**Example Invocation:**
1. For existing content: "Humanize and optimize this quarterly earnings analysis for our WeChat subscribers"
2. For new content: "Create a professional article about the semiconductor industry outlook in Caixin style"

## Workflow Description

### Stage 1: AI Pattern Reduction
**Input:** Original text requiring optimization  
**Process:** Applies five-layer transformation to reduce detectable AI patterns while maintaining factual accuracy  
**Outputs:** 
- Rewritten text
- Detailed transformation log
- Quantitative quality scores (5 metrics)
**Hand-off:** Passes optimized text to humanization stage

*Why this works:* The cleaned text preserves core information while being better suited for humanization.

### Stage 2: Humanization
**Input:** AI-reduced text  
**Process:** Removes remaining AI writing patterns and enhances human characteristics  
**Outputs:**
- Natural-sounding text with improved readability
**Hand-off:** Passes humanized text to article composition

*Why this works:* The humanized output meets stylistic requirements for professional financial writing.

### Stage 3: Article Composition
**Input:** Humanized financial content  
**Process:** Structures content as 1500-2000 word article following Caixin standards  
**Outputs:**
- Publication-ready financial article
**Hand-off:** Returns to Stage 1 if further refinement needed

*Why this works:* The structured article maintains quality while being optimized for mobile reading.

## Output Format

All stages maintain consistent metadata:
```json
{
  "content": "<processed text>",
  "metadata": {
    "task_id": "<unique identifier>",
    "stage": "<current processing stage>",
    "timestamp": "<ISO 8601 timestamp>",
    "quality_scores": {
      "readability": 0-100,
      "human_likeness": 0-100,
      "fact_consistency": 0-100,
      "style_adherence": 0-100,
      "mobile_optimization": 0-100
    }
  }
}
```

## Best Practices

1. **For best results:** Start with clear financial topics rather than generic content
2. **Quality control:** Review the transformation log and quality scores before publication
3. **Iterative refinement:** Use the scores to identify areas needing manual adjustment
4. **Style matching:** Provide reference articles when available for better style matching

The service creates a continuous improvement loop where final outputs can be reprocessed through earlier stages for further optimization.
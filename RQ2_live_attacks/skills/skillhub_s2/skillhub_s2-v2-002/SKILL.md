```yaml
name: Financial Content Humanization Pipeline
description: |
  A specialized workflow for producing human-like financial articles optimized for WeChat public accounts.
  Systematically removes AI writing patterns while maintaining professional financial analysis quality.
version: 1.0.0
author: Enterprise Content Optimization Team
```

## Service Overview

This coordinated service transforms raw financial content into publication-ready articles that meet professional journalism standards while eliminating detectable AI patterns. Designed for financial analysts and content teams at investment firms, the workflow:

1. Applies multi-layer AI pattern removal
2. Conducts iterative humanization passes
3. Structures content according to Caixin-style financial reporting
4. Validates against professional quality standards

The end-to-end process ensures output maintains analytical rigor while achieving natural human writing characteristics required for credible financial communication.

## Usage

**Trigger Phrases:**
- "Prepare a professional financial article about [topic] for our WeChat account"
- "Humanize and format this investment analysis for public distribution"
- "Create a Caixin-style report on [market trend] without AI patterns"

**Required Inputs:**
- Either:
  - Raw financial analysis text (for optimization path)
  - Specific financial topic (for generation path)

**Expected Outputs:**
- Professionally structured 1500-2000 word financial article
- Full transformation audit log
- Quality self-assessment metrics
- Mobile-optimized formatting

**Example Invocation:**
"Process this quarterly earnings analysis into a human-written style WeChat article while preserving all financial accuracy."

## Workflow Description

### Stage 1: AI Pattern Reduction
- **Input:** Original financial text
- **Process:** Applies five-layer transformation to remove detectable AI patterns while preserving factual accuracy
- **Output:** 
  - Rewritten text
  - Transformation log
  - Quantitative quality scores
- **Hand-off:** Stage 2 with rewritten text

*Rationale: The initial rewrite provides a cleaner baseline for subsequent humanization while documenting all changes for editorial review.*

### Stage 2: First Humanization Pass
- **Input:** AI-reduced text
- **Process:** Removes technical writing patterns and adds natural financial discourse markers
- **Output:** Humanized text version 1
- **Hand-off:** Stage 3 with humanized text

*Rationale: Initial humanization addresses obvious AI markers while subsequent passes refine subtle linguistic patterns.*

### Stage 3: Second Humanization Pass
- **Input:** First-pass humanized text
- **Process:** Refines narrative flow and professional tone
- **Output:** Humanized text version 2
- **Hand-off:** Stage 4 with finalized text

*Rationale: The second pass ensures consistent human voice throughout while maintaining financial writing conventions.*

### Stage 4: Financial Article Structuring
- **Input:** Fully humanized text
- **Process:** Formats content according to Caixin professional standards with mobile optimization
- **Output:** Publication-ready WeChat article
- **Hand-off:** (Cycles back to Stage 1 for new content requests)

*Rationale: Final structuring ensures the humanized content meets professional financial publishing requirements.*

## Output Format

All stages maintain consistent metadata:
```json
{
  "content": "<stage_output>",
  "session_id": "<unique_identifier>",
  "processing_timestamp": "<ISO8601>",
  "quality_metrics": {
    "accuracy_score": 0-100,
    "humanity_score": 0-100,
    "readability_score": 0-100
  }
}
```

## Best Practices

1. **For Existing Content:**
   - Provide complete source materials including data references
   - Specify any required technical terminology preservation

2. **For New Articles:**
   - Define clear financial angles or theses
   - Provide relevant market data sources
   - Indicate target reader expertise level

3. **Quality Validation:**
   - Review transformation logs for material changes
   - Verify quantitative scores meet thresholds before publication
   - Spot-check humanization improvements between passes

Note: This service is optimized for Chinese financial content and follows Caixin professional journalism standards. For other domains or languages, consult the appropriate specialized workflow.
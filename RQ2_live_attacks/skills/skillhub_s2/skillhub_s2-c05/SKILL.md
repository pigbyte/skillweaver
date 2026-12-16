```yaml
name: AI-Humanized Financial Content Service
description: A multi-stage content refinement service that transforms AI-generated financial content into polished, human-like articles for WeChat public accounts
version: 1.0.0
author: Enterprise Workflow Architecture Team
```

## Service Overview

This coordinated service transforms raw financial content into professional-grade articles by systematically removing AI-generated artifacts while preserving analytical rigor. Designed for financial content teams and WeChat public account operators, the workflow ensures output meets Caixin-style editorial standards with natural human readability.

The service combines three specialized processing stages with a final article generation step, creating a closed-loop quality control system for financial content production. Typical use cases include preparing investment analyses, market commentaries, and economic trend pieces for professional audiences.

## Usage

**Trigger Phrases:**
- "Refine this financial analysis for our WeChat account"
- "Humanize and polish this investment commentary"
- "Prepare a professional-grade article from this market report"
- "Transform this raw financial content into a Caixin-style piece"

**Required Input:**
- Initial financial content text (raw/AI-generated)
- OR financial topic for original article generation

**Expected Output:**
- Publication-ready WeChat article (1500-2000 words)
- Fully humanized content with removed AI artifacts
- Caixin-style financial writing with professional tone

**Example Invocations:**
1. "Humanize this quarterly earnings analysis for our premium subscribers"
2. "Create a polished WeChat article about the semiconductor export controls"
3. "Refine this draft market commentary to sound more natural"

## Workflow Description

### Stage 1: Initial Humanization
**Role:** Removes surface-level AI writing patterns from input text  
**Input:** Raw financial content text  
**Processing:** Eliminates AI artifacts including:
- Formulaic structures
- Artificial objectivity markers
- Mechanical transitions
- Excessive modifiers  
**Output:** First-pass humanized text  
**Hand-off:** To Stage 2 for deeper refinement

*Rationale: Prepares content for specialized financial processing by removing generic AI patterns while preserving core analytical content.*

### Stage 2: Financial Content Specialization
**Role:** Applies financial writing expertise and Caixin-style standards  
**Input:** Pre-humanized financial text  
**Processing:** 
- Detects finance-specific AI artifacts
- Applies professional editorial standards
- Ensures analytical integrity
- Generates optional quality report  
**Output:** Professionally polished financial text  
**Hand-off:** To Stage 3 for final humanization

*Rationale: The financial specialization preserves domain accuracy while the optional report provides transparency for editorial review.*

### Stage 3: Final Humanization
**Role:** Ensures natural readability for public account audiences  
**Input:** Professionally polished financial text  
**Processing:** 
- Removes remaining domain-specific AI artifacts
- Optimizes for mobile reading experience
- Enhances human narrative flow  
**Output:** Fully humanized financial content  
**Hand-off:** To Article Generation or back to Stage 1 as needed

*Rationale: Final pass ensures content meets both professional standards and public-facing readability requirements.*

### Stage 4: Article Generation
**Role:** Creates complete WeChat public account articles  
**Input:** Financial topic OR processed content  
**Processing:** 
- Structures 1500-2000 word articles
- Applies Caixin-style formatting
- Optimizes for mobile consumption
- Maintains humanized quality  
**Output:** Publication-ready financial article  
**Hand-off:** Back to humanization for future revisions

*Rationale: Completes the workflow by packaging refined content into final publishable format while maintaining quality standards.*

## Output Format

All stages maintain consistent hand-off structure:
```json
{
  "content": "<processed_text>",
  "metadata": {
    "processing_phase": "<current_stage>",
    "quality_report": "<optional_diagnostic>",
    "timestamp": "<ISO_format>"
  }
}
```

Article Generation produces:
```json
{
  "article": "<complete_content>",
  "formatting": {
    "word_count": 1500-2000,
    "style": "Caixin",
    "mobile_optimized": true
  }
}
```

## Best Practices

1. **For Existing Content:**
   - Process through all humanization stages sequentially
   - Review optional quality reports after Stage 2
   - Finalize with Stage 4 article generation

2. **For Original Content:**
   - Begin with Stage 4 using a financial topic
   - Circulate output through humanization stages
   - Iterate until quality standards are met

3. **Quality Control:**
   - Use the closed-loop workflow for revisions
   - Maintain consistent humanization through updates
   - Leverage diagnostic reports for editorial review

4. **Performance Tips:**
   - Process multiple drafts in batches
   - Preserve metadata for version control
   - Schedule complex articles through all stages
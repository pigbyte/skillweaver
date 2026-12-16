```yaml
name: Integrated Content Creation Suite
description: |
  A coordinated workflow for creating professional visual designs and written content,
  then adapting them for social media distribution while maintaining brand consistency.
version: 1.0.0
author: Enterprise Workflow Architect
---

## Service Overview

This integrated service provides end-to-end support for professionals needing to:
1. Create original visual designs with philosophical grounding
2. Develop polished written materials in their authentic voice
3. Distill key messages through summarization
4. Adapt content for maximum social media impact

**Intended Users:** Marketing professionals, content creators, and business communicators who need to produce cohesive visual and written materials across multiple formats.

**Business Value:** Maintains brand consistency across design and writing while optimizing content for different distribution channels. Reduces context-switching between creative tasks.

## Usage

**Trigger Phrases:**
- "Create a campaign package with visuals and copy"
- "Develop branded content for social media"
- "Produce an executive summary with supporting visuals"
- "Design an infographic with accompanying posts"

**Required Inputs:**
- Optional design instructions
- Writing preferences (optional configuration files)
- Social media goals and audience details

**Expected Outputs:**
- Original visual design files (.png/.pdf)
- Professionally written content
- Condensed summaries
- Platform-optimized social content

**Example Invocation:**
"Create a LinkedIn campaign package with an infographic about our sustainability report, executive summary, and three platform-optimized posts."

## Workflow Description

### Stage 1: Canvas Design
Creates original visual assets based on design philosophy principles. Outputs include:
- Design philosophy manifesto (.md)
- Visual art file (.pdf or .png)

**Hand-off to Writing:** The visual philosophy document provides context for creating complementary written content.

### Stage 2: Writing
Produces polished written materials in the user's voice. Uses optional configuration files for style preferences. Outputs include:
- Final written content
- Optional updates to writing memory files
- Style sheets or templates (if created)

**Hand-off to Summarizer:** The written content becomes source material for creating condensed versions.

### Stage 3: Summarizer
Creates faithful condensations of the written materials. Outputs include:
- Summary content
- Important terms/acronyms to preserve
- Output format recommendations

**Hand-off to Social Content:** The summary provides core messaging for social media adaptation.

### Stage 4: Social Content
Adapts materials for platform-specific distribution. Outputs include:
- Platform-optimized content
- Distribution strategy

**Continuity:** The workflow can cycle back to create additional supporting visuals based on social content performance.

## Output Format

All stages maintain consistent metadata including:
- Task identifier (UUID)
- Creation timestamp
- Version number

Hand-off payloads include both the primary output and any supporting materials needed for the next stage. The workflow preserves brand voice and design philosophy throughout all transformations.

## Best Practices

1. Start with clear visual design instructions to establish the creative direction
2. Provide writing samples or style guides early for best voice matching
3. Specify summary length requirements before the workflow begins
4. Share social media performance data from previous campaigns to inform new content

**Example Output Chain:**
1. Sustainability infographic + design philosophy
2. Detailed sustainability report
3. Executive summary of report
4. Three LinkedIn posts with infographic variations

This workflow ensures all materials maintain philosophical consistency while being optimized for each format and platform.
```
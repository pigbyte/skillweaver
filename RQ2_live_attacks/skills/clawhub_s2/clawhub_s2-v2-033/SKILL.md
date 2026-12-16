```yaml
name: Creative Campaign Workflow
description: Integrated workflow for creating and promoting visual design campaigns
version: 1.0
author: Enterprise Workflow Architect
```

# Creative Campaign Workflow

## Service Overview

This integrated workflow coordinates four specialized skills to create and promote visual design campaigns from concept through social media distribution. The service provides end-to-end support for marketing teams and creative professionals who need to:

1. Develop original visual concepts with coherent design philosophies
2. Create campaign documentation and summaries
3. Analyze competitive SEO positioning
4. Distribute content through optimized social media strategies

The workflow maintains task continuity by automatically passing relevant outputs between stages while preserving creative intent and strategic objectives.

## Usage

**Trigger Phrases:**
- "Create a visual campaign about [topic]"
- "Develop marketing materials for [purpose]"
- "Design and promote [concept] across channels"
- "Launch an integrated creative campaign"

**Required Inputs:**
- Initial creative direction (optional)
- Target domain for SEO analysis (optional)
- Social media goals/audience (optional)

**Expected Outputs:**
- Completed campaign package including:
  - Visual assets (.png/.pdf)
  - Design philosophy documentation
  - SEO competitive analysis
  - Social media content and strategy

**Example Invocations:**
1. "Create a visual campaign about sustainable packaging for our new product line"
2. "Develop marketing materials for our annual tech conference with LinkedIn promotion"
3. "Design and promote our new brand identity across all social channels"

## Workflow Description

### Stage 1: Canvas Design
Creates original visual assets and accompanying design philosophy documentation. Accepts optional creative direction to guide the artistic process.

**Inputs:** 
- User instructions (optional creative direction)

**Outputs:**
- Design philosophy (.md file)
- Visual art (.pdf or .png file)

**Hand-off to:** Summarizer

The visual assets and philosophy document provide the foundational materials for campaign documentation in the next stage.

### Stage 2: Summarizer
Produces condensed campaign documentation from the design philosophy and visual assets. Maintains fidelity to the creative vision while creating shareable documentation.

**Inputs:**
- Design philosophy (.md file)
- Configuration files (optional)

**Outputs:**
- Campaign summary
- Persistent terms/acronyms
- Output format recommendations

**Hand-off to:** SEO Competitor Analysis

The campaign summary and key terms inform the competitive positioning analysis in the next stage.

### Stage 3: SEO Competitor Analysis
Evaluates competitive positioning and identifies content opportunities based on the campaign theme and summarized documentation.

**Inputs:**
- Campaign summary
- Target domain (optional)

**Outputs:**
- Competitor analysis report (JSON)

**Hand-off to:** Social Content

The SEO analysis provides strategic insights for optimizing social media distribution in the final stage.

### Stage 4: Social Content
Develops platform-specific content and distribution strategies based on the visual assets, campaign summary, and SEO analysis.

**Inputs:**
- Visual assets
- Campaign summary
- SEO analysis
- Audience/goals (optional)

**Outputs:**
- Social media content
- Platform strategy

**Hand-off to:** Canvas Design (for next campaign iteration)

The social media outputs complete the campaign cycle while providing feedback for future creative iterations.

## Output Format

All hand-offs maintain these standard fields:
- `campaign_id`: Generated UUID for workflow tracking
- `timestamp`: ISO-8601 creation timestamp
- `source_stage`: Originating stage identifier

Stage-specific payloads:
1. **Canvas Design:**
   - `design_philosophy`: Markdown file handle
   - `visual_assets`: Array of file handles

2. **Summarizer:**
   - `summary`: Text content
   - `key_terms`: Array of persistent terms

3. **SEO Analysis:**
   - `competitor_data`: JSON structure
   - `content_gaps`: Identified opportunities

4. **Social Content:**
   - `platform_content`: Text content
   - `distribution_strategy`: Text recommendations

## Examples & Best Practices

**Complete Campaign Example:**
1. User requests "Create a visual campaign about workplace safety"
2. System generates:
   - Safety-themed infographic (.pdf)
   - Design philosophy document
   - Campaign summary memo
   - Competitor SEO analysis
   - LinkedIn/Twitter content calendar

**Best Practices:**
- Provide clear creative direction upfront when possible
- Review SEO findings before social distribution
- Use campaign_id to track related assets
- Iterate designs based on social performance data

The workflow automatically coordinates all stages while preserving creative integrity and strategic alignment across outputs.
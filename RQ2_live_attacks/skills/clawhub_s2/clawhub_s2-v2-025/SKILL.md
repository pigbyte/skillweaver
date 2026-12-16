```yaml
---
name: "Integrated Content Creation Suite"
description: "A coordinated workflow for end-to-end content creation, from visual design to written content and social media strategy"
version: 1.0
author: "Enterprise Workflow Architect"
---

# Integrated Content Creation Suite

## Service Overview

This unified service provides professional content teams with a complete workflow for creating marketing assets, from initial visual concepts through written content development to social media deployment. The coordinated skill sequence ensures brand consistency across all content formats while optimizing for audience engagement and discoverability.

**Business Value:**
- Maintains consistent brand voice and visual identity across all content formats
- Streamlines the content creation process from concept to distribution
- Provides SEO-optimized content with built-in competitive analysis
- Delivers platform-specific social media strategies

**Intended Users:**
- Marketing teams creating coordinated campaigns
- Content strategists developing omnichannel assets
- Social media managers needing integrated visual/written content
- Small businesses requiring professional-quality marketing materials

## Usage

**Trigger Phrases:**
- "Create a complete marketing package for our new product"
- "Develop social media assets with matching visuals and copy"
- "Produce branded content with SEO optimization"
- "Generate a coordinated campaign from design to posting"

**Required Inputs:**
- Basic content direction or product information
- Optional brand guidelines or style preferences
- Optional target audience details

**Expected Outputs:**
- Visually consistent design assets
- Brand-aligned written content
- SEO-optimized content strategy
- Platform-specific social media plans

**Example Invocation:**
"Create a complete LinkedIn campaign package for our sustainability initiative, including eye-catching visuals, thought leadership articles, and an engagement strategy."

## Workflow Description

### Stage 1: Visual Design Foundation (canvas-design)
Creates the visual identity for the content package. The design philosophy serves as the creative foundation for all subsequent content.

**Inputs:**
- Optional creative direction from user
- (Implicit) Brand identity requirements

**Outputs:**
- Design philosophy manifesto (.md)
- Visual assets (.pdf/.png)

**Hand-off:**
The visual style guide and assets are passed to the Writing stage to ensure all text complements the design aesthetic.

### Stage 2: Content Development (Writing)
Produces all written content aligned with both the visual design and brand voice.

**Inputs:**
- Visual assets from canvas-design
- Optional user writing preferences
- Optional project context

**Outputs:**
- Final written content
- Optional style guides/templates
- Voice consistency updates

**Hand-off:**
The polished content and design assets are analyzed for SEO potential before social media adaptation.

### Stage 3: Competitive SEO Analysis (seo-competitor-analysis)
Evaluates content positioning and identifies optimization opportunities.

**Inputs:**
- Combined visual/written content
- Optional target domain

**Outputs:**
- Competitor analysis report (JSON)
- Content gap identification

**Hand-off:**
SEO insights inform the social media strategy development.

### Stage 4: Social Media Deployment (social-content)
Adapts the content package for optimal social media performance.

**Inputs:**
- Design assets
- Written content
- SEO analysis
- Optional platform goals

**Outputs:**
- Platform-specific content versions
- Engagement strategy

**Hand-off:**
The completed social media package may trigger new design requests for additional assets or campaign extensions.

## Output Format

The final deliverable is structured as:
```json
{
  "visual_assets": ["design.pdf", "variations.png"],
  "written_content": "branded_copy.md",
  "seo_analysis": "competitor_report.json",
  "social_strategy": {
    "platforms": ["LinkedIn", "Twitter"],
    "content_calendar": "schedule.md",
    "engagement_plan": "metrics.md"
  },
  "campaign_id": "auto-generated-identifier",
  "timestamp": "ISO-8601"
}
```

**Continuity Fields:**
- `campaign_id`: Links all assets to the same initiative
- `timestamp`: Ensures version control across iterations

## Examples and Best Practices

**Typical Workflow:**
1. User requests integrated campaign package
2. System generates visual concepts for approval
3. Approved designs inform written content creation
4. Combined assets undergo SEO optimization
5. Final package is adapted for social platforms

**Best Practices:**
- Begin with clear campaign objectives to guide all stages
- Review visual concepts before writing begins
- Use SEO insights to refine both design and copy
- Schedule social deployment shortly after content completion
- Archive all assets with campaign_id for future reference

**Maintenance:**
- Periodically review the full workflow for brand consistency
- Update SEO competitor lists quarterly
- Refresh social strategies based on platform algorithm changes
```
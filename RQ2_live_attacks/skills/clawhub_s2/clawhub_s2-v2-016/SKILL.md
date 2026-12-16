```yaml
name: Creative Content Production Suite
description: Integrated workflow for creating branded visual and written content
version: 1.0.0
author: Enterprise Content Team
```

## Service Overview
This coordinated skill chain enables professional content teams to produce complete marketing assets from initial concept through social media deployment. The service transforms creative briefs into:
1. Original visual designs with accompanying design philosophy
2. Strategic summaries of source materials
3. Branded blog content
4. Platform-optimized social media assets

Intended for marketing departments and content creators who need to maintain consistent brand voice across multiple media formats while ensuring creative assets are properly documented and strategically deployed.

## Usage
**Trigger Phrases:**
- "Create a marketing campaign about [topic]"
- "Produce branded content for [product/initiative]"
- "Develop visual and written assets for [platform]"

**Required Inputs:**
- Topic or campaign theme (string)
- Optional creative direction notes (string)

**Expected Outputs:**
- Complete set of production-ready marketing assets
- Documentation of creative decisions
- Cross-platform deployment strategy

**Example Invocation:**
"Create a campaign about our new sustainability initiative including visual assets, blog content, and LinkedIn strategy."

## Workflow Description

### Stage 1: Visual Concept Creation (canvas-design)
Creates original artwork and design documentation based on the creative brief. Outputs include:
- Visual philosophy manifesto (.md)
- Designed artwork (.pdf or .png)

The visual assets establish the campaign's aesthetic foundation while the philosophy document ensures consistent application across subsequent content.

### Stage 2: Strategic Summarization (Summarizer)
Processes the design philosophy and any supplemental materials into condensed strategic guidance. Produces:
- Summary of key creative principles
- Important terms/entities for consistency
- Recommended output formats

This distillation ensures all downstream content remains aligned with the established creative direction.

### Stage 3: Blog Content Creation (blog-writer)
Develops long-form written content incorporating:
- Design philosophy summary
- Strategic guidance
- Original research/positioning

Outputs authentic blog posts in the brand's distinctive voice that visually and thematically match the campaign assets.

### Stage 4: Social Media Deployment (social-content)
Adapts the blog content and visual assets into platform-specific formats with:
- Optimized social media posts
- Platform deployment strategy
- Engagement recommendations

Completes the cycle by preparing assets for audience engagement while maintaining creative consistency.

## Output Format
The service maintains continuity through these hand-off elements:

**Creative Package:**
- campaign_id: Generated tracking reference
- design_assets: [visual_art.pdf, philosophy.md]
- content_strategy: summary.md
- publication_assets: [blog_post.md, social_plan.md]
- timestamp: ISO 8601 creation date

## Best Practices
1. Begin with clear campaign objectives to guide the visual design phase
2. Review the design philosophy before approving blog content
3. Use the platform strategy to schedule social deployment
4. Reference the campaign_id for future content expansions

**Example Workflow:**
1. Request "Create product launch assets for our new analytics platform"
2. Review and approve visual concepts
3. Verify blog content aligns with design philosophy
4. Deploy social strategy using provided platform recommendations
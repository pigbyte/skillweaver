```yaml
---
name: "Chinese Content Marketing Suite"
description: "End-to-end content creation workflow for Chinese digital marketing campaigns"
version: 1.0
author: "Enterprise Content Operations Team"
---

## Service Overview

This integrated service provides complete content production for Chinese digital marketing initiatives, combining social media content generation, persuasive copywriting, visual design, and editorial refinement. Marketing teams use this workflow to:

- Create platform-native social content for 小红书, 知乎, 公众号, and 抖音
- Develop conversion-optimized marketing copy
- Produce branded visual assets
- Maintain consistent voice and quality across all materials

## Usage

**Trigger Phrases:**
- "Create a complete marketing package for [product] targeting [audience]"
- "Generate social content and supporting materials about [topic]"
- "Produce campaign assets for our [platform] launch"

**Required Inputs:**
- Primary topic or product name
- Target audience description
- Platform specifications (for social content)
- Campaign objectives

**Example Invocation:**
"Create a complete WeChat campaign package for our new skincare line targeting urban professionals aged 25-35, focusing on morning routines and product benefits."

## Workflow Description

### Stage 1: Platform-Specific Content Creation
- **Role:** Generates publish-ready social media posts with platform-native formatting
- **Inputs:** Topic, target platform, word count preferences, content style
- **Outputs:** Formatted content, SEO tags, optional image suggestions
- **Hand-off:** Passes content framework to copywriting stage for CTA development

### Stage 2: Conversion Copywriting
- **Role:** Adds persuasive elements and calls-to-action to the content
- **Inputs:** Social content framework, product details, audience specifics
- **Outputs:** Enhanced copy with emotional triggers and conversion elements
- **Hand-off:** Provides copy brief to design stage for visual pairing

### Stage 3: Visual Design
- **Role:** Creates complementary visual assets matching the content's tone
- **Inputs:** Copy elements and campaign brief
- **Outputs:** Original artwork, design philosophy statement
- **Hand-off:** Delivers complete package to editorial stage for refinement

### Stage 4: Editorial Finalization
- **Role:** Ensures voice consistency and quality across all materials
- **Inputs:** Combined content package (text + visuals)
- **Outputs:** Polished campaign assets ready for deployment
- **Hand-off:** Returns to content creation stage with performance insights for future iterations

## Output Format

All stages maintain the following core structure:
```json
{
  "campaign_id": "auto-generated-identifier",
  "phase_timestamp": "ISO-8601",
  "content_blocks": {
    "text_components": [],
    "visual_components": []
  },
  "performance_metadata": {}
}
```

## Best Practices

1. Start with clear platform specifications to ensure proper formatting
2. Provide detailed audience profiles for optimal copywriting and design
3. Maintain campaign identifiers for cross-stage consistency
4. Use the editorial stage to unify voice across all produced materials
5. Leverage performance metadata from previous campaigns to inform new content

**Example Workflow:**
1. Create 小红书 post about product launch
2. Develop conversion-focused CTAs for the post
3. Design matching visual assets
4. Refine entire package for brand voice consistency
5. Analyze performance data to inform next content batch
```
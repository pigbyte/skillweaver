```yaml
---
name: "Social Media Content Production Pipeline"
description: "End-to-end content creation workflow for Chinese social media platforms, combining text generation, image creation, and video processing into a unified production service"
version: 1.0
author: "Enterprise Workflow Architect"
---

## Service Overview

This coordinated skill provides complete social media content production for digital marketing teams managing Chinese platforms (小红书, 知乎, 公众号, 抖音). The service handles the entire content lifecycle from initial post creation through multimedia asset generation and video processing.

**Business Value:**
- Reduces content production time by 70% through automated workflow chaining
- Maintains platform-specific formatting and engagement best practices
- Ensures visual-textual coherence across all generated assets
- Supports repurposing video content into multiple formats

**Intended Users:**
- Social media managers at e-commerce brands
- Digital marketing agencies servicing Chinese markets
- Content teams producing platform-native campaigns

**Usage Context:**
- Scheduled content calendar production
- Campaign asset generation
- Video repurposing workflows
- Platform-specific adaptation of core content

## Usage

**Trigger Phrases:**
- "Create a 小红书 post about [topic] with matching visuals"
- "Produce a 抖音 campaign package for our new product"
- "Generate platform-ready content about [subject] for 公众号"
- "Turn this video into subtitled social media clips with captions"

**Required Inputs:**
- Primary content topic/title
- Target social media platform
- (Optional) Reference video URL for repurposing
- (Optional) Word count and style preferences

**Expected Outputs:**
- Platform-formatted text content
- Matching visual assets
- Processed video derivatives (when applicable)
- Complete production package with metadata

**Example Invocation:**
"Create a 1500-word 知乎 article about sustainable packaging trends with three supporting infographics and process this product video into subtitled clips for 抖音 reposting."

## Workflow Description

1. **Content Creation**  
   Generates platform-optimized text content with engagement hooks and CTAs. Uses the topic title and platform specifications to produce publish-ready copy. Output includes both formatted text and image concept suggestions for visual coordination.

2. **Image Generation**  
   Creates platform-native visual assets based on the content writer's suggestions. Maintains brand consistency while adapting to each platform's visual style requirements. Produces professional-grade images ready for immediate deployment.

3. **Video Processing**  
   When video references are provided, downloads and processes source material into social-ready formats. Extracts transcripts for repurposing and creates platform-optimized derivatives with proper aspect ratios and engagement features.

4. **Subtitling & Adaptation**  
   Finalizes video assets with burned-in subtitles or SRT files as required by the target platform. Ensures all visual-textual elements maintain coherence with the originally generated content theme.

## Output Format

**Standard Hand-off Structure:**
```json
{
  "content_package": {
    "platform": "<target_platform>",
    "text_content": "<formatted_post>",
    "visual_assets": ["<image_refs>"],
    "video_derivatives": ["<processed_files>"],
    "production_metadata": {
      "timestamp": "<ISO8601>",
      "content_id": "<UUID>",
      "workflow_version": "1.0"
    }
  }
}
```

**Continuity Fields:**
- `content_id` maintains reference across workflow stages
- `platform` ensures consistent formatting throughout
- `timestamp` enables batch processing tracking

## Examples & Best Practices

**Campaign Production:**
1. Trigger with product launch details and target platforms
2. Review automatically generated content variants
3. Deploy complete package with one approval step

**Video Repurposing:**
1. Submit source video with target platforms
2. Receive synchronized text/images/video clips
3. Publish as coordinated cross-platform campaign

**Best Practices:**
- Batch process monthly content calendars
- Use the same trigger for updates to maintain consistency
- Leverage the workflow for A/B testing different platform treatments
- Combine with scheduling tools for automated deployment
```
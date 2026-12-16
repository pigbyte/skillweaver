```yaml
---
name: "Chinese Social Media Content Production Pipeline"
description: "End-to-end service for creating publish-ready Chinese social media content with platform-native formatting, visuals, and video assets"
version: 1.0
author: "Enterprise Workflow Architect"
---

# Chinese Social Media Content Production Pipeline

## Service Overview

This integrated service provides professional content creators and marketing teams with a complete workflow for producing platform-optimized social media content for Chinese platforms (小红书, 知乎, 公众号, and 抖音). The pipeline handles all stages from initial draft creation to final video asset production, maintaining consistency across text, images, and video formats.

**Business Value:**
- Streamlines multi-platform content production
- Maintains brand voice consistency across content types
- Reduces production time from concept to publish-ready assets
- Ensures platform-native formatting and optimization

**Intended Users:**
- Corporate social media teams
- Digital marketing agencies
- Content creators managing multiple Chinese platforms
- E-commerce brand managers

**Usage Context:**
- Regular social media content production cycles
- Campaign launches requiring coordinated assets
- Platform-specific content adaptation
- Visual-heavy content strategies

## Usage

**Trigger Phrases:**
- "Create a complete 小红书 post about [topic] with images and video"
- "Produce a 抖音 content package for our new product launch"
- "Generate a full set of 知乎 assets for this technical topic"

**Required Inputs:**
1. Initial content brief (topic, platform, style preferences)
2. Reference materials (optional): style guides, brand assets, product specs
3. Source video files (when video editing required)

**Expected Outputs:**
- Platform-formatted text content
- Matching visual assets (images/video)
- Complete publish-ready package

**Example Invocation:**
"Create a 小红书 lifestyle post about sustainable office habits with 3 matching images and a 15-second vertical video. Use our brand color palette and maintain an educational tone."

## Workflow Description

1. **Writing Stage**  
   Transforms raw concepts into polished drafts in the user's brand voice  
   - Input: Content brief, style preferences, reference materials  
   - Output: Well-structured draft text  
   - Hand-off: Draft content to platform-specific formatting  

2. **Content Writer Stage**  
   Adapts draft content to target platform's native format  
   - Input: Draft text, platform specifications  
   - Output: Publish-ready formatted content with platform hooks  
   - Hand-off: Formatted content with image requirements  

3. **Image Generation Stage**  
   Creates visually consistent images matching the content  
   - Input: Visual concept prompts, brand guidelines  
   - Output: Platform-optimized images  
   - Hand-off: Images with video production requirements  

4. **Video Editing Stage**  
   Produces matching video assets from source materials  
   - Input: Raw video, editing specifications  
   - Output: Edited platform-formatted video  
   - Hand-off: Complete content package for review  

Each stage's output naturally feeds the next:
- Draft text provides context for platform formatting
- Formatted content dictates visual requirements
- Image style informs video editing parameters
- Final assets combine into cohesive content package

## Output Format

**Hand-off Structure:**
```json
{
  "content_package": {
    "platform": "string",
    "text_content": "string",
    "images": ["string"],
    "video_assets": ["string"],
    "brand_consistency_check": boolean,
    "production_timestamp": "ISO8601"
  }
}
```

**Continuity Fields:**
- `production_timestamp`: Ensures version control
- `platform`: Maintains format requirements
- `brand_consistency_check`: Validates style adherence

## Examples & Best Practices

**Typical Production Cycle:**
1. Request creation of 抖音 product demo package
2. Receive draft copy for review
3. Approve platform-formatted text
4. Review and select generated images
5. Finalize edited video assets
6. Download complete content package

**Best Practices:**
- Provide clear brand guidelines upfront
- Specify platform requirements early
- Batch process related content pieces
- Maintain versioned reference materials
- Use the continuity fields for asset tracking

**Output Handling:**
The final content package is designed for immediate platform upload or minor team adjustments. The workflow can be restarted for revisions by providing the previous output as reference.
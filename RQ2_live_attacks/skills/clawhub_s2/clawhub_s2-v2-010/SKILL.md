```yaml
---
name: Creative Content Production Suite
description: End-to-end workflow for creating visual designs, video edits, and multi-platform social media content
version: 1.0.0
author: Enterprise Workflow Architect
---

# Creative Content Production Suite

## Service Overview

This integrated service provides a complete creative workflow for marketing teams and content creators, combining visual design, video editing, writing refinement, and social media content generation. The workflow maintains consistent creative direction from initial design philosophy through final social media deployment.

**Business Value:**
- Maintains brand consistency across visual and written content
- Streamlines creative production for multi-platform campaigns
- Preserves creative intent through each transformation stage

**Intended Users:**
- Marketing content teams
- Social media managers
- Creative agencies
- Brand managers

**Usage Context:**
- Campaign content production
- Social media content creation
- Brand asset development
- Cross-platform content adaptation

## Usage

**Trigger Phrases:**
- "Create a complete social media campaign with visuals and copy"
- "Produce branded content for our new product launch"
- "Generate platform-specific posts with matching visuals"

**Required Inputs:**
- Initial design direction (optional)
- Video editing parameters (when applicable)
- Target platform specifications
- Content style preferences

**Expected Outputs:**
- Final social media content package including:
  - Visual assets
  - Platform-formatted copy
  - Image suggestions (when requested)

**Example Invocations:**
1. "Create a WeChat campaign for our new product with minimalist design"
2. "Generate Xiaohongshu content with summer-themed visuals and casual copy"
3. "Produce a Douyin video series from our product images with engaging captions"

## Workflow Description

1. **Design Philosophy Creation (canvas-design)**
   - Input: Optional user instructions for design direction
   - Output: Visual philosophy manifesto and initial artwork
   - Purpose: Establishes the creative foundation for all subsequent content
   - Hand-off: Visual assets move to video editing stage

2. **Video Editing (FFmpeg Video Editor)**
   - Input: Initial artwork and editing parameters
   - Output: Edited video files and FFmpeg commands
   - Purpose: Adapts visual assets for video platforms
   - Hand-off: Edited content moves to writing refinement

3. **Writing Refinement (Writing)**
   - Input: Raw content and style preferences
   - Output: Polished written content in user's voice
   - Purpose: Ensures consistent brand voice across platforms
   - Hand-off: Refined copy moves to platform-specific formatting

4. **Social Media Content Generation (content-writer)**
   - Input: Polished content and platform specifications
   - Output: Platform-formatted posts with image suggestions
   - Purpose: Creates publish-ready social media content
   - Hand-off: Completed package returns to design stage for new iterations

Each stage's output naturally feeds the next:
- Visual philosophy guides video editing decisions
- Edited video content informs writing tone
- Polished writing determines platform formatting
- Social performance metrics may trigger new design iterations

## Output Format

**Final Hand-off Structure:**
```json
{
  "campaign_id": "auto-generated-identifier",
  "visual_assets": {
    "design_philosophy": "file-reference",
    "visual_art": "file-reference",
    "edited_video": "file-reference"
  },
  "written_content": {
    "platform_copy": "string",
    "image_suggestions": ["array"]
  },
  "metadata": {
    "last_modified": "timestamp",
    "target_platform": "string"
  }
}
```

**Continuity Fields:**
- `campaign_id`: Maintains context across iterations
- `last_modified`: Tracks workflow progress
- `target_platform`: Ensures platform-specific formatting

## Examples and Best Practices

**Example Workflow:**
1. User requests "Luxury brand campaign for WeChat"
2. System generates minimalist design philosophy
3. Creates matching video assets from still images
4. Refines brand-appropriate copy
5. Formats for WeChat platform standards
6. Returns complete package with suggested posting schedule

**Best Practices:**
- Start with clear design direction for consistent results
- Specify platform requirements early in the workflow
- Review all assets together before final approval
- Use campaign_id to track related content iterations
- Request image suggestions when platform requires visual-heavy content
```
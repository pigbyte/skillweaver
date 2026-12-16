```yaml
---
name: "Social Media Content Production Suite"
description: "A coordinated workflow for creating and distributing visual social media content with supporting assets"
version: 1.0
author: "Enterprise Workflow Architect"
---

# Social Media Content Production Suite

## Service Overview

This integrated service enables marketing teams and content creators to:
- Develop original visual assets for social campaigns
- Enhance and repurpose video content
- Generate platform-optimized social posts
- Source supporting video materials

The workflow combines four specialized skills into a continuous production pipeline for social media teams needing to maintain consistent branding across multiple platforms while efficiently repurposing content assets.

## Usage

**Trigger Phrases:**
- "Create a social media campaign with custom visuals"
- "Produce branded video content for our Instagram"
- "Develop a content package for our LinkedIn launch"
- "Repurpose this YouTube video into social assets"

**Required Inputs:**
- Optional design philosophy guidelines
- Video editing specifications (when processing existing assets)
- Social media platform targeting parameters
- Source video URLs (when incorporating external content)

**Expected Outputs:**
- Complete social media content package containing:
  - Original visual assets
  - Edited video content
  - Platform-specific posts and strategy
  - Supporting transcripts/media

**Example Invocation:**
"Create a LinkedIn campaign package with custom infographic visuals and edited interview clips from our YouTube channel. Target HR professionals with a professional tone."

## Workflow Description

### Stage 1: Visual Design Creation (canvas-design)
Creates original visual assets (.png/.pdf) based on design philosophy guidelines. Outputs serve as:
- Standalone social media graphics
- Visual components for video editing
- Branding reference for content strategy

**Input:** Optional design instructions  
**Output:** Visual philosophy manifesto (.md) and artwork files  
**Hand-off:** Assets passed to video editing stage

### Stage 2: Video Editing (FFmpeg Video Editor)
Enhances existing video content or prepares visual assets for social distribution. Processes:
- Original canvas-design outputs
- User-provided video files
- Later-stage sourced video content

**Input:** Video file + editing parameters  
**Output:** Edited video file + FFmpeg command log  
**Hand-off:** Processed video passed to content strategy stage

### Stage 3: Social Content Strategy (social-content)
Develops platform-specific content and posting strategy using:
- Original visual assets
- Processed video content
- Brand/audience parameters

**Input:** Campaign goals, audience details, brand voice  
**Output:** Ready-to-post content + engagement strategy  
**Hand-off:** Strategy passed to media sourcing stage

### Stage 4: Media Sourcing (video-transcript-downloader)
Acquires supporting materials from external sources:
- Reference videos for future campaigns
- Transcripts for content repurposing
- Supplemental media assets

**Input:** Source video URLs + download parameters  
**Output:** Cleaned transcripts/media files  
**Hand-off:** New materials loop back to design stage

## Output Format

The complete workflow package contains:
```json
{
  "visual_assets": [".png/.pdf files"],
  "video_production": {
    "edited_files": ["video_files"],
    "edit_commands": "string"
  },
  "content_strategy": {
    "platform_posts": "string",
    "engagement_plan": "string"
  },
  "source_materials": {
    "transcripts": "string",
    "reference_media": ["files"]
  },
  "continuity": {
    "campaign_id": "generated_uuid",
    "timestamp": "iso_format"
  }
}
```

## Examples & Best Practices

**Campaign Development:**
1. Start with canvas-design to establish visual branding
2. Process existing videos through FFmpeg editor
3. Develop platform strategy with social-content
4. Source supporting materials as needed

**Content Repurposing:**
1. Begin with video-transcript-downloader for source material
2. Create derivative visuals using canvas-design
3. Edit highlights through FFmpeg
4. Adapt strategy with social-content

**Best Practices:**
- Maintain design philosophy consistency across iterations
- Preserve edit commands for version control
- Annotate transcripts with timestamps for easy reference
- Tag campaign packages with continuity IDs for tracking
```
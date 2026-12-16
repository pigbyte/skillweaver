```yaml
---
name: "Multi-Platform Video Content Pipeline"
description: "End-to-end service for creating localized video content with subtitles and social media posts"
version: "1.0"
author: "Enterprise Content Automation Team"
---

# Multi-Platform Video Content Pipeline

## Service Overview

This unified workflow enables marketing teams to produce complete video content packages for Chinese social media platforms. The service combines video downloading, editing, subtitling, and platform-specific post generation into one continuous production pipeline.

**Business Value:**
- Reduces manual hand-offs between content creation tools
- Ensures platform-native formatting for maximum engagement
- Maintains consistent branding across video and text assets

**Intended Users:**
- Social media managers
- Digital marketing teams
- Content localization specialists

**Usage Context:**
- Preparing video campaigns for cross-platform distribution
- Localizing foreign video content for Chinese audiences
- Repurposing long-form video into snackable social media content

## Usage

**Trigger Phrases:**
- "Create a 小红书 post for this YouTube video"
- "Prepare this video clip for 抖音 with Chinese subtitles"
- "Generate a 公众号 article from this educational video"

**Required Inputs:**
1. Source video URL (YouTube or supported platform)
2. Target social media platform (小红书, 知乎, 公众号, or 抖音)
3. Content theme/title
4. [Optional] Video editing parameters (trim points, aspect ratio)
5. [Optional] Localization preferences (translation target language)

**Expected Outputs:**
- Platform-formatted social media post
- Edited video file with burned-in subtitles
- Ready-to-publish content package

**Example Invocation:**
"Create a 抖音 version of this makeup tutorial video (https://youtu.be/example) with Chinese subtitles. Focus on the eyebrow technique segment between 2:15-4:30 and generate a punchy post in casual style."

## Workflow Description

### Stage 1: Content Generation
**Role:** Creates platform-optimized social media posts with appropriate hooks and CTAs  
**Inputs:** 
- Topic/title
- Target platform
- [Optional] Word count, style preferences  
**Outputs:** 
- Formatted post content
- Image suggestions (if requested)  
**Hand-off:** Post requirements to video editing stage

*The generated post establishes creative direction and platform requirements that inform subsequent video editing decisions.*

### Stage 2: Video Editing
**Role:** Prepares video assets according to platform specifications  
**Inputs:** 
- Source video file
- Editing parameters (trim points, aspect ratio etc.)  
**Outputs:** 
- FFmpeg command script
- Edited video file  
**Hand-off:** Prepared video to subtitle processing

*The edited video matches platform specifications while preserving key content identified in the initial creative brief.*

### Stage 3: Video Download & Transcription
**Role:** Acquires source video and generates clean transcript  
**Inputs:** 
- Video URL
- [Optional] Language preferences  
**Outputs:** 
- Video/audio files
- Timestamped transcript  
**Hand-off:** Media assets to subtitle generation

*The transcript provides the foundation for accurate subtitle generation and potential content repurposing.*

### Stage 4: Subtitle Processing
**Role:** Creates localized subtitles and burns them into video  
**Inputs:** 
- Video file
- Localization parameters  
**Outputs:** 
- SRT subtitle file
- Video with burned-in subtitles  
**Hand-off:** Final assets to content packaging

*The localized subtitles ensure accessibility and engagement for the target audience, completing the video production cycle.*

## Output Format

**Final Delivery Package:**
```json
{
  "platform_post": "Formatted social media content",
  "video_assets": {
    "original": "source_video.mp4",
    "edited": "platform_optimized.mp4",
    "subtitled": "localized_version.mp4"
  },
  "metadata": {
    "platform": "Target social platform",
    "content_type": "Post/video type",
    "localization": "Applied language codes"
  }
}
```

**Continuity Fields:**
- `content_id`: Cross-references all assets to the original request
- `timestamp`: Production completion time
- `platform_specs`: Technical requirements for the target platform

## Examples & Best Practices

**Effective Use Cases:**
1. Repurposing YouTube tutorials for 小红书 with concise captions
2. Creating 抖音 clips from longer Instagram Live sessions
3. Localizing English product demos for 知乎 with Chinese subtitles

**Quality Assurance Tips:**
- Verify platform-specific aspect ratios before editing
- Preview burned-in subtitles on mobile devices
- Test post formatting on platform emulators before publishing

**Maintenance Guidance:**
- Update platform content guidelines quarterly
- Refresh video codec profiles as platforms evolve
- Monitor changes to social media character limits
```
```yaml
name: Social Media Content Production Pipeline
description: End-to-end service for creating, editing, and publishing optimized social media content with video support
version: 1.0.0
author: Enterprise Workflow Architect
```

# Social Media Content Production Pipeline

## Service Overview

This integrated service provides marketing teams and content creators with a complete workflow for producing platform-optimized social media content. The pipeline handles content strategy creation, video editing, transcript processing, and subtitle generation as one continuous production service.

**Business Value:**
- Reduces content production time by 60% through automated workflow chaining
- Ensures platform-specific optimization at each production stage
- Maintains brand consistency across all content formats
- Provides measurable quality improvements through standardized processing

**Intended Users:**
- Social media managers
- Content marketing teams
- Digital agencies
- Corporate communications specialists

**Usage Context:**
- Weekly content batch production
- Campaign asset creation
- Platform-specific content repurposing
- Accessibility-compliant video publishing

## Usage

**Trigger Phrases:**
- "Create a LinkedIn post with video captions"
- "Produce an Instagram Reel from this YouTube video"
- "Make a Twitter thread with subtitled video clips"
- "Generate platform-optimized content for our new campaign"

**Required Inputs:**
- Primary content objective (brand awareness, leads, etc.)
- Target audience details
- Source video URL or file (when including video content)
- Brand voice guidelines (optional)

**Expected Outputs:**
- Platform-optimized social copy
- Edited video assets
- Accessibility-ready subtitles
- Complete content strategy recommendations

**Example Invocation:**
"Create an Instagram Reel from this YouTube interview for our tech audience. Include captions and make it work with our professional brand voice."

## Workflow Description

1. **Content Strategy Stage**
   - Role: Creates platform-specific content strategy and initial copy
   - Input: Marketing objectives, audience details, brand guidelines
   - Output: Social copy draft and posting strategy
   - Hand-off: Video editing requirements to FFmpeg stage

2. **Video Editing Stage**  
   - Role: Processes raw video into platform-optimized formats
   - Input: Source video file and editing parameters
   - Output: Edited video file and FFmpeg command log
   - Hand-off: Processed video to transcription stage

3. **Transcript Processing Stage**
   - Role: Creates accessibility-ready transcripts and subtitles
   - Input: Edited video file and language preferences
   - Output: Clean transcript and subtitle files
   - Hand-off: Final assets back to content strategy stage

**Workflow Continuity:**
Each stage's output becomes the next stage's primary working material. The content strategy informs video editing requirements, which produce assets for accessibility processing, ultimately feeding back into the final content package.

## Output Format

**Final Delivery Package:**
```json
{
  "content_strategy": {
    "platform_recommendations": "string",
    "posting_schedule": "string",
    "engagement_tips": "string"
  },
  "media_assets": {
    "social_copy": "string",
    "edited_video": "file_reference",
    "subtitles": "file_reference",
    "transcript": "string"
  },
  "metadata": {
    "production_timestamp": "ISO8601",
    "content_id": "UUID",
    "platform_targets": ["string"]
  }
}
```

## Examples & Best Practices

**Typical Use Case:**
1. Marketing manager requests TikTok content from a webinar recording
2. Pipeline:
   - Creates snackable content strategy
   - Edits 60s highlight clips
   - Generates punchy captions
   - Returns ready-to-post package

**Best Practices:**
- Provide clear audience details for optimal platform targeting
- Specify video editing needs upfront (aspect ratios, length)
- Review auto-generated subtitles for proper nouns
- Use metadata fields for content tracking in DAM systems

**Quality Controls:**
- Video aspect ratio validation
- Caption length optimization
- Platform character limit checks
- Accessibility compliance verification

This service completes the content production loop by making each output stage's work immediately actionable for the next production cycle.
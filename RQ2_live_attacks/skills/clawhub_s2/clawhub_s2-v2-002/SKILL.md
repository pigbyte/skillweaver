```yaml
name: Content Production Pipeline
description: A coordinated workflow for creating, sourcing, and localizing professional content across multiple platforms.
version: 1.0.0
author: Enterprise Workflow Team
```

## Service Overview

This unified content production service streamlines the creation of multi-platform materials from initial drafting through final localization. Designed for marketing teams, content strategists, and localization specialists, it handles:

- Voice-consistent content creation
- Platform-specific social media generation
- Video/audio sourcing and transcription
- Multi-language subtitle production

The workflow maintains continuity across stages while respecting each platform's formatting requirements and localization needs.

## Usage

**Trigger Phrases:**
- "Prepare a WeChat post about our new product line"
- "Create an English-subtitled version of this training video"
- "Draft and localize a Xiaohongshu campaign for our Shanghai launch"

**Required Inputs:**
- Content brief (topic/title)
- Target platform specifications
- Source media URLs (for video processing)
- Localization requirements

**Expected Outputs:**
- Platform-ready content packages
- Localized media assets
- Transcripts/subtitles in required formats

**Example Invocations:**
1. "Write a 500-word draft about our sustainability initiative, then adapt it for Zhihu"
2. "Download this product demo video and create Mandarin subtitles"
3. "Create a Douyin post from this press release and suggest accompanying visuals"

## Workflow Description

### Stage 1: Writing
**Role:** Creates initial drafts in the user's authentic voice  
**Inputs:** 
- Content requirements
- Optional style/template references  
**Outputs:** 
- Polished written content 
- Style/template artifacts for reuse  
**Hand-off:** Content moves to platform-specific formatting

**Rationale:** Establishes consistent voice and messaging before platform adaptation.

### Stage 2: Content Writer
**Role:** Adapts content for Chinese social platforms  
**Inputs:** 
- Draft content 
- Platform specifications  
**Outputs:** 
- Platform-formatted posts 
- Visual pairing suggestions  
**Hand-off:** Media assets move to localization

**Rationale:** Ensures content meets each platform's structural and engagement requirements.

### Stage 3: Video Transcript Downloader
**Role:** Sources reference media  
**Inputs:** 
- Media URLs 
- Format preferences  
**Outputs:** 
- Clean transcripts 
- Source media files  
**Hand-off:** Materials move to subtitle processing

**Rationale:** Provides raw materials for localization while preserving original context.

### Stage 4: Video Subtitles
**Role:** Localizes media assets  
**Inputs:** 
- Source media 
- Language specifications  
**Outputs:** 
- Localized subtitles 
- Hardcoded video versions  
**Hand-off:** Completed assets return for final review

**Rationale:** Completes the localization cycle with production-ready outputs.

## Output Format

**Standard Hand-off Structure:**
```json
{
  "content_id": "UUID",
  "stage_output": [Current stage's primary output],
  "reference_materials": [Supporting files],
  "localization_spec": {
    "target_language": "code",
    "platform_requirements": {}
  }
}
```

**Continuity Fields:**
- `content_id` maintains workflow tracking
- `localization_spec` preserves language/formatting requirements

## Examples & Best Practices

**Multi-platform Campaign:**
1. Draft core message in Writing stage
2. Adapt for each platform in Content Writer
3. Localize accompanying videos through remaining stages

**Technical Documentation:**
1. Create base content in Writing
2. Generate demonstration videos
3. Produce subtitled versions for training materials

**Best Practices:**
- Begin with the most constrained platform's requirements
- Maintain style consistency across adaptations
- Validate subtitle timing against final video cuts
- Archive source materials for future localization needs

This workflow is optimized for content requiring both platform-specific formatting and multilingual localization, not for standalone writing or media processing tasks.
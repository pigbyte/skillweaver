```yaml
---
name: "Social Media Content Production Pipeline"
description: "Integrated workflow for creating, enhancing, and distributing multi-platform social media content with video support"
version: "1.0"
author: "Enterprise Content Team"
---

## Service Overview

This unified service streamlines professional social media content production by combining:
- Platform-native content generation for Chinese and Western markets
- Strategic content planning and optimization
- Video asset processing and subtitle integration

**Business Value**: Reduces content production cycles from days to hours by connecting specialized capabilities into one coherent workflow. Maintains brand consistency while adapting content for different platforms and formats.

**Intended Users**: 
- Social media managers at multinational brands
- Content teams producing bilingual campaigns
- Agencies handling both Western and Chinese platforms

**Usage Context**: 
- Campaign launches requiring coordinated multi-platform content
- Repurposing video assets into social media posts
- Localizing content between Chinese and Western platforms

## Usage

**Trigger Phrases**:
- "Create a complete social campaign about [topic] for [platforms]"
- "Turn this video into social posts with captions"
- "Generate Chinese and English versions of this content"

**Required Inputs**:
1. Primary content parameters (topic/title, target platforms)
2. Video URL (when including video assets)
3. Localization preferences (translation needs, subtitle requirements)

**Expected Outputs**:
- Complete content packages for all specified platforms
- Processed video assets with subtitles (when requested)
- Cross-platform posting strategy

**Example Invocations**:
```plaintext
"Create a product launch campaign for our new headphones - generate posts for 小红书 and Instagram, including subtitled video clips from our YouTube explainer video."
```

## Workflow Description

### Stage 1: Platform-Specific Content Creation
**Role**: Generates publish-ready content formatted for the target social platform with appropriate hooks and CTAs.

**Inputs**:
- `topic_title`: Main subject of the content
- `target_platform`: Destination platform (小红书, 知乎, etc.)
- Optional style and formatting parameters

**Outputs**:
- `generated_content`: Platform-formatted text
- `image_suggestions`: Visual accompaniment ideas

**Hand-off**: Passes to social strategy stage with platform context preserved

### Stage 2: Content Strategy Enhancement
**Role**: Optimizes content for engagement and develops cross-platform distribution plan.

**Inputs**:
- Raw content from previous stage
- Audience and branding parameters

**Outputs**:
- `social_content`: Engagement-optimized version
- `platform_strategy`: Posting schedule and tactics

**Hand-off**: Triggers video processing when video assets are referenced

### Stage 3: Video Asset Preparation
**Role**: Downloads and processes video content for social media integration.

**Inputs**:
- Video URL
- Formatting preferences

**Outputs**:
- Clean transcript
- Processed video/audio files

**Hand-off**: Routes to subtitle processing when captions required

### Stage 4: Subtitle Integration
**Role**: Creates accessible video assets with captions for social platforms.

**Inputs**:
- Video file from previous stage
- Subtitle configuration

**Outputs**:
- Hardcoded or soft subtitle versions
- Standalone transcript files

**Hand-off**: Returns to content creator for final packaging

## Output Format

**Standard Hand-off Structure**:
```json
{
  "content_package": {
    "platform_versions": [
      {
        "platform": "string",
        "text_content": "string",
        "media_assets": ["string"],
        "posting_strategy": "string"
      }
    ],
  "video_assets": [
    {
      "original_url": "string",
      "processed_files": ["string"],
      "subtitle_options": ["string"]
    }
  ],
  "campaign_id": "uuid",
  "generation_timestamp": "iso8601"
}
```

**Continuity Fields**:
- `campaign_id`: Links all assets to one initiative
- `generation_timestamp`: Tracks production timeline

## Best Practices

1. **Platform Sequencing**: Process Chinese platforms first when creating bilingual content to maintain terminology consistency.

2. **Video Workflow**: Start video processing early in parallel with text creation when both are needed.

3. **Asset Tagging**: Use consistent naming conventions for all generated files:
   `[campaign]-[platform]-[type]-[lang].[ext]`

4. **Quality Check Points**:
   - Verify platform formatting before strategy enhancement
   - Review subtitles before final packaging

**Example Complete Output**:
```plaintext
Campaign Package: "NewHeadphoneLaunch_2024-03"
- 小红书: Formatted post + 3 image suggestions
- Instagram: Reformatted post + subtitle video clip
- Strategy: Posting schedule and engagement tactics
- Video Assets: 
  - Original YouTube explainer
  - 30s Instagram clip with burned Chinese subtitles
  - Full English transcript
```
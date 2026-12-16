```yaml
---
name: Cross-Platform Content Production Suite
description: End-to-end content creation workflow spanning social media posts, blog articles, and video transcripts with multilingual subtitles
version: 1.0.0
author: Enterprise Content Automation Team
---

## Service Overview

This unified content production service enables marketing teams to:
- Generate platform-native social media content
- Develop long-form thought leadership articles
- Repurpose video content through transcript extraction
- Create multilingual subtitles for global distribution

**Intended Users:**
- Digital marketing specialists
- Content strategists
- Social media managers
- Global communications teams

**Usage Context:**
- Campaign content creation
- Thought leadership development
- Video content repurposing
- Multilingual content localization

## Usage

**Trigger Phrases:**
- "Create a complete content package about [topic] for our [platform] campaign"
- "Produce a blog post and social media versions from this video transcript"
- "Generate subtitled versions of our campaign video for international markets"

**Required Inputs:**
- Primary content topic or source (text description or video URL)
- Target platforms/formats
- Optional style/length/localization parameters

**Expected Outputs:**
- Platform-formatted social media content
- Published blog article
- Video transcript with subtitles
- Localized versions of all content

**Example Invocations:**
1. "Create a 小红书 post and companion blog article about our new AI features, then generate English and Chinese subtitles for the demo video at youtube.com/example"
2. "Produce a 1500-word thought leadership piece on productivity trends with matching 知乎 and 抖音 content versions"

## Workflow Description

1. **Social Media Content Generation**
   - Role: Creates platform-native posts for Chinese social networks
   - Inputs: Topic title, target platform, optional style/length parameters
   - Outputs: Publish-ready formatted content with image suggestions
   - Hand-off: Blog writer receives content core for article development

2. **Blog Article Development**
   - Role: Expands content into long-form thought leadership pieces
   - Inputs: Core topic from social content, optional research materials
   - Outputs: Complete blog post in distinctive author voice
   - Hand-off: Video processor receives reference materials for transcript creation

3. **Video Transcript Processing**
   - Role: Extracts and cleans video content for repurposing
   - Inputs: Source video URL, optional language/timestamp parameters
   - Outputs: Clean transcript and optional media files
   - Hand-off: Subtitle generator receives video/transcript for localization

4. **Multilingual Subtitle Production**
   - Role: Creates accessible and localized video versions
   - Inputs: Video file and transcript, target languages
   - Outputs: SRT files and/or subtitled video versions
   - Hand-off: Content writer receives localized materials for new social posts

**Continuity Rationale:**
Each stage builds upon the previous output - social posts provide article themes, blog content informs video scripts, transcripts enable localization, and subtitled videos create new posting opportunities.

## Output Format

**Standard Hand-off Structure:**
```json
{
  "content_core": "Primary topic or transcript text",
  "formatted_outputs": {
    "social_media": [],
    "long_form": "",
    "media_files": []
  },
  "localization": {
    "target_languages": [],
    "subtitle_files": []
  },
  "continuity": {
    "campaign_id": "auto-generated",
    "content_phase": "draft/final"
  }
}
```

## Examples & Best Practices

**Multi-Platform Campaign:**
1. Start with social media post generation
2. Expand top-performing posts into blog articles
3. Create video versions of key articles
4. Localize all content for international markets

**Content Repurposing:**
1. Extract transcripts from existing videos
2. Develop blog articles from transcript highlights
3. Create platform-specific social posts
4. Generate subtitles in new languages

**Quality Control:**
- Maintain consistent terminology across formats
- Verify platform-specific formatting before publication
- Validate subtitle synchronization with source video
- Preserve brand voice across all content types
```
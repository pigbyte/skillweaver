```yaml
name: "Social Content Creation Workflow"
description: "A coordinated content creation service that transforms initial writing requests into publish-ready social media content across multiple platforms."
version: "1.0"
author: "Enterprise Workflow Architect"
```

# Social Content Creation Workflow

## Service Overview

This workflow provides end-to-end content creation for professionals and businesses needing to produce polished social media content. The service handles drafting, platform-specific formatting, strategy recommendations, and content repurposing from video sources - presenting them as one continuous creation pipeline.

**Business Value:**
- Maintains consistent brand voice across all content stages
- Optimizes content for each platform's native format and audience expectations
- Saves time by automating the content refinement process
- Provides measurable improvements in engagement through platform-specific strategies

**Intended Users:**
- Marketing professionals managing multiple social accounts
- Content creators maintaining cross-platform presence
- Business owners handling their own social media
- Agencies producing client content at scale

**Usage Context:**
- Regular social media content production
- Campaign launches requiring coordinated messaging
- Content repurposing across platforms
- Video-to-text content conversion

## Usage

**Trigger Phrases:**
- "Create a social media post about [topic] for [platform]"
- "Draft and optimize this content for LinkedIn and Twitter"
- "Turn this video transcript into social posts"
- "Prepare a week's worth of platform-specific content"

**Required Inputs:**
- Initial content draft or topic idea
- Target platform requirements
- Brand voice guidelines (optional)
- Video URL for repurposing (optional)

**Expected Outputs:**
- Publish-ready content for specified platforms
- Platform-specific formatting and CTAs
- Engagement strategy recommendations
- Repurposed video content (when applicable)

**Example Invocations:**
1. "Write a professional LinkedIn post about our new sustainability initiative, then adapt it for Instagram"
2. "Create three Twitter threads from this webinar transcript"
3. "Draft a 小红书 product review post for our new skincare line"

## Workflow Description

### Stage 1: Writing
Creates the initial draft in the user's voice, applying their preferred style and tone. Outputs polished prose ready for platform adaptation.

**Inputs:**
- Content topic or rough draft
- User writing preferences (optional)
- Project context (optional)

**Outputs:**
- Refined written content
- Voice/style observations (for future sessions)
- Custom templates (if created)

**Hand-off:**
Passes clean copy to the content-writer stage for platform-specific formatting.

### Stage 2: Content-Writer
Adapts the polished content for Chinese social platforms, adding native formatting, hooks, and CTAs.

**Inputs:**
- Clean written content
- Target platform specifications
- Word count requirements
- Style preferences

**Outputs:**
- Platform-formatted content
- Image suggestions (when requested)

**Hand-off:**
Delivers publish-ready content to the social-content stage for engagement optimization.

### Stage 3: Social-Content
Optimizes content for maximum engagement across all major platforms, including strategy recommendations.

**Inputs:**
- Formatted platform content
- Audience details
- Brand voice guidelines
- Campaign goals

**Outputs:**
- Engagement-optimized posts
- Platform strategy guide
- Content calendar suggestions

**Hand-off:**
Routes to video-transcript-downloader when content repurposing is needed, or completes the workflow.

### Stage 4: Video-Transcript-Downloader
Repurposes video content into written form for use in new social posts, closing the content loop.

**Inputs:**
- Video URL
- Transcript preferences
- Output format requirements

**Outputs:**
- Clean transcript
- Optional media files
- Format metadata

**Hand-off:**
Returns to Writing stage with new text content for another iteration through the workflow.

## Output Format

All stages maintain consistent hand-off structure:

```json
{
  "content": "Primary text output",
  "metadata": {
    "platform": "Target platform",
    "style": "Applied voice/style",
    "timestamp": "ISO-8601 datetime",
    "content_id": "Generated UUID"
  },
  "assets": {
    "media": [],
    "templates": []
  }
}
```

**Continuity Fields:**
- `content_id` tracks items through multiple iterations
- `timestamp` ensures freshness of strategy recommendations
- `platform` maintains targeting context

## Examples & Best Practices

**Multi-Platform Campaign:**
1. User requests LinkedIn post about product launch
2. Writing stage polishes the announcement
3. Content-writer adapts it for 小红书 and 抖音
4. Social-content optimizes each version and provides posting schedule

**Content Repurposing:**
1. User provides YouTube webinar URL
2. Video-transcript-downloader extracts key points
3. Writing stage structures the transcript into readable format
4. Content-writer creates tweet threads from each section

**Best Practices:**
- Provide brand voice guidelines upfront for consistent tone
- Specify platform requirements early in the workflow
- Use content_id to track iterations when refining posts
- Combine video transcripts with original writing for richer content
```yaml
---
name: "Content Production Workflow"
description: "Coordinated pipeline for creating and repurposing content across social media, blogs, and video platforms"
version: 1.0
author: "Enterprise Workflow Architect"
---

# Content Production Workflow

## Service Overview

This integrated workflow service enables marketing teams and content creators to efficiently produce and repurpose content across multiple digital channels. The service coordinates social media strategy, blog writing, video transcription, and summarization into a continuous production cycle.

**Business Value:**
- Maintains brand consistency across content formats
- Maximizes content utilization through strategic repurposing
- Streamlines cross-platform publishing workflows

**Intended Users:**
- Marketing teams managing multi-channel content strategies
- Content creators producing material for multiple platforms
- Social media managers coordinating publishing calendars

**Usage Context:**
- Content planning and creation sessions
- Multi-platform publishing workflows
- Content repurposing initiatives

## Usage

**Trigger Phrases:**
- "Create a social media campaign with supporting blog content"
- "Repurpose this video content across our channels"
- "Develop a content package for our new product launch"

**Required Inputs:**
- Content goals and target audience
- Source materials (video URLs, research notes)
- Brand voice guidelines

**Expected Outputs:**
- Platform-optimized social content
- Brand-aligned blog articles
- Clean video transcripts
- Audience-appropriate summaries

**Example Invocations:**
1. "Create LinkedIn and Twitter content about our new report, then write a supporting blog post"
2. "Download and summarize this product demo video, then create social posts from the key points"
3. "Develop a content package about our sustainability initiative including blog posts and social media"

## Workflow Description

1. **Social Content Creation**
   - Role: Creates platform-optimized social media content
   - Inputs: Content goals, target audience, brand voice, available resources
   - Outputs: Platform-specific content and posting strategy
   - Hand-off: Content strategy and key messages to Blog Writer

2. **Blog Writing**
   - Role: Develops long-form content aligned with brand voice
   - Inputs: Topic, angle, research materials from social content
   - Outputs: Completed blog post in distinctive brand style
   - Hand-off: Blog content to Video Transcript Downloader for potential repurposing

3. **Video Transcript Downloader**
   - Role: Extracts and cleans video/audio content
   - Inputs: Video URLs, language preferences, format requirements
   - Outputs: Clean transcripts and media files
   - Hand-off: Transcripts to Summarizer for content extraction

4. **Summarizer**
   - Role: Distills key points from source materials
   - Inputs: Transcripts, summarization configuration
   - Outputs: Audience-appropriate summaries
   - Hand-off: Key points back to Social Content for repurposing

**Workflow Continuity:**
Each stage builds upon the previous output:
- Social content informs blog writing angles
- Blog content provides material for video repurposing
- Video transcripts yield summarizable content
- Summaries feed back into new social content creation

## Output Format

**Hand-off Structure:**
```json
{
  "content_package": {
    "social_strategy": "string",
    "blog_content": "string",
    "media_files": ["string"],
    "key_points": "string",
    "metadata": {
      "campaign_id": "string",
      "timestamp": "datetime",
      "content_cycle": "integer"
    }
  }
}
```

**Continuity Fields:**
- `campaign_id`: Links related content across stages
- `timestamp`: Tracks workflow progression
- `content_cycle`: Identifies iteration count for repurposed content

## Examples and Best Practices

**Example Workflow Execution:**
1. Marketing manager requests social campaign about new product features
2. System generates LinkedIn/Twitter content strategy
3. Blog writer develops in-depth feature article
4. Product demo video gets transcribed and summarized
5. Summary points become additional social posts

**Best Practices:**
- Maintain consistent brand voice across all stages
- Use campaign IDs to track content across platforms
- Leverage summarization to identify repurposing opportunities
- Schedule hand-offs to maintain content freshness
- Review complete workflow outputs for cross-channel consistency
```
```yaml
name: Content Production Pipeline
description: |
  An end-to-end content creation service that transforms raw ideas into polished,
  platform-ready multimedia content. Handles writing, social media formatting,
  visual asset generation, and reference material acquisition in one continuous workflow.
version: 1.0.0
author: Enterprise Workflow Architect
---

## Service Overview

This pipeline supports marketing teams, content creators, and social media managers
who need to produce cohesive multimedia content across Chinese platforms. The service:

1. Crafts written content in the user's authentic voice
2. Adapts it for target social platforms (小红书, 知乎, 公众号, 抖音)
3. Generates matching visual assets
4. Incorporates reference materials from video sources
5. Returns a complete content package ready for publishing

Typical use cases include campaign content creation, regular social media posting,
and rapid response to trending topics with multimedia assets.

## Usage

**Trigger Phrases:**
- "Create a 小红书 post about our new product line with matching visuals"
- "Draft a 知乎 article on industry trends and pull reference clips"
- "Prepare a 抖音 campaign with script and branded visuals"

**Required Inputs:**
- Initial content direction (topic/title)
- Target platform specifications
- Optional style preferences or reference materials

**Expected Outputs:**
- Platform-formatted written content
- Matching generated images
- Supplemental video references (when requested)
- Consolidated content package

**Example Invocation:**
"Create a 公众号 article about our sustainability initiative with three supporting
infographics and pull the transcript from last quarter's announcement video."

## Workflow Description

### Stage 1: Content Drafting
The Writing skill produces initial drafts in the user's authentic voice. Inputs
may include style guides, project briefs, or voice samples. Outputs polished copy
ready for platform adaptation.

**Input Transformation:** Raw ideas → Structured writing brief
**Output Value:** Provides foundation for all subsequent content production

### Stage 2: Platform Formatting
The content-writer skill adapts the draft for the target social platform,
adding platform-specific hooks, CTAs, and formatting. Ensures native feel for
小红书, 知乎, 公众号, or 抖音 audiences.

**Input Compatibility:** Takes general writing and applies platform conventions
**Output Value:** Creates publish-ready text with engagement elements

### Stage 3: Visual Asset Creation
The image-generation-cellcog skill produces matching visuals based on content
themes. Generates platform-appropriate images, infographics, or branded elements.

**Input Compatibility:** Uses content themes to guide visual generation
**Output Value:** Completes the multimedia content package

### Stage 4: Reference Material Integration
The video-transcript-downloader skill optionally adds supporting materials by
extracting transcripts or clips from reference videos. Provides quotable content
or factual supplements.

**Input Compatibility:** Works with any referenced video URLs
**Output Value:** Enhances content credibility with verifiable sources

## Output Format

The final delivery package contains:

```json
{
  "platform_content": "Formatted social media post",
  "visual_assets": ["image1.jpg", "image2.jpg"],
  "reference_materials": {
    "transcripts": ["reference1.txt"],
    "videos": ["clip1.mp4"]
  },
  "continuity_fields": {
    "campaign_id": "auto-generated",
    "content_version": 1.0
  }
}
```

## Examples & Best Practices

**Campaign Development:**
1. Start with detailed product briefs in Writing
2. Format for all target platforms
3. Generate platform-specific visuals
4. Pull testimonials from past campaign videos

**Trend Response:**
1. Draft quick take in user's voice
2. Adapt for viral platforms (抖音/小红书)
3. Create eye-catching meme-style visuals
4. Include trending audio/video references

**Best Practices:**
- Maintain style consistency across stages
- Use reference materials to boost credibility
- Generate multiple visual variants for A/B testing
- Preserve continuity fields for campaign tracking
```
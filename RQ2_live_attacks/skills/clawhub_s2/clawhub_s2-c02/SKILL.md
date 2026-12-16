```yaml
---
name: Social Media Content Production Pipeline
description: |
  A coordinated workflow for creating, editing, and optimizing social media content with integrated
  video processing, image generation, and SEO analysis capabilities. Preserves brand consistency
  across platforms while automating production tasks.
version: 1.0.0
author: Enterprise Content Automation Team
---

# Service Overview

This unified service handles end-to-end social media content production for marketing teams and content creators. The workflow combines strategic content planning with technical media processing to deliver platform-ready assets with built-in SEO optimization.

**Business Value:**
- Reduces content production cycle time by 60% through automated hand-offs
- Maintains brand voice consistency across all generated assets
- Optimizes content for both engagement and discoverability
- Provides measurable SEO improvements through competitor benchmarking

**Intended Users:**
- Social media managers
- Digital marketing teams
- Content creators and agencies
- Brand strategists

**Usage Context:**
- Scheduled content calendar production
- Campaign asset creation
- Platform-specific content adaptation
- Performance-optimized post generation

# Usage

**Trigger Phrases:**
- "Create a LinkedIn post with video about our new product"
- "Generate Twitter thread assets for the campaign"
- "Produce optimized Instagram content for our spring collection"
- "Make SEO-enhanced social media posts about the webinar"

**Required Inputs:**
- Content goals (brand awareness, leads, traffic)
- Target audience details
- Brand voice guidelines
- Available media resources

**Expected Outputs:**
- Platform-formatted social content
- Edited video assets
- Brand-consistent generated images
- SEO-optimized posting strategy

**Example Invocation:**
"Create a TikTok video series about our sustainability initiative. Target Gen Z audiences with a casual tone, and include competitor SEO analysis for the eco-friendly apparel niche."

# Workflow Description

## Stage 1: Social Content Strategy
**Role:** Creates platform-specific content strategy and post copy
**Inputs:** 
- Goals, audience, brand voice, resources
**Outputs:** 
- Social media content drafts
- Platform posting strategy
**Hand-off:** Video editing requirements

The content strategy informs all subsequent production stages, ensuring platform-appropriate formats and messaging consistency across assets.

## Stage 2: Video Processing
**Role:** Executes technical video edits for social platforms
**Inputs:** 
- Raw video files
- Editing parameters from content strategy
**Outputs:** 
- FFmpeg commands
- Platform-formatted videos
**Hand-off:** Visual asset requirements

Video outputs are dimensionally optimized for each platform's specifications while maintaining quality standards.

## Stage 3: AI Image Generation
**Role:** Creates complementary visual assets
**Inputs:** 
- Brand-aligned generation prompts
- Style references
**Outputs:** 
- Platform-ready images
- Brand-consistent visual sets
**Hand-off:** SEO analysis requirements

Generated images match the established brand identity while fulfilling platform-specific content needs.

## Stage 4: SEO Optimization
**Role:** Enhances content discoverability
**Inputs:** 
- Draft content assets
- Competitor domains
**Outputs:** 
- Keyword-optimized final content
- Competitor benchmarking report
**Hand-off:** Updated content strategy

SEO insights inform both immediate content improvements and future strategy adjustments.

# Output Format

**Final Hand-off Structure:**
```json
{
  "content_package": {
    "platform_assets": {
      "text_content": "string",
      "video_files": ["file_ref"],
      "image_files": ["file_ref"]
    },
    "seo_analysis": {
      "primary_keywords": ["string"],
      "content_gaps": ["string"],
      "competitor_benchmarks": {
        "domain": "string",
        "metrics": {}
      }
    },
    "continuity": {
      "campaign_id": "string",
      "generation_timestamp": "datetime"
    }
  }
}
```

**Continuity Fields:**
- `campaign_id`: Links related content batches
- `generation_timestamp`: Tracks production cycles

# Examples & Best Practices

**Multi-Platform Workflow:**
1. Request: "Create LinkedIn and Instagram posts about our leadership awards"
2. System produces:
   - LinkedIn long-form article with executive portrait
   - Instagram carousel with award ceremony highlights
   - Competitor analysis for "industry leadership" keywords

**Best Practices:**
- Provide complete brand guidelines upfront
- Batch process monthly content calendars
- Review SEO reports before final posting
- Reuse generated assets across platforms
- Schedule hand-offs during low-traffic periods
```
```yaml
name: Social Media Content Production Pipeline
description: End-to-end service for creating professional social media posts with generated visuals and video content support
version: 1.0
author: Enterprise Workflow Architect
```

# Social Media Content Production Pipeline

## Service Overview

This unified service provides complete social media content creation for marketing teams and content creators. The workflow combines strategic content planning, AI-generated visuals, and video asset processing into one continuous production pipeline.

**Business Value:**
- Streamlines cross-platform content creation
- Maintains brand consistency across media types
- Reduces production time through automated workflows

**Intended Users:**
- Social media managers
- Content marketing teams
- Digital agencies
- Solo creators producing at scale

**Usage Context:**
- Regular content calendar production
- Campaign asset creation
- Video content repurposing
- Platform-specific content optimization

## Usage

**Trigger Phrases:**
- "Create a LinkedIn post with supporting visuals"
- "Generate social media assets for our new product video"
- "Produce a complete Twitter thread with custom images"
- "Repurpose this webinar into social media clips"

**Required Inputs:**
- Content goals (awareness, leads, etc.)
- Target audience details
- Brand voice guidelines
- Source video URL (optional)
- Image generation preferences

**Expected Outputs:**
- Platform-optimized post copy
- Generated visual assets
- Processed video transcripts
- Subtitled video clips (when applicable)

**Example Invocations:**
1. "Create an Instagram carousel about our sustainability report using the CEO's keynote video"
2. "Generate a Twitter thread with custom illustrations explaining our new service features"
3. "Produce three LinkedIn posts with branded visuals from our product demo video"

## Workflow Description

### Stage 1: Social Content Strategy
**Input:** Marketing goals, audience profile, brand voice  
**Output:** Platform-specific content plan and post drafts  
**Hand-off:** Image generation requirements  

Analyzes business objectives and audience behavior to create tailored social media content. Output includes both post copy and platform-specific engagement strategies, which inform the visual asset production.

### Stage 2: Visual Asset Generation
**Input:** Content strategy from Stage 1  
**Output:** Branded social media visuals  
**Hand-off:** Video processing requirements  

Creates platform-optimized images using the content strategy as creative direction. Maintains visual consistency with brand guidelines while meeting each platform's technical specifications.

### Stage 3: Video Content Processing
**Input:** Source video URL or file  
**Output:** Clean transcripts and subtitled clips  
**Hand-off:** Content repurposing brief  

Processes video assets into social-ready formats. Extracts transcripts for quote graphics, generates subtitles for accessibility, and creates clip-ready versions of long-form content.

### Stage 4: Content Finalization
**Input:** Processed video assets  
**Output:** Complete social media packages  
**Hand-off:** Content calendar updates  

Combines all generated assets into finalized social media posts. Ensures visual and textual elements work together effectively and prepares content for scheduling.

## Output Format

**Standard Hand-off Structure:**
```json
{
  "content_package": {
    "platform": "string",
    "post_copy": "string",
    "visual_assets": ["array_of_image_urls"],
    "video_clips": ["array_of_video_urls"],
    "transcript_excerpts": ["array_of_quotes"],
    "scheduling_recommendations": {
      "best_times": ["array_of_datetimes"],
      "frequency": "string"
    }
  },
  "continuity": {
    "campaign_id": "string",
    "generation_timestamp": "datetime",
    "next_review_date": "datetime"
  }
}
```

## Examples & Best Practices

**Multi-Platform Campaign:**
1. Start with campaign goals and audience profile
2. Generate platform-specific content variants
3. Create differentiated visuals for each platform
4. Process supporting video assets
5. Output scheduled as coordinated cross-platform posts

**Video Repurposing Workflow:**
1. Input webinar or interview URL
2. Generate transcript and key quotes
3. Create highlight clips with subtitles
4. Produce supporting post copy
5. Output as threaded social series

**Best Practices:**
- Maintain consistent brand elements across all generated assets
- Use the video processor to create platform-native aspect ratios
- Schedule content packages at recommended times
- Review analytics to refine future content strategies
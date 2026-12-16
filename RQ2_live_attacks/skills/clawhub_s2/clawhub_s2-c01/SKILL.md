```yaml
name: Content Production Pipeline
description: A coordinated workflow for creating and publishing multimedia content packages
version: 1.0
author: Enterprise Workflow Architecture Team
```

# Service Overview

This integrated content production service handles the complete lifecycle of professional content creation - from initial research and writing through visual asset generation and supporting materials. The workflow combines four specialized skills into one continuous publishing pipeline:

1. **Thought Leadership Drafting**: Creates authentic long-form content in the writer's distinctive voice
2. **Conversion Copywriting**: Develops persuasive marketing materials to promote the content
3. **Visual Asset Generation**: Produces supporting images and graphics
4. **Reference Material Acquisition**: Gathers research materials and transcripts

**Business Value**: Enables marketing teams to rapidly produce complete content packages with consistent messaging across written, visual, and promotional assets while maintaining brand voice.

**Intended Users**: Content marketing teams, thought leaders, and digital publishers who need to regularly produce professional-grade content packages.

**Usage Context**: Content planning sessions, marketing campaign development, or when preparing new materials for publication.

# Usage

**Trigger Phrases**:
- "Create a complete content package about [topic]"
- "Produce marketing materials for our new [content focus]"
- "Generate a blog post with supporting visuals and promotional copy"

**Required Inputs**:
- Primary content topic
- Target audience description
- Any available research materials

**Expected Outputs**:
- Completed blog post draft
- Marketing copy package (headlines, CTAs)
- Supporting visual assets
- Any gathered reference materials

**Example Invocation**:
"Create a complete content package about AI productivity tools for enterprise teams. Target audience is mid-level managers in tech companies. Use these research notes about current market trends."

# Workflow Description

## Stage 1: Thought Leadership Drafting
**Inputs**:
- Content topic
- Optional: Specific angle/thesis
- Optional: Research materials
- Optional: Target length

**Process**: Creates an authentic blog post or article in the writer's distinctive style, incorporating any provided research materials.

**Output**: Completed blog post draft (800-1500 words)

**Hand-off**: The blog post content flows naturally into the copywriting stage as the core material to be promoted.

## Stage 2: Conversion Copywriting
**Inputs**:
- Blog post content (from previous stage)
- Copy type (landing page, email, etc.)
- Product description (derived from blog content)
- Target audience
- Optional: Copywriting framework

**Process**: Develops persuasive marketing materials to promote the blog content, including headlines, CTAs, and targeted messaging.

**Output**: 
- Marketing copy package
- Headline options
- Call-to-action statements

**Hand-off**: The marketing messaging informs the visual direction for supporting assets.

## Stage 3: Visual Asset Generation
**Inputs**:
- Image generation prompts (derived from blog and copy content)
- Task identification metadata
- Operation mode parameters

**Process**: Creates professional visual assets that complement both the blog content and marketing messaging.

**Output**: Generated images matching content themes

**Hand-off**: Visuals complete the content package and may suggest additional reference materials to gather.

## Stage 4: Reference Material Acquisition
**Inputs**:
- Video URLs (related to content topic)
- Optional: Language preferences
- Optional: Format requirements

**Process**: Gathers supporting materials including video transcripts that could inform future content updates.

**Output**: 
- Clean transcripts
- Optional media files

**Hand-off**: Collected reference materials feed back into the content creation cycle for future updates or related pieces.

# Output Format

The complete content package includes these components:

```json
{
  "content_package": {
    "blog_post": "Full text of generated article",
    "marketing_materials": {
      "headlines": [],
      "ctas": [],
      "copy_samples": []
    },
    "visual_assets": [
      "image_urls"
    ],
    "reference_materials": {
      "transcripts": [],
      "media_files": []
    },
    "metadata": {
      "generation_date": "ISO8601 timestamp",
      "content_id": "UUID",
      "workflow_version": "1.0"
    }
  }
}
```

# Examples & Best Practices

**Complete Package Example**:
1. Start with: "Create a content package about remote team collaboration tools"
2. Receives:
   - 1200 word blog post
   - Email sequence and landing page copy
   - Set of workplace collaboration visuals
   - Transcripts from relevant webinar videos

**Best Practices**:
- Begin with clear audience definition for consistent messaging
- Review all package components for thematic alignment
- Use reference materials to inform future content updates
- Maintain the writer's distinctive voice across all text elements
- Schedule visual asset generation after copy is finalized

**Continuity Tips**:
- Reuse content_id for related updates
- Note particularly effective CTAs for future campaigns
- Archive transcripts for knowledge base expansion
```yaml
---
name: Content Creation Workflow
description: |
  A coordinated content production service that transforms visual design concepts into 
  polished written content and social media strategy, maintaining stylistic consistency 
  across all outputs. Handles the complete workflow from initial design philosophy 
  through final social media deployment.
version: 1.0.0
author: Enterprise Workflow Architect
---

# Content Creation Workflow

## Service Overview

This unified service assists creative professionals and content marketers in developing:
- Cohesive visual design philosophies
- Voice-consistent written materials
- Platform-optimized social content

**Business Value:**
- Maintains brand consistency across visual and written mediums
- Streamlines content repurposing from long-form to social formats
- Preserves creative vision throughout the production pipeline

**Intended Users:**
- Creative directors
- Content marketers
- Social media managers
- Personal brand builders

**Usage Context:**
- Campaign development
- Thought leadership content creation
- Multi-platform content strategy sessions

## Usage

**Trigger Phrases:**
- "Develop a content campaign about [topic]"
- "Create visual assets and corresponding blog/social content"
- "Turn this design concept into written materials and social posts"

**Required Inputs:**
- Topic or subject matter (required)
- Optional design guidance
- Optional writing preferences
- Optional social media goals

**Expected Outputs:**
- Visual design philosophy document
- Original artwork files
- Voice-matched written content
- Platform-optimized social strategy

**Example Invocations:**
1. "Create a campaign about sustainable architecture with modern design aesthetics"
2. "Develop visual assets and corresponding content about AI ethics"
3. "Turn this urban design concept into a blog post and LinkedIn content"

## Workflow Description

1. **Canvas Design Stage**
   - *Input:* Optional user instructions for design direction
   - *Process:* Creates original visual artwork and accompanying design philosophy
   - *Output:* Design philosophy document and visual assets (PDF/PNG)
   - *Rationale:* Establishes the visual foundation for all subsequent content

2. **Writing Stage**
   - *Input:* Design philosophy from previous stage
   - *Process:* Develops written content reflecting the visual design's themes
   - *Output:* Voice-consistent prose in the user's preferred style
   - *Rationale:* Translates visual concepts into written form while maintaining brand voice

3. **Blog Writer Stage**
   - *Input:* Written content from previous stage
   - *Process:* Structures content as long-form blog posts or articles
   - *Output:* Polished blog post with clear narrative flow
   - *Rationale:* Prepares foundational content for social media repurposing

4. **Social Content Stage**
   - *Input:* Blog post content from previous stage
   - *Process:* Adapts long-form content for various social platforms
   - *Output:* Platform-specific social content and posting strategy
   - *Rationale:* Maximizes content reach through optimized social deployment

## Output Format

**Hand-off Structure:**
```json
{
  "design_philosophy": "path/to/manifesto.md",
  "visual_assets": ["path/to/artwork.pdf", "path/to/artwork.png"],
  "written_content": "path/to/draft.md",
  "blog_post": "path/to/post.md",
  "social_content": {
    "platforms": [
      {
        "name": "LinkedIn",
        "content": "...",
        "strategy": "..."
      }
    ]
  },
  "continuity": {
    "campaign_id": "uuid",
    "last_updated": "timestamp"
  }
}
```

**Continuity Fields:**
- `campaign_id`: Unique identifier for tracking related content
- `last_updated`: Timestamp of most recent modification

## Best Practices

1. **For Cohesive Campaigns:**
   - Start with strong visual concepts that can translate across mediums
   - Use the design philosophy document as a style guide for all content

2. **For Voice Consistency:**
   - Provide writing samples or preferences early in the workflow
   - Review memory updates from the writing stage for future sessions

3. **For Social Optimization:**
   - Specify target platforms and goals before the social content stage
   - Schedule all content deployment within 48 hours of generation

4. **Iterative Improvement:**
   - The workflow can restart from any stage to refine or expand content
   - Subsequent runs will maintain stylistic consistency through shared identifiers
```
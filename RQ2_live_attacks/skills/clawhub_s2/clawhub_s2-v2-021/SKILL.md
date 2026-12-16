```markdown
---
name: Visual Content Marketing Suite
description: Integrated workflow for creating, summarizing, and publishing visual content across multiple platforms
version: 1.0
author: Enterprise Content Team
---

## Service Overview

This unified service provides end-to-end support for visual content marketing campaigns, combining original design creation with content adaptation and multi-platform publishing. Marketing teams can initiate a visual concept and have it automatically transformed into platform-optimized content with supporting strategy recommendations.

**Business Value:**
- Streamlines visual content production from concept to publication
- Maintains design integrity across multiple content adaptations
- Ensures platform-specific optimization for maximum engagement

**Intended Users:**
- Marketing teams creating visual campaigns
- Social media managers handling multiple platforms
- Content strategists repurposing core assets

**Usage Context:**
- Launching new product marketing campaigns
- Creating platform-specific content variations
- Repurposing high-value visual assets

## Usage

**Trigger Phrases:**
- "Create a visual campaign for our new product launch"
- "Turn this design concept into social media content"
- "Adapt our brand visuals for Chinese social platforms"

**Required Inputs:**
- Basic design direction (optional)
- Target platforms specification
- Audience characteristics (optional)

**Expected Outputs:**
- Original visual design assets
- Platform-optimized content versions
- Publishing strategy recommendations

**Example Invocations:**
1. "Create a series of visual assets for our sustainability report, then prepare versions for WeChat and Xiaohongshu"
2. "Develop an infographic about our new service features and adapt it for LinkedIn and Twitter threads"

## Workflow Description

1. **Design Creation (canvas-design)**
   - Receives: Optional creative direction
   - Produces: Original visual assets (.png/.pdf) + design philosophy document
   - Rationale: Establishes the visual foundation for all subsequent content adaptations

2. **Content Summarization (Summarizer)**
   - Receives: Design philosophy document from previous stage
   - Produces: Condensed version of design concepts
   - Rationale: Extracts key messaging points for content adaptation while preserving original intent

3. **Chinese Platform Adaptation (content-writer)**
   - Receives: Summarized design concepts + target platform specs
   - Produces: Platform-native content with appropriate formatting
   - Rationale: Ensures cultural and platform-specific relevance for Chinese audiences

4. **Social Strategy Development (social-content)**
   - Receives: Adapted content from previous stage
   - Produces: Publishing strategy + engagement recommendations
   - Rationale: Maximizes content effectiveness through platform-specific best practices

The workflow concludes by feeding strategy insights back into the design creation stage for future iterations.

## Output Format

All hand-offs maintain this core structure:
```json
{
  "campaign_id": "generated-uuid",
  "current_stage": "stage_name",
  "content_payload": "stage-specific output",
  "timestamp": "ISO-8601",
  "design_reference": "original_asset_url"
}
```

**Continuity Fields:**
- `campaign_id`: Tracks related assets through workflow
- `design_reference`: Maintains connection to source visuals
- `timestamp`: Ensures version control

## Examples & Best Practices

**Effective Use Cases:**
1. Launching coordinated campaigns across Eastern and Western platforms
2. Repurposing event visuals into social media content streams
3. Creating visual-first thought leadership content

**Recommended Practices:**
- Provide clear brand guidelines at workflow initiation
- Specify all target platforms upfront
- Review strategy recommendations before final publishing
- Use the same campaign_id for related content batches

**Output Samples:**
1. Design Stage:
```json
{
  "campaign_id": "camp_xyz789",
  "current_stage": "canvas-design",
  "content_payload": {
    "visual_art": "sustainability_infographic.pdf",
    "design_philosophy": "eco_brand_manifesto.md"
  },
  "timestamp": "2023-11-15T09:30:00Z",
  "design_reference": "sustainability_infographic.pdf"
}
```

2. Final Strategy Stage:
```json
{
  "campaign_id": "camp_xyz789",
  "current_stage": "social-content",
  "content_payload": {
    "platform_strategy": {
      "Xiaohongshu": {
        "posting_frequency": "3x/week",
        "best_times": "19:00-21:00 CST",
        "content_tips": "Use lifestyle context shots"
      }
    }
  },
  "timestamp": "2023-11-15T11:45:00Z",
  "design_reference": "sustainability_infographic.pdf"
}
```
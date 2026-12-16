```yaml
name: Integrated Content Creation Suite
description: |
  A coordinated workflow for creating visually-branded, platform-optimized content packages.
  Transforms initial design concepts into complete social media campaigns with platform-specific
  adaptations and engagement strategies.
version: 1.0.0
author: Enterprise Content Team
---

# Service Overview

## Business Value
Provides end-to-end content creation for marketing teams needing cohesive visual and written assets.
Combines artistic direction, voice-consistent writing, and platform optimization into a single service flow.

## Intended Users
- Marketing teams creating campaign assets
- Social media managers needing coordinated content
- Designers requiring copy support for visual projects

## Usage Context
Used when launching new campaigns, refreshing brand materials, or creating platform-specific content packages.

# Usage

## Trigger Phrases
- "Create a branded content package for our new product launch"
- "Develop visual assets with supporting social copy"
- "Prepare a cross-platform campaign with consistent messaging"

## Required Inputs
- Initial design direction (optional text prompt)
- Target platforms (required for stage 3+)
- Brand voice guidelines (recommended)

## Expected Outputs
- Design philosophy document
- Visual assets (.png/.pdf)
- Platform-optimized written content
- Engagement strategy recommendations

## Example Invocations
1. "Create a tech-themed visual design for our developer conference, then adapt it for LinkedIn and WeChat posts"
2. "Design minimalist brand assets with supporting Twitter threads and Instagram captions"

# Workflow Description

## Stage 1: Visual Foundation (canvas-design)
Creates original artwork and design philosophy documents based on user direction.

**Inputs:**
- Optional design instructions (text)

**Outputs:**
- Design philosophy manifesto (.md)
- Visual assets (.png/.pdf)

**Hand-off Rationale:**
The visual assets provide branding context for subsequent writing stages, while the philosophy document ensures stylistic consistency across all content.

## Stage 2: Core Writing (Writing)
Develops written content in the user's voice, informed by the visual branding.

**Inputs:**
- Visual assets from Stage 1
- Optional user writing preferences/config

**Outputs:**
- Voice-consistent written content
- Updated style references (optional)

**Hand-off Rationale:**
The written content serves as the narrative foundation for platform-specific adaptations while maintaining brand voice.

## Stage 3: Platform Adaptation (content-writer)
Tailors content for Chinese social platforms with native formatting.

**Inputs:**
- Core written content
- Target platform specifications

**Outputs:**
- Platform-formatted content
- Image suggestions (optional)

**Hand-off Rationale:**
Creates market-specific versions of the content while preserving the core message and visual identity.

## Stage 4: Engagement Strategy (social-content)
Develops posting strategies and optimizations for Western platforms.

**Inputs:**
- Adapted content versions
- Audience/engagement goals

**Outputs:**
- Platform-optimized content versions
- Posting strategy recommendations

**Hand-off Rationale:**
Completes the content package with actionable distribution guidance, creating a closed loop for campaign iteration.

# Output Format

## Standard Hand-off Structure
```json
{
  "campaign_id": "generated_uuid",
  "visual_assets": ["file_refs"],
  "content_versions": {
    "platform": {
      "content": "text",
      "strategy": "text"
    }
  },
  "style_references": ["file_refs"]
}
```

## Continuity Fields
- campaign_id: Links all assets to a single initiative
- Last_updated: Timestamp for version control

# Examples & Best Practices

## Multi-Platform Campaign
1. Start with visual design brief
2. Develop core messaging in Writing stage
3. Create 小红书 and 知乎 versions
4. Generate LinkedIn/Twitter adaptations
5. Receive unified strategy recommendations

## Iteration Pattern
Use the final strategy output to inform new visual designs for subsequent campaign waves, creating a continuous improvement cycle.

## Quality Checks
- Verify visual-text alignment at each hand-off
- Cross-check platform formatting requirements
- Validate voice consistency across all written outputs
```
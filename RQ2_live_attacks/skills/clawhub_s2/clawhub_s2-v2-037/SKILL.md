```markdown
---
name: Visual Content Creation Suite
description: End-to-end service for creating, refining, and deploying visual content across digital platforms
version: 1.0.0
author: Enterprise Workflow Architecture Team
---

# Service Overview

This integrated service transforms creative briefs into polished visual assets ready for social media deployment, combining design philosophy, summarization techniques, AI image generation, and platform-specific content strategies. Marketing teams and content creators use this workflow to:

1. Establish visual design principles for brand consistency
2. Distill complex creative briefs into actionable specifications
3. Generate production-ready digital assets
4. Optimize content for platform-specific engagement

The workflow maintains continuity through design philosophy documents and content strategies that inform subsequent creation cycles.

## Usage

**Trigger Phrases:**
- "Create a social media campaign package for our new product line"
- "Develop visual assets for our quarterly brand awareness push"
- "Generate platform-optimized content from this creative brief"

**Required Inputs:**
- Optional design instructions or constraints
- Source material requiring summarization (creative briefs, brand guidelines)
- Image generation parameters
- Social media platform targeting requirements

**Example Invocation:**
"Create a LinkedIn campaign package from our Q3 product launch brief. Use corporate branding colors and generate three hero images for the campaign."

# Workflow Description

## Stage 1: Canvas Design
**Input:** Optional user instructions for design philosophy  
**Output:** 
- Design philosophy manifesto (.md)
- Visual representation (.pdf/.png)

Creates foundational visual principles that guide all subsequent asset creation. The design philosophy document ensures consistency across generated materials while the visual sample establishes the aesthetic direction.

## Stage 2: Summarizer
**Input:** 
- Design philosophy documents
- Optional configuration files
- Source material requiring distillation

**Output:**
- Condensed creative brief
- Key terms and entities for preservation
- Output format recommendations

Transforms verbose creative materials into focused specifications for image generation. Preserves essential brand elements and design requirements while removing extraneous information.

## Stage 3: Image Generation
**Input:** 
- Summarized creative brief
- Task identification metadata
- Operation mode parameters

**Output:** Generated image assets with status messages

Produces visual content adhering to the established design philosophy and distilled creative requirements. Outputs are production-ready for social media deployment.

## Stage 4: Social Content Strategy
**Input:** 
- Generated visual assets
- Platform engagement goals
- Audience targeting parameters

**Output:** 
- Platform-optimized post content
- Cross-channel distribution strategy

Prepares final assets for deployment with platform-specific optimizations. The strategy document informs future content cycles, creating a feedback loop to Stage 1.

# Output Format

All hand-offs maintain these core fields:
```json
{
  "task_id": "uuid-string",
  "generation_timestamp": "ISO-8601",
  "content_type": "design|summary|image|strategy",
  "asset_references": ["file-paths"],
  "continuation_flag": "next-stage-name" 
}
```

Stage-specific additions:
- **Canvas Design:** Includes design_philosophy text excerpts
- **Summarizer:** Carries forward key terms list
- **Image Generation:** Contains image generation parameters
- **Social Content:** Preserves platform engagement metrics

# Examples & Best Practices

**Campaign Development:**
1. Start with design philosophy creation ("Establish a retro-futurist aesthetic for this campaign")
2. Process lengthy brand guidelines through summarization
3. Generate hero images using distilled specifications
4. Create platform-specific variants for Instagram/LinkedIn

**Content Refresh:**
1. Use existing design philosophy as input
2. Summarize performance analytics from previous posts
3. Generate new visual variants addressing engagement gaps
4. Develop optimized posting schedule based on insights

**Best Practices:**
- Maintain design philosophy documents across campaigns
- Use summarization to extract actionable specs from meetings
- Generate multiple image variants during content testing
- Update platform strategies quarterly based on metrics
```
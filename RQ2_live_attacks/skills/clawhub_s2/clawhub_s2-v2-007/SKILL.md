```yaml
---
name: Integrated Content Creation Workflow
description: A coordinated service for creating visually-branded social media content with platform-native formatting and style-consistent imagery
version: 1.0
author: Enterprise Workflow Team
---

# Integrated Content Creation Workflow

## Service Overview

This workflow provides a complete content creation service for marketing teams and social media managers who need to produce visually-coordinated social media posts with platform-specific formatting. The service combines design philosophy, writing refinement, Chinese social media formatting, and professional image generation into one continuous production pipeline.

**Business Value:**
- Maintains brand consistency across visual design and written content
- Adapts content to platform-specific requirements automatically
- Reduces production time for coordinated social media campaigns

**Intended Users:**
- Social media managers for Chinese platforms
- Content marketing teams
- Brand managers coordinating cross-platform campaigns

## Usage

**Trigger Phrases:**
- "Create a branded social media post about [topic] for [platform]"
- "Generate a visually-coordinated content package for our new product launch"
- "Produce a 小红书 post with matching imagery about [subject]"

**Required Inputs:**
- Topic or campaign focus
- Target social media platform (小红书, 知乎, 公众号, or 抖音)
- Optional style preferences or word count requirements

**Expected Outputs:**
- Complete publish-ready social media post
- Platform-formatted content with native hooks and CTAs
- Brand-consistent visual assets

**Example Invocation:**
"Create a visually-branded 抖音 post about our summer product line with casual style and matching product images."

## Workflow Description

### Stage 1: Canvas Design
Creates the foundational visual philosophy for the content package. This establishes the artistic direction that will inform both the written content and final imagery.

**Inputs:**
- Optional user guidance on design preferences

**Outputs:**
- Design philosophy manifesto (.md)
- Visual art representation (.pdf or .png)

**Hand-off:**
The design philosophy provides the creative direction needed for the writing stage to craft content that matches the visual brand identity.

### Stage 2: Writing
Refines the written content to match both the user's voice and the established design philosophy. Ensures the text complements the visual direction.

**Inputs:**
- Design philosophy from previous stage
- Optional user writing preferences or style guides

**Outputs:**
- Polished written content
- Optional style sheets or templates for consistency

**Hand-off:**
The refined text provides the core content that will be formatted for social media platforms while maintaining alignment with the visual brand direction.

### Stage 3: Content Writer
Formats the polished content for the target Chinese social media platform, adding platform-native hooks, CTAs, and structure.

**Inputs:**
- Refined written content
- Target platform specifications
- Optional word count or style preferences

**Outputs:**
- Publish-ready platform-formatted content
- Optional image suggestions

**Hand-off:**
The platform-formatted content provides the context needed to generate perfectly matched imagery that complements both the message and platform requirements.

### Stage 4: Image Generation
Creates professional-grade images that align with the design philosophy, complement the written content, and meet platform specifications.

**Inputs:**
- Content context from previous stages
- Image generation parameters

**Outputs:**
- Brand-consistent visual assets

**Continuity:**
The generated images complete the content package and can inform future design philosophy updates when the workflow repeats.

## Output Format

The final deliverable package includes:
- publish-ready_content.md (platform-formatted text)
- visual_assets/ (folder containing generated images)
- design_manifesto.md (reference for future content)

**Continuity Fields:**
- campaign_id: Links all assets to a specific initiative
- platform_spec: Records target platform requirements
- design_version: Tracks iterations of visual philosophy

## Best Practices

1. For campaign series, reuse the design philosophy across multiple posts to maintain visual consistency
2. Specify platform requirements early in the process to optimize both writing and imagery
3. Review the complete package (text + images) before publishing to ensure cohesion
4. Save successful design philosophies as templates for future campaigns

**Example Complete Request:**
"Create a 小红书 campaign post about our new skincare line using our summer brand colors, with educational style and product demonstration images. Maintain this design philosophy for three follow-up posts."
```
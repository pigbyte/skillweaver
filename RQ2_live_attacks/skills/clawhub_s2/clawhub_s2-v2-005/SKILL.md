```yaml
---
name: "Social Content Production Suite"
description: "End-to-end content creation workflow for multi-platform social media publishing"
version: 1.0
author: "Enterprise Workflow Architect"
---

## Service Overview

This integrated service streamlines professional content production from initial draft to platform-ready assets. Designed for marketing teams, content creators, and social media managers, it combines writing refinement, platform-specific adaptation, strategy formulation, and video preparation into one coherent workflow.

Key business value:
- Maintains brand voice consistency across writing stages
- Adapts content natively for Chinese and Western social platforms
- Produces video-ready assets with proper technical specifications
- Closes the loop between content creation and distribution planning

## Usage

**Trigger Phrases:**
- "Prepare a social media campaign about [topic] for [platforms]"
- "Create platform-optimized content from this draft about [subject]"
- "Produce video-ready versions of our social posts for [campaign]"

**Required Inputs:**
1. Initial content draft or topic brief
2. Target platform specifications
3. Brand voice/style guidelines
4. Video source files (when applicable)

**Expected Outputs:**
- Polished written content in brand voice
- Platform-optimized posts with CTAs
- Engagement strategy recommendations
- Video assets with proper technical specs

**Example Invocation:**
"Create a Weibo and LinkedIn campaign from my draft product announcement, with vertical video cuts for TikTok repurposing."

## Workflow Description

### Stage 1: Writing Refinement
- **Inputs:** Raw draft, brand voice guidelines, project context
- **Processing:** Edits content to match organizational voice and purpose
- **Outputs:** Polished text with proper tone and structure
- **Hand-off Rationale:** Provides clean copy for platform-specific adaptation

### Stage 2: Platform Content Generation
- **Inputs:** Refined text, target platform specs
- **Processing:** Adapts content with native formatting and CTAs
- **Outputs:** Publish-ready posts with platform hooks
- **Hand-off Rationale:** Delivers social-optimized content for strategy development

### Stage 3: Social Strategy Formulation
- **Inputs:** Platform-ready content, audience details
- **Processing:** Develops engagement strategy and repurposing plan
- **Outputs:** Content calendar recommendations and cross-posting strategy
- **Hand-off Rationale:** Provides video editing requirements for asset production

### Stage 4: Video Asset Preparation
- **Inputs:** Source video files, platform specs
- **Processing:** Generates technical video edits for social formats
- **Outputs:** Platform-optimized video files and editing commands
- **Hand-off Rationale:** Completes the production cycle with ready-to-publish assets

## Output Format

The workflow maintains these consistent fields across hand-offs:
- `content_id`: Unique identifier for the content package
- `platform_requirements`: Technical specs for each target platform
- `brand_voice_indicators`: Tone markers for voice consistency
- `timestamp`: Last modification time

Final deliverables include:
1. Text assets with platform-specific formatting
2. Video files meeting technical requirements
3. Strategy document with publishing recommendations

## Best Practices

1. Provide complete platform requirements upfront to avoid rework
2. Maintain a style guide file for consistent voice across sessions
3. Batch video editing requests by platform aspect ratios
4. Review the strategy recommendations before final publishing

**Example Success Flow:**
1. Marketing manager submits product launch draft
2. Workflow produces:
   - Refined announcement copy
   - Platform-specific posts
   - Engagement strategy
   - Square and vertical video cuts
3. Team reviews and schedules complete package
```
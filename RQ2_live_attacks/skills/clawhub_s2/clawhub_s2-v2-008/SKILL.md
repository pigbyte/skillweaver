```yaml
---
name: Multimedia Content Production Pipeline
description: Integrated workflow for creating visual designs, written content, social media posts, and video transcripts as a continuous production service.
version: 1.0.0
author: Enterprise Workflow Architect
---

# Multimedia Content Production Pipeline

## Service Overview

This coordinated workflow transforms creative briefs into publish-ready multimedia assets across four production stages. Marketing teams and content creators use this service to:

1. Establish visual design philosophy for branding materials
2. Develop supporting written content in the organization's voice
3. Generate platform-native social media posts
4. Create video transcripts for accessibility and repurposing

The pipeline maintains continuity through shared design assets and content specifications while allowing each production stage to specialize in its domain.

## Usage

**Trigger Phrases:**
- "Create a campaign package with visuals, copy, and social posts"
- "Produce marketing assets for our new product launch"
- "Develop multimedia materials for our WeChat/抖音 campaign"

**Required Inputs:**
- Optional design guidance (text description)
- Content topic and target platform specifications
- Source video URLs when transcript stage is needed

**Expected Outputs:**
- Cohesive set of production assets including:
  - Design philosophy document
  - Visual assets (.png/.pdf)
  - Written content
  - Platform-formatted social posts
  - Video transcripts

**Example Invocation:**
"Create a Xiaohongshu campaign package for our summer collection including product visuals, three social posts, and transcripts from our launch video at [URL]."

## Workflow Description

### Stage 1: Canvas Design
**Input:** Optional user instructions for design direction  
**Output:** 
- Design philosophy manifesto (.md)
- Visual artwork (.png/.pdf)  
**Hand-off:** Writing stage receives design philosophy to inform content creation

The visual design establishes the creative foundation, with its manifesto document ensuring subsequent written content aligns with the established aesthetic principles.

### Stage 2: Writing
**Input:** 
- Design philosophy from previous stage
- Optional configuration files (style preferences, contacts)  
**Output:** 
- Written content matching organizational voice
- Optional style guides or templates  
**Hand-off:** Content Writer receives core text assets

This stage adapts the visual design concepts into prose, maintaining brand consistency across mediums while preparing content for platform-specific formatting.

### Stage 3: Content Writer
**Input:** 
- Written content from previous stage
- Target platform specifications  
**Output:** 
- Platform-formatted social content
- Optional image suggestions  
**Hand-off:** Video Transcript Downloader receives reference materials

The content gets optimized for each social platform's conventions, including appropriate CTAs and formatting while preserving the original design vision.

### Stage 4: Video Transcript Downloader
**Input:** 
- Source video URLs
- Optional transcript preferences  
**Output:** 
- Clean transcripts
- Optional media files  
**Hand-off:** Transcripts return to Canvas Design for visual treatment

Transcripts complete the multimedia package, providing accessible text versions of video content that can be redesigned as visual assets.

## Output Format

All stages produce:
- Task timestamp (ISO 8601)
- Session identifier
- Stage-specific output files

Hand-off payloads include:
```json
{
  "session_id": "uuid",
  "previous_stage": "stage_name",
  "output_files": [
    {"type": "file_type", "path": "file_location"}
  ],
  "continuation_token": "base64"
}
```

## Best Practices

1. Start with clear design direction in Stage 1 to ensure cohesive outputs
2. Use the Writing stage's configuration files to maintain brand voice consistency
3. Specify all platform requirements before Stage 3 execution
4. Process video transcripts last to incorporate references to other assets

**Example Production Cycle:**
1. Create product launch visual theme
2. Write announcement copy using the visual style guide
3. Format copy for WeChat/知乎 platforms
4. Transcribe launch event videos using consistent terminology
5. Return to design stage to create transcript-based infographics
```
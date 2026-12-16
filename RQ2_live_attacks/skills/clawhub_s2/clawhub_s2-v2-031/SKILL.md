```yaml
---
name: "Multimedia Content Production Pipeline"
description: "End-to-end service for creating and processing multimedia assets including AI-generated images, video editing, transcript extraction, and subtitle generation"
version: 1.0
author: "Enterprise Workflow Architect"
---

# Multimedia Content Production Pipeline

## Service Overview

This integrated service provides professional multimedia content creation and processing for marketing teams, content creators, and media production specialists. The workflow combines AI-powered image generation with video processing capabilities to deliver production-ready assets.

Key business value:
- Unified interface for complex multimedia workflows
- Consistent quality across generated and processed assets
- Automated hand-offs between specialized processing stages

Intended users:
- Social media content teams
- Marketing departments
- Video production specialists
- Localization teams

Usage context:
- Marketing campaign asset creation
- Social media content production
- Video tutorial/educational material preparation
- Multilingual content localization

## Usage

**Trigger Phrases:**
- "Create a promotional video with generated visuals and subtitles"
- "Produce a social media post with custom images and captioned video"
- "Generate marketing materials with consistent branding"

**Required Inputs:**
1. Initial image generation prompt (text description)
2. Video processing parameters (editing instructions)
3. Content source URLs (for download/transcription)
4. Subtitle preferences (language, formatting)

**Expected Outputs:**
- Final processed video with burned-in subtitles
- Generated image assets
- Clean transcripts
- SRT subtitle files

**Example Invocation:**
"Create a product demo video showing our new smartwatch in action. Generate lifestyle images of people using the watch, edit the demo footage to 30 seconds, add English subtitles, and provide a transcript."

## Workflow Description

### Stage 1: AI Image Generation
- **Role:** Creates initial visual assets using CellCog's AI models
- **Inputs:** Text prompt describing desired images, task label, operational mode
- **Outputs:** Generated image files with metadata
- **Hand-off:** Passes generated images to video editor for integration

The image generation establishes the visual foundation for multimedia content, providing assets that can be incorporated into videos or used as standalone marketing materials.

### Stage 2: FFmpeg Video Editing
- **Role:** Processes and edits video content
- **Inputs:** Video files (generated or provided), editing parameters
- **Outputs:** Edited video file, FFmpeg command log
- **Hand-off:** Passes processed video to transcript/download service

Video editing prepares the content for final distribution by applying professional-grade adjustments and ensuring technical compatibility.

### Stage 3: Video Transcript Download
- **Role:** Extracts text content and additional media assets
- **Inputs:** Video URLs or files, language preferences
- **Outputs:** Clean transcripts, optional audio/video files
- **Hand-off:** Passes media files to subtitle processing

Transcript extraction enables content repurposing and accessibility while maintaining synchronization with the visual elements.

### Stage 4: Subtitle Generation
- **Role:** Creates and integrates subtitles/captions
- **Inputs:** Video files, language settings, formatting options
- **Outputs:** SRT files, burned-in subtitles, text transcripts
- **Hand-off:** Completes cycle with final assets ready for distribution

Subtitle processing ensures content accessibility and prepares materials for multilingual distribution, completing the production pipeline.

## Output Format

All stages maintain consistent metadata including:
- `task_id`: Unique identifier for the production request
- `timestamp`: Processing time marker
- `asset_type`: Classification of output (image/video/transcript)
- `content_hash`: Integrity verification checksum

Final deliverables are packaged with:
1. Primary media files (images/videos)
2. Supporting assets (transcripts/subtitles)
3. Production log with quality metrics

## Examples and Best Practices

**Typical Production Scenario:**
1. Marketing team requests product launch assets
2. Pipeline generates lifestyle images
3. Edits product demo footage
4. Creates multilingual subtitles
5. Delivers complete media package

**Best Practices:**
- Provide detailed image prompts for consistent branding
- Specify exact video editing requirements upfront
- Test subtitle visibility before finalizing
- Verify transcript accuracy against source material

**Quality Control:**
- Review generated images for brand compliance
- Check video edits for smooth transitions
- Validate subtitle synchronization
- Proofread transcripts for accuracy
```
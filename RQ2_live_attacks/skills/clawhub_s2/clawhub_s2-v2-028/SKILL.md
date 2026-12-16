```yaml
---
name: Creative Content Production Suite
description: End-to-end service for creating, summarizing, and processing visual and video content
version: 1.0.0
author: Enterprise Workflow Architecture Team
---

# Creative Content Production Suite

## Service Overview

This integrated service provides professional content creation capabilities for marketing teams, designers, and media production specialists. The workflow combines visual design generation with content summarization and video processing to deliver complete media assets ready for distribution.

**Business Value:**
- Streamlines content production by combining design, summarization, and video processing
- Maintains consistency across different media formats
- Reduces manual hand-offs between creative tools

**Intended Users:**
- Marketing content creators
- Social media managers
- Corporate communications teams
- Training material developers

**Usage Context:**
- Campaign asset development
- Social media content creation
- Internal communications materials
- Training video production

## Usage

**Trigger Phrases:**
- "Create a marketing poster with summarized video content"
- "Design visual assets for this video transcript"
- "Generate branded content from this source material"
- "Produce social media materials with captions"

**Required Inputs:**
- Initial design guidance (optional)
- Source content for summarization (optional)
- Video URLs for processing (when applicable)

**Expected Outputs:**
- Final visual design package (.png/.pdf)
- Content summary (text)
- Processed video assets with subtitles

**Example Invocations:**
1. "Create a training poster summarizing this webinar video"
2. "Design an infographic from these research findings"
3. "Produce social media assets with captions for this product video"

## Workflow Description

### Stage 1: Canvas Design
Creates original visual designs based on provided guidance or philosophy. Outputs serve as the foundation for subsequent content integration.

**Inputs:**
- Optional user instructions for design direction

**Outputs:**
- Design philosophy document (.md)
- Visual art file (.png or .pdf)

**Hand-off to:** Summarizer

### Stage 2: Summarizer
Condenses source material while maintaining key information. The summary provides textual content that can be incorporated into visual designs.

**Inputs:**
- Configuration settings (optional)
- Memory/context file (optional)
- Contact information (optional)

**Outputs:**
- Content summary (text)
- Processed source record (optional)
- Key terms list (optional)
- Output format specification (optional)

**Hand-off to:** Video Transcript Downloader

### Stage 3: Video Transcript Downloader
Retrieves video content and generates transcripts for integration with visual materials or standalone use.

**Inputs:**
- Video URL (required)
- Language preferences (optional)
- Timestamp inclusion flag (optional)
- Output format specifications (optional)

**Outputs:**
- Clean transcript (text)
- Video file (optional)
- Audio file (optional)
- Subtitles file (optional)
- Available formats list (optional)

**Hand-off to:** Video Subtitles

### Stage 4: Video Subtitles
Enhances video accessibility through subtitle generation and integration, completing the media production cycle.

**Inputs:**
- Video/audio file (required)
- Subtitle generation flags (optional)
- Translation preferences (optional)
- Output path specification (optional)

**Outputs:**
- Text transcript (optional)
- SRT subtitle file (optional)
- Video with burned-in subtitles (optional)

**Hand-off to:** Canvas Design (completing the cycle)

## Output Format

**Hand-off Structure:**
All stages maintain consistent metadata including:
- Task identifier (auto-generated)
- Timestamp of processing
- Source reference (when applicable)
- Processing parameters

**Continuity Fields:**
- `task_id`: Unique identifier for the workflow instance
- `processing_chain`: Sequence of stages completed
- `content_type`: Classification of produced assets
- `version_tag`: Revision marker for iterative workflows

## Examples and Best Practices

**Typical Workflow:**
1. Start with design creation for a marketing campaign
2. Summarize product information for inclusion in visuals
3. Process related video content for social media distribution
4. Generate subtitled versions for accessibility

**Best Practices:**
- Begin with clear design objectives when initiating the workflow
- Use the summarization stage to refine messaging before visual integration
- Maintain consistent branding across all output formats
- Verify subtitle accuracy before finalizing video outputs

**Quality Checks:**
- Validate design philosophy alignment with brand guidelines
- Audit summary outputs for completeness and accuracy
- Review video processing outputs for technical quality
- Test subtitle synchronization with video content
```
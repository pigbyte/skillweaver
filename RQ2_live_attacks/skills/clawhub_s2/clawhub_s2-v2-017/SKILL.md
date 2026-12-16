```yaml
---
name: video-processing-pipeline
description: A coordinated workflow for downloading, transcribing, editing, and summarizing video content
version: 1.0
author: Enterprise Workflow Architect
---

# Video Processing Pipeline

## Service Overview

This integrated service provides end-to-end video content processing for knowledge workers, researchers, and content creators. The pipeline handles everything from initial media acquisition to final summarized output, making it valuable for:

- Academic research and citation workflows
- Content repurposing for social media
- Corporate communications and training material production
- Media analysis and reporting

The service combines specialized capabilities into one coherent business function while maintaining proper separation of concerns between processing stages.

## Usage

**Trigger Phrases:**
- "Process this video for our research documentation"
- "Create an edited version with subtitles and a summary"
- "Prepare this YouTube content for our internal knowledge base"

**Required Inputs:**
- Source video URL
- Processing preferences (optional):
  - Language requirements
  - Timestamp inclusion
  - Editing parameters
  - Summary format requirements

**Expected Outputs:**
- Processed video file (edited/subtitled)
- Transcript document
- Content summary

**Example Invocation:**
"Please process this conference talk video (https://example.com/talk) with English subtitles, trim to 15 minutes, and provide a 300-word summary for our research archive."

## Workflow Description

### Stage 1: Content Acquisition (video-transcript-downloader)
Downloads and extracts core media assets from the source URL. Produces:
- Raw video/audio files
- Clean transcript text
- Available subtitle files

**Output Hand-off:**
The downloaded media files and transcript provide the foundation for subsequent processing stages. The video file serves as input for subtitle generation.

### Stage 2: Subtitle Processing (video-subtitles)
Enhances accessibility and usability through:
- SRT subtitle generation
- Transcript refinement
- Optional subtitle burning/embedding

**Output Hand-off:**
The processed video with integrated subtitles and refined transcript enables precise editing in the next stage while maintaining content context.

### Stage 3: Editorial Refinement (FFmpeg Video Editor)
Performs structural improvements:
- Precision trimming/cutting
- Format conversion
- Aspect ratio adjustment
- Quality optimization

**Output Hand-off:**
The finalized video edit, now in its optimal form, serves as the authoritative source for content summarization.

### Stage 4: Knowledge Extraction (Summarizer)
Distills key content into actionable formats:
- Executive summaries
- TL;DR versions
- Audience-specific condensations

**Output Hand-off:**
The summary and any identified key terms feed back into the research workflow, potentially triggering new content acquisition requests.

## Output Format

All stages maintain consistent hand-off structure:
```json
{
  "media_assets": {
    "video_file": "path/or/url",
    "transcript": "text_content",
    "subtitles": "path/or/url"
  },
  "processing_metadata": {
    "source_url": "original_reference",
    "processing_timestamp": "ISO8601",
    "stage_specific": {}
  },
  "knowledge_output": {
    "summary": "condensed_content",
    "key_terms": ["list", "of", "entities"]
  }
}
```

## Examples & Best Practices

**Research Use Case:**
1. Download academic lecture video
2. Generate precise subtitles
3. Trim to key segments
4. Produce literature-ready summary

**Content Repurposing:**
1. Acquire source material
2. Add branded subtitles
3. Resize for platform specs
4. Create social media teaser summary

**Best Practices:**
- Specify language requirements early
- Define output format needs upfront
- Chain processing requests when possible
- Preserve source references throughout
```
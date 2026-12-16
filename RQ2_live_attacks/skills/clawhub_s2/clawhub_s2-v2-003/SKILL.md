```yaml
---
name: "Content Production Pipeline"
description: "End-to-end content creation service combining writing, social media formatting, video editing, and transcript processing"
version: 1.0
author: "Enterprise Workflow Architect"
---

# Content Production Pipeline

## Service Overview

This integrated service streamlines professional content production by combining four specialized stages: initial drafting, social media formatting, video post-production, and transcript processing. The pipeline serves marketing teams, content creators, and digital strategists who need to produce polished multi-format content from raw materials.

The workflow maintains continuity across stages while preserving each component's specialized capabilities. Users benefit from a unified production process that handles text refinement, platform-specific formatting, video optimization, and transcript extraction as a coordinated service.

## Usage

**Trigger Phrases:**
- "Create a social media post about [topic] and prepare supporting video content"
- "Produce a formatted content package for [platform] with transcript and edited video"
- "Generate a complete media asset from this draft including optimized video"

**Required Inputs:**
1. Initial content draft or topic brief
2. Target platform specifications
3. Source video materials (optional)
4. Reference URLs for transcript extraction (optional)

**Expected Outputs:**
- Platform-formatted written content
- Edited video assets
- Clean transcripts
- Updated style references for future content

**Example Invocation:**
"Create a Xiaohongshu post about our new product features, edit the demo video to 1:1 aspect ratio, and provide a clean Chinese transcript with timestamps."

## Workflow Description

### Stage 1: Writing
Refines raw content into polished prose matching the user's voice and intent. Handles structural improvements, tone adjustments, and technical accuracy while preserving the original message's core.

**Inputs:**
- Raw draft content or topic outline
- Optional style guides (config.yaml)
- User writing patterns (memory.md)
- Contact references (contacts.md)
- Project context (project.md)

**Outputs:**
- Refined written content
- Updated style references
- Template artifacts for reuse

**Hand-off:**
The polished content moves to platform-specific formatting, carrying forward any platform requirements specified in the project context.

### Stage 2: Content Writer
Transforms the refined content into platform-native formats for Chinese social media, complete with appropriate hooks, CTAs, and structural elements.

**Inputs:**
- Polished content from Writing stage
- Target platform specifications
- Style preferences
- Word count requirements

**Outputs:**
- Publish-ready formatted content
- Platform-specific image suggestions

**Hand-off:**
Formatted content moves to video production when visual assets require editing, or directly to transcript processing when video source materials need extraction.

### Stage 3: FFmpeg Video Editor
Processes video assets to complement the formatted content, executing precise edits based on the content package requirements.

**Inputs:**
- Source video files
- Editing specifications (cuts, aspect ratios)
- Output format requirements

**Outputs:**
- FFmpeg command scripts
- Edited video files

**Hand-off:**
Edited videos move to transcript extraction, with metadata preserved for timestamp alignment between video edits and transcript segments.

### Stage 4: Video Transcript Downloader
Produces clean transcripts from source videos, maintaining alignment with edited video segments when applicable.

**Inputs:**
- Video URLs or files
- Language specifications
- Timestamp requirements

**Outputs:**
- Paragraph-formatted transcripts
- Source video/audio files
- Subtitles (when requested)

**Hand-off:**
Transcripts return to the Writing stage as reference materials for future content updates or derivative works, completing the production cycle.

## Output Format

All stages maintain these continuity fields:
- `content_id`: Unique identifier for the content package
- `stage_timestamp`: Processing time for each stage
- `platform_spec`: Target platform requirements
- `style_reference`: Active style guidelines

Video-specific outputs include:
- `edit_parameters`: Applied video transformations
- `time_alignment`: Transcript-to-video mapping

## Best Practices

1. **Content Packages**: Group related assets using the `content_id` field for traceability
2. **Style Preservation**: Update memory.md after significant style decisions
3. **Video-Text Alignment**: Process transcripts before final content polish when possible
4. **Platform Testing**: Verify formatted content renders correctly before publication

## Examples

**Complete Production Request:**
1. User provides rough draft about product launch
2. Writing stage polishes for professional tone
3. Content Writer formats for Zhihu Q&A style
4. FFmpeg Editor adjusts promo video to 16:9
5. Transcript Downloader extracts English captions
6. Writing stage uses transcript to create FAQ supplement

**Iterative Improvement:**
1. Transcript identifies key product mentions
2. Writing stage emphasizes these in social copy
3. Content Writer reformats with new CTAs
4. FFmpeg Editor highlights mentioned features
```
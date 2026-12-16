```yaml
---
name: Content Production Workflow
description: A coordinated service for creating, refining, and repurposing written and video content
version: 1.0.0
author: Enterprise Workflow Architect
---

# Content Production Workflow

## Service Overview

This integrated workflow service enables professional content creators to efficiently produce and adapt written and video materials across multiple formats. The service combines voice-consistent writing with media processing capabilities to support content repurposing workflows.

**Business Value:**
- Maintains author's distinctive voice across all content formats
- Streamlines production of blog content with integrated research-to-publishing support
- Enables efficient adaptation of video materials into written content and subtitled formats

**Intended Users:**
- Professional bloggers and thought leaders
- Content marketers producing multi-format materials
- Technical writers creating supporting documentation

**Usage Context:**
- Content creation workflows requiring both original writing and media adaptation
- Repurposing existing video materials into written formats
- Producing accessible content with subtitles and transcripts

## Usage

**Trigger Phrases:**
- "Create a blog post about [topic] incorporating this video reference"
- "Turn this recorded discussion into a polished article with subtitles"
- "Produce a thought leadership piece with supporting video materials"

**Required Inputs:**
- Topic or subject matter
- Source materials (optional research notes or video references)
- Any specific style preferences or target formats

**Expected Outputs:**
- Final written content in the author's voice
- Processed video materials with subtitles/transcripts
- Continuous workflow markers for ongoing content production

**Example Invocations:**
1. "Write a 1200-word article about AI ethics trends, using this conference recording as reference material"
2. "Create a blog post summarizing my key takeaways from this webinar, with cleaned-up subtitles"
3. "Develop a thought leadership piece on productivity hacks incorporating these three video clips"

## Workflow Description

### Stage 1: Content Drafting (Writing)
Creates initial written content in the author's distinctive voice. Handles drafting, editing, and refinement of prose for various formats.

**Inputs:**
- Topic and context (from user request)
- Optional configuration files (style preferences, memory patterns)

**Outputs:**
- Polished written content
- Updated style references for consistency

**Hand-off:**
Passes draft content to blog formatting stage when long-form output is required.

### Stage 2: Blog Formatting (blog-writer)
Specializes the written content into blog-appropriate format with proper structure and voice consistency.

**Inputs:**
- Draft content from Writing stage
- Specific blog parameters (length, angle)

**Outputs:**
- Final blog post ready for publication
- Research integration (when applicable)

**Hand-off:**
Triggers media processing when video references are included in the content.

### Stage 3: Media Acquisition (video-transcript-downloader)
Retrieves and processes referenced video materials, extracting usable transcripts.

**Inputs:**
- Video URLs referenced in content
- Language and format preferences

**Outputs:**
- Clean transcripts of source materials
- Original video/audio files (when needed)

**Hand-off:**
Passes video materials to subtitle processing when accessibility formats are required.

### Stage 4: Subtitle Processing (video-subtitles)
Creates accessible versions of video materials with subtitles and translations.

**Inputs:**
- Video files from acquisition stage
- Subtitle parameters (language, format)

**Outputs:**
- Subtitled video versions
- Standalone transcript files

**Hand-off:**
Completes the cycle by returning to Writing stage for content refinement based on processed materials.

## Output Format

**Standard Hand-off Structure:**
```json
{
  "content": "Primary text output",
  "media_references": [
    {
      "type": "video/transcript",
      "identifier": "source-reference",
      "processed_formats": ["srt", "burned"]
    }
  ],
  "continuity": {
    "workflow_id": "session-identifier",
    "last_updated": "timestamp"
  }
}
```

**Continuity Fields:**
- workflow_id: Maintains context across stages
- last_updated: Ensures version consistency

## Examples and Best Practices

**Effective Use Cases:**
1. Creating blog posts with embedded video references
2. Repurposing webinar recordings into multiple content formats
3. Developing consistent voice across written and video materials

**Recommended Patterns:**
- Begin with clear topic definition and angle
- Process all media references before final content polish
- Verify subtitle accuracy before finalizing video materials

**Quality Checks:**
- Voice consistency across all text outputs
- Proper attribution of source materials
- Accessibility compliance for video outputs
```
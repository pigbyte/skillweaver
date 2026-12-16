```yaml
---
name: "Video Content Production Suite"
description: "A coordinated workflow for creating, summarizing, and captioning video-based content"
version: "1.0"
author: "Enterprise Workflow Architect"
---

## Service Overview

This integrated service transforms raw video content into polished, summarized, and captioned materials suitable for business communications. The workflow serves knowledge workers who need to:

- Create executive summaries from video meetings or presentations
- Generate professional transcripts with accurate captions
- Develop written materials derived from video sources
- Maintain consistency across multimedia content versions

The service is particularly valuable for:
- Learning and development teams creating training materials
- Corporate communications preparing executive briefings
- Legal and compliance teams documenting video evidence
- Marketing teams repurposing webinar content

## Usage

**Trigger Phrases:**
- "Prepare a summarized transcript of this video presentation"
- "Create captioned versions of this training video"
- "Draft an executive summary from this recorded meeting"
- "Produce a written report based on this video content"

**Required Inputs:**
- Video URL or file
- Optional configuration files for writing style preferences
- Optional target language specifications for translations

**Expected Outputs:**
- Final written documents (reports, summaries)
- Video transcripts with optional captions
- Structured summaries of video content
- Style-consistent written materials

**Example Invocations:**
1. "Summarize yesterday's all-hands meeting video and prepare a 500-word report with captions"
2. "Create an English transcript of this German training video with burned-in subtitles"
3. "Draft a concise summary of this product demo video for our sales team"

## Workflow Description

The service executes as a continuous four-stage process:

1. **Writing Stage**  
   Prepares initial written frameworks and templates for the final deliverables. Uses any available style guides or memory references to maintain consistency with organizational standards. Produces document outlines and structured writing samples that will incorporate the summarized video content.

2. **Summarizer Stage**  
   Processes the video transcript to extract key points and create condensed versions. Maintains fidelity to the original content while adapting length and emphasis for the target audience. Outputs structured summaries that align with the writing framework.

3. **Video Transcript Downloader**  
   Fetches the source video content and generates accurate transcripts. Handles various video formats and can extract specific components (audio, subtitles) as needed. Ensures the raw material is properly prepared for subsequent processing.

4. **Video Subtitles Stage**  
   Creates professional captioning and transcription outputs. Can generate soft or hard-coded subtitles, handle translations, and produce multiple output formats. Finalizes the multimedia components that will complement the written materials.

The workflow completes when all components are prepared, returning to the Writing stage to incorporate any final refinements before delivering the complete package.

## Output Format

The service produces coordinated outputs with consistent metadata:

```json
{
  "document_version": {
    "written_materials": "string",
    "summary_version": "string",
    "transcript_reference": "string"
  },
  "multimedia_assets": {
    "video_reference": "string",
    "subtitle_files": ["string"],
    "transcript_files": ["string"]
  },
  "continuity_metadata": {
    "task_id": "string",
    "last_processed": "timestamp",
    "content_checksum": "string"
  }
}
```

## Examples and Best Practices

**Typical Use Case:**
A compliance officer needs to document a recorded training session:
1. Writing stage prepares the report template
2. Summarizer creates the key takeaways
3. Downloader gets the clean transcript
4. Subtitles stage generates accessible versions
5. Writing stage incorporates all components into final deliverable

**Best Practices:**
- Maintain configuration files for consistent organizational style
- Use checksums to verify content integrity through the workflow
- Process long videos in logical segments for better summarization
- Validate subtitle synchronization before finalizing burned-in versions
- Archive intermediate versions for audit purposes

**Quality Controls:**
- Word count verification against requirements
- Format consistency checks for subtitles
- Summary fidelity audits against source
- Voice and tone alignment with organizational style
```
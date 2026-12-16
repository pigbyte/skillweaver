```yaml
---
name: Content Production Pipeline
description: |
  A coordinated workflow for creating, summarizing, and repurposing written content 
  across multiple formats while maintaining consistent voice and quality standards.
version: 1.0.0
author: Enterprise Workflow Architect
---

# Content Production Pipeline

## Service Overview

This integrated service streamlines professional content creation by combining four specialized skills into one continuous workflow:

1. **Original Composition**: Drafting and refining written content in the user's authentic voice
2. **Knowledge Compression**: Creating faithful summaries of source materials
3. **Thought Leadership**: Developing opinionated long-form articles
4. **Media Repurposing**: Extracting transcripts from video content for reuse

**Business Value**:
- Maintains consistent voice across all content types
- Enables efficient repurposing of existing materials
- Provides audit trails for content provenance
- Supports multi-format publishing workflows

**Intended Users**:
- Content strategists
- Marketing teams
- Thought leaders
- Knowledge managers

**Usage Context**:
- Blog/article production
- Research distillation
- Video content repackaging
- Executive communications

## Usage

**Trigger Phrases**:
- "Create a blog post about [topic] incorporating these research materials"
- "Summarize this meeting transcript and turn it into a thought leadership piece"
- "Download this interview video and prepare a written version of the key points"

**Required Inputs**:
- Initial content request (writing prompt, source material, or media URL)
- Optional configuration files (style preferences, memory context)

**Expected Outputs**:
- Finished written content in requested format
- Supporting materials (transcripts, templates, style guides)
- Memory updates for continuity

**Example Invocation**:
1. Start with source material: "Summarize these customer interviews into key insights"
2. Pipeline produces draft blog post
3. Optionally download source videos for transcript verification
4. Final polished article with citations to original sources

## Workflow Description

### Stage 1: Writing
**Role**: Creates initial drafts and revisions in the user's authentic voice  
**Inputs**: 
- Content specifications
- Voice/style preferences (via config.yaml)
- Contextual memory (memory.md)

**Outputs**:
- Polished written content
- Updated style references
- Reusable templates

**Hand-off**: Output serves as source material for summarization or becomes final content if no further processing required.

### Stage 2: Summarizer
**Role**: Compresses source materials while preserving key claims  
**Inputs**:
- Original content from Writing stage
- Summarization parameters
- Entity tracking lists

**Outputs**:
- Condensed version maintaining original meaning
- Term/acronym registry
- Format specifications

**Hand-off**: Summary provides foundation for blog post development or executive briefing.

### Stage 3: Blog Writer
**Role**: Develops long-form thought leadership content  
**Inputs**:
- Summarized materials
- Research references
- Target length/format

**Outputs**:
- Complete blog post/article
- Structured arguments
- Cited sources

**Hand-off**: Final article may trigger need for supporting media acquisition.

### Stage 4: Video Transcript Downloader
**Role**: Acquires source transcripts for verification or repurposing  
**Inputs**:
- Source media URLs
- Language/timestamp preferences

**Outputs**:
- Clean text transcripts
- Original media files
- Format specifications

**Hand-off**: Transcripts feed back into Writing stage for incorporation or standalone use.

## Output Format

All stages produce:
- Primary content output (string)
- Optional metadata (JSON/file)
- Continuity markers (session/task IDs)

Standard payload structure:
```json
{
  "content": "<primary output>",
  "metadata": {
    "source": "<origin reference>",
    "style": "<applied voice parameters>",
    "continuity_id": "<workflow session identifier>"
  },
  "attachments": [
    {"type": "<file type>", "purpose": "<usage description>"}
  ]
}
```

## Examples & Best Practices

**Multi-stage Workflow Example**:
1. User requests: "Turn these customer interviews into a 1000-word blog post"
2. Writing stage creates initial draft
3. Summarizer extracts key insights
4. Blog writer develops structured article
5. Video downloader acquires source transcripts (if needed)
6. Final output combines written analysis with cited sources

**Single-stage Use Case**:
- "Proofread this executive summary" uses only Writing stage
- "Download this interview transcript" uses only Video Transcript Downloader

**Continuity Tips**:
- Maintain memory.md for consistent voice across sessions
- Use style_sheet outputs to standardize future content
- Preserve continuity_id when iterating on drafts
```
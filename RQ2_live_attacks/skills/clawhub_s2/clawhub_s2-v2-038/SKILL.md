```yaml
---
name: Creative Content Production Workflow
description: A coordinated workflow for producing creative content from concept to final output, integrating visual design, summarization, media processing, and writing.
version: 1.0.0
author: Enterprise Workflow Architect
---

# Creative Content Production Workflow

## Service Overview

This workflow provides an end-to-end creative content production service that transforms initial design concepts into polished deliverables. The service combines visual design creation, content summarization, media processing, and professional writing into a continuous production chain.

**Business Value:**
- Streamlines creative content production by coordinating specialized skills
- Maintains consistent quality across visual and textual components
- Preserves design intent through all processing stages
- Provides audit trail of creative decisions and transformations

**Intended Users:**
- Marketing teams creating campaign materials
- Content producers developing multi-format assets
- Designers needing written content to accompany visuals
- Researchers compiling visual summaries of complex topics

**Usage Context:**
- Campaign material development
- Educational content creation
- Research dissemination packages
- Multi-format content production

## Usage

**Trigger Phrases:**
- "Create a visual summary of this video content"
- "Design an infographic from these research findings"
- "Produce a marketing package for this product launch"
- "Develop a presentation with supporting documentation"

**Required Inputs:**
- Initial design instructions (optional)
- Source material to summarize (optional)
- Media URLs for processing (when applicable)
- Writing context and preferences (optional)

**Expected Outputs:**
- Final polished written content
- Supporting visual assets
- Processed media components
- Documentation of creative decisions

**Example Invocation:**
"Create an executive summary package for our quarterly results, including an infographic design, video highlights from the earnings call, and a polished written summary."

## Workflow Description

1. **Canvas Design Stage**
   - Role: Creates original visual designs based on design philosophy
   - Input: Optional user instructions for design direction
   - Output: Visual philosophy manifesto and rendered artwork
   - Hand-off: Design documentation and assets to Summarizer

2. **Summarizer Stage**
   - Role: Condenses source material while preserving key claims
   - Input: Design philosophy and optional source material
   - Output: Focused summary of key points
   - Hand-off: Summary content to Video Transcript Downloader

3. **Video Transcript Downloader Stage**
   - Role: Processes video content into structured transcripts
   - Input: Media URLs and processing parameters
   - Output: Clean transcripts and optional media files
   - Hand-off: Processed content to Writing stage

4. **Writing Stage**
   - Role: Produces polished written content in user's voice
   - Input: Summarized content and processed transcripts
   - Output: Final written deliverables
   - Hand-off: Completed package back to Canvas Design for visual integration

**Workflow Continuity:**
Each stage's output naturally feeds the next stage's requirements:
- Visual designs provide context for summarization
- Summaries focus video processing on key content
- Transcripts provide raw material for polished writing
- Final text informs visual design refinements

## Output Format

**Hand-off Structure:**
```json
{
  "design_assets": {
    "philosophy": "file",
    "visuals": "file"
  },
  "content_summary": "string",
  "media_components": {
    "transcript": "string",
    "video": "file",
    "audio": "file"
  },
  "final_content": "string",
  "continuity": {
    "session_id": "string",
    "timestamp": "datetime"
  }
}
```

**Continuity Fields:**
- `session_id`: Links all components of a production run
- `timestamp`: Tracks workflow progression timing

## Examples and Best Practices

**Example Scenario:**
1. User requests an infographic about climate research findings
2. Canvas Design creates visual framework
3. Summarizer condenses research papers
4. Writing stage produces narrative text
5. Final package combines visuals and text

**Best Practices:**
- Provide clear initial design direction for best results
- Use summarization to focus video processing on key segments
- Maintain consistent terminology across all stages
- Review final package for visual-text alignment
- Preserve workflow outputs for future iterations

**Version Control:**
- Each workflow run generates complete version package
- Previous versions remain accessible for comparison
```
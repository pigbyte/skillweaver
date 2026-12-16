```yaml
---
name: Creative Content Production Suite
description: |
  A coordinated workflow for producing high-quality creative content including visual designs,
  written materials, blog articles, and video transcripts. Preserves artistic integrity while
  maintaining consistent voice across media formats.
version: 1.0.0
author: Enterprise Workflow Architecture Team
---

## Service Overview

This integrated content production service combines visual design, writing refinement,
thought leadership blogging, and media transcription capabilities into a coherent creative
workflow. Designed for marketing teams, content creators, and creative professionals who
need to produce polished multimedia materials while maintaining brand consistency.

Key business value:
- Maintains artistic and editorial standards across multiple content formats
- Preserves creator voice and style throughout transformation processes
- Streamlines multimedia content production with automated hand-offs
- Ensures copyright compliance in visual design elements

## Usage

**Trigger Phrases:**
- "Create a visual design package for our new blog series"
- "Produce a complete content package including artwork and transcriptions"
- "Design visuals and write accompanying materials for our campaign"
- "Generate blog content with supporting artwork and reference transcripts"

**Required Inputs:**
- Initial design philosophy guidelines (optional)
- Writing style preferences (optional)
- Blog topic and research materials
- Source video URLs for transcription

**Expected Outputs:**
- Cohesive visual design package (.png/.pdf + philosophy document)
- Refined written content matching user's voice
- Complete blog article with personal perspective
- Clean video transcripts with optional media files

**Example Invocation:**
"Create a complete content package for our AI ethics series: design matching visuals,
write a 1200-word blog post with my usual direct style, and include transcripts from
these three reference videos."

## Workflow Description

1. **Visual Design Creation (canvas-design)**
   - Input: Optional user instructions for design philosophy
   - Output: Visual philosophy manifesto (.md) and artwork files (.png/.pdf)
   - Hand-off: Design philosophy document and visual assets to writing refinement
   - Rationale: Establishes visual foundation for coordinated content package

2. **Writing Refinement (Writing)**
   - Input: Design philosophy from previous stage, optional style configuration
   - Output: Polished written content in user's authentic voice
   - Hand-off: Refined text to blog composition with consistent stylistic elements
   - Rationale: Ensures writing complements visual design while maintaining voice

3. **Blog Composition (blog-writer)**
   - Input: Design assets, refined writing, topic specification
   - Output: Complete blog article with personal perspective
   - Hand-off: Finished article to media transcription with reference links
   - Rationale: Produces final draft incorporating all creative elements

4. **Media Transcription (video-transcript-downloader)**
   - Input: Reference video URLs related to content topic
   - Output: Clean transcripts and optional media files
   - Hand-off: Transcripts to visual design for future content cycles
   - Rationale: Provides research materials for subsequent creative iterations

## Output Format

The service produces a structured content package with the following components:

```json
{
  "visual_design": {
    "philosophy": "design_philosophy.md",
    "assets": ["visual_art.png", "visual_art.pdf"]
  },
  "written_content": {
    "refined_text": "writing_output.txt",
    "blog_post": "blog_post.md"
  },
  "reference_materials": {
    "transcripts": ["transcript1.txt", "transcript2.txt"],
    "media_files": ["video1.mp4", "audio1.m4a"]
  },
  "continuity": {
    "session_id": "UUID",
    "last_updated": "ISO8601"
  }
}
```

## Examples and Best Practices

**Typical Use Case:**
A marketing team produces a quarterly thought leadership series. The service:
1. Creates distinctive visual branding for the series
2. Refines draft content to match company voice
3. Develops complete blog articles
4. Provides transcripts of reference interviews

**Best Practices:**
- Begin with clear design philosophy guidelines for consistent visuals
- Maintain writing style configuration files across sessions
- Group related video references for comprehensive transcripts
- Use the full workflow for major content initiatives rather than individual components

**Output Continuity:**
The service maintains consistency through:
- Design philosophy documents that inform future visual updates
- Writing style observations that improve voice matching
- Archived transcripts that serve as research for future content
```
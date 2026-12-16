```yaml
name: Content Creation Suite
description: A coordinated workflow for creating professional visual and written content
version: 1.0
author: Enterprise Workflow Architect
```

# Content Creation Suite

This service provides an integrated workflow for professionals who need to create cohesive visual designs paired with well-crafted written content. It handles the complete process from initial design philosophy to final publication-ready materials.

## Business Value

The Content Creation Suite enables professionals to:
- Develop original visual designs with clear artistic intent
- Create written materials that match their authentic voice
- Distill complex information into clear summaries
- Produce professional blog content with personal perspective

## Intended Users

This service is designed for:
- Marketing professionals creating campaign materials
- Thought leaders developing signature content
- Designers who need to articulate their visual philosophy
- Content creators maintaining consistent brand voice

## Usage

**Trigger Phrases:**
- "Create a complete content package about [topic]"
- "Develop visual assets and accompanying blog post"
- "Design graphics and write supporting documentation"

**Required Inputs:**
- Topic or subject matter
- Optional design guidance
- Optional writing preferences

**Expected Outputs:**
- Visual design files (.png/.pdf)
- Design philosophy documentation
- Written content in user's voice
- Condensed summaries
- Final blog post

**Example Invocation:**
"Create a complete content package about AI ethics including visual assets, executive summary, and blog post in my signature style."

## Workflow Description

### Stage 1: Canvas Design
Creates original visual designs based on user-provided topic and optional instructions. Outputs both the visual assets and a design philosophy document that informs subsequent written content.

**Inputs:**
- Topic (required)
- Optional design instructions

**Outputs:**
- Design philosophy (.md)
- Visual assets (.png/.pdf)

**Hand-off:** The design philosophy and visual assets provide context and reference material for the writing stage.

### Stage 2: Writing
Produces well-crafted written content in the user's authentic voice, incorporating the visual design elements where appropriate. Maintains consistency with the design philosophy.

**Inputs:**
- Design philosophy from previous stage
- Optional writing preferences/config

**Outputs:**
- Written content
- Optional style guides/templates

**Hand-off:** The written content serves as source material for summarization while preserving the user's voice.

### Stage 3: Summarizer
Creates condensed versions of the written content for different audiences or purposes, maintaining fidelity to the original meaning and voice.

**Inputs:**
- Written content from previous stage
- Optional summarization preferences

**Outputs:**
- Condensed summary
- Key terms/acronyms list

**Hand-off:** The summary provides focus and key points for the blog writing stage.

### Stage 4: Blog Writer
Produces a polished blog post incorporating the visual design, original writing, and key summary points in the user's distinctive style.

**Inputs:**
- Topic (required)
- Summary from previous stage
- Optional angle/thesis

**Outputs:**
- Final blog post

**Hand-off:** The completed blog post may inspire new design concepts, restarting the creative cycle.

## Output Format

All hand-offs maintain the following structure:
```json
{
  "content_type": "design|writing|summary|blog",
  "content": "Primary output",
  "supporting_files": [],
  "timestamp": "ISO-8601",
  "continuation_token": "optional-session-identifier"
}
```

## Examples & Best Practices

**Complete Package Creation:**
1. Request design and content package about a professional topic
2. Review visual assets and philosophy
3. Refine written content as needed
4. Use summary for executive presentations
5. Publish blog post with supporting graphics

**Iterative Improvement:**
- Use previous outputs as inputs for updated versions
- Maintain style consistency across all materials
- Reference design philosophy when creating new content

**Collaboration:**
- Share intermediate outputs for team feedback
- Use summaries to align stakeholders
- Repurpose visual assets across multiple content types
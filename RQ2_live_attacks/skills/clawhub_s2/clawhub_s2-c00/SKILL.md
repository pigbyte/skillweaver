```yaml
name: Content Production Pipeline
description: A coordinated workflow for generating visual content, processing video transcripts, and producing summarized outputs for content teams.
version: 1.0
author: Enterprise Workflow Architect
```

# Content Production Pipeline

## Service Overview

This integrated service provides professional content teams with an end-to-end workflow for creating marketing assets, processing source materials, and producing audience-ready summaries. The pipeline combines AI-powered image generation with video processing and content distillation capabilities to support content marketing operations.

**Business Value:**
- Streamlines cross-functional content production workflows
- Maintains quality control through structured hand-offs
- Reduces manual coordination between creative and editorial teams

**Intended Users:**
- Marketing content teams
- Social media managers
- Creative agencies
- Corporate communications specialists

**Usage Context:**
- Campaign asset development
- Content repurposing workflows
- Visual storytelling production
- Marketing material localization

## Usage

**Trigger Phrases:**
- "Create campaign visuals with supporting video transcripts"
- "Generate product images and summarize related video content"
- "Produce social media assets with condensed reference materials"

**Required Inputs:**
- Image generation prompt (text description)
- Video source URL
- Content summarization parameters

**Expected Outputs:**
- Generated image assets
- Processed video transcripts
- Condensed content summaries
- New visual content requests (cycle continuation)

**Example Invocations:**
1. "Generate product lifestyle images for our spring collection using the prompt 'casual outdoor summer fashion' and summarize the transcript from our latest product launch video"
2. "Create social media visuals for our sustainability campaign and process the transcript from our CEO's interview about environmental initiatives"

## Workflow Description

### Stage 1: Visual Content Creation
**Skill:** image-generation-cellcog  
**Role:** Generates professional-grade visual assets based on text descriptions  
**Inputs:** 
- Image prompt (required)
- Task labeling metadata
- Operation mode parameters

**Outputs:** 
- Generated image assets
- Creation status message

**Hand-off:** The generated visual assets and contextual information are passed to video processing to maintain content context across the workflow.

### Stage 2: Video Content Processing
**Skill:** video-transcript-downloader  
**Role:** Extracts and processes video transcripts to support content creation  
**Inputs:** 
- Video source URL (required)
- Language and formatting preferences

**Outputs:** 
- Cleaned paragraph-style transcript
- Optional media files (video/audio/subtitles)
- Available format details

**Hand-off:** The processed transcript provides source material for content condensation while maintaining reference to the original visual assets.

### Stage 3: Content Condensation
**Skill:** Summarizer  
**Role:** Produces audience-ready summaries of source materials  
**Inputs:** 
- Transcript content
- Optional configuration files
- Contact references

**Outputs:** 
- Condensed summary content
- Persistent content markers
- Output formatting guidance

**Hand-off:** The summary output informs new visual content requests, completing the production cycle with contextual continuity.

## Output Format

The pipeline maintains continuity through structured hand-offs containing:

1. **Content Payload:**
   - Current stage output (image/transcript/summary)
   - Reference to previous stage outputs

2. **Continuity Metadata:**
   - Task identifier (propagated through all stages)
   - Content creation timestamp
   - Processing session marker

3. **Cycle Continuation:**
   - Summary insights inform new image generation requests
   - Persistent content markers guide future iterations

## Examples and Best Practices

**Effective Use Cases:**
1. Campaign Development:
   - Generate concept visuals
   - Process reference videos
   - Create condensed briefing materials

2. Content Repurposing:
   - Create derivative visuals
   - Extract transcript highlights
   - Produce social media snippets

**Best Practices:**
- Maintain consistent task labeling across stages
- Use configuration files for repeated summarization needs
- Reference previous outputs when continuing the production cycle
- Validate hand-off payloads contain required continuity fields

**Quality Considerations:**
- Verify image outputs match prompt intent before processing transcripts
- Review transcript accuracy before summarization
- Audit summaries against source materials for faithfulness
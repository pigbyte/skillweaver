```yaml
---
name: Content Creation Workflow Suite
description: Integrated service for generating branded content packages including AI imagery, blog articles, and video transcripts
version: 1.0.0
author: Enterprise Workflow Architecture Team
---

# Content Creation Workflow Suite

## Service Overview

This coordinated workflow enables marketing teams and content creators to produce complete multimedia content packages through three integrated stages:

1. **Branded Visual Creation**: Generates on-brand images and graphics using professional AI models
2. **Thought Leadership Composition**: Crafts blog posts in a distinctive writer's voice with integrated research
3. **Reference Material Acquisition**: Captures video transcripts and assets for content development

**Business Value**:  
Streamlines cross-channel content production while maintaining brand consistency across visual and written elements. Reduces manual hand-offs between design, writing, and research teams.

**Intended Users**:  
- Marketing content teams  
- Brand managers  
- Social media strategists  
- Thought leadership writers  

**Usage Context**:  
Used when creating campaign assets, blog series with custom illustrations, or research-backed content packages requiring multiple media formats.

## Usage

**Trigger Phrases**:  
- "Create a complete content package about [topic] with custom images and reference materials"  
- "Generate branded blog post assets for our new campaign"  
- "Produce illustrated thought leadership content with supporting research transcripts"  

**Required Inputs**:  
- Content topic or campaign theme  
- Visual style references (for image generation)  
- Target content length and tone guidelines  
- Source video URLs (for reference materials)  

**Expected Outputs**:  
- Complete branded content package containing:  
  - Custom generated images  
  - Finished blog article  
  - Supporting video transcripts  

**Example Invocation**:  
"Create a 1200-word blog post about sustainable packaging trends with three custom infographics and transcripts from these three reference videos."

## Workflow Description

### Stage 1: Branded Visual Creation
**Role**: Generates campaign-aligned images using professional AI models  
**Inputs**:  
- Detailed image prompt describing brand requirements  
- Task identifier for workflow tracking  
- Visual style parameters  

**Outputs**:  
- Generated image files with metadata  
- Visual concept description for blog integration  

**Hand-off**:  
Visual assets and descriptions are passed to Stage 2 for article composition  

*Continuity Rationale*: The generated images establish visual themes that the blog writer will reference and explain in the accompanying article.

### Stage 2: Thought Leadership Composition
**Role**: Crafts branded articles in distinctive voice with integrated visuals  
**Inputs**:  
- Content topic and angle  
- Generated images from Stage 1  
- Optional research references  

**Outputs**:  
- Completed blog article with embedded visual references  
- Content outline for video research phase  

**Hand-off**:  
Finished article and research requirements passed to Stage 3  

*Continuity Rationale*: The article may reference specific videos or sources that need to be captured as supporting evidence.

### Stage 3: Reference Material Acquisition
**Role**: Captures video transcripts and assets for content verification  
**Inputs**:  
- Source video URLs  
- Language and formatting preferences  

**Outputs**:  
- Clean transcripts with optional timestamps  
- Retrieved video/audio assets  
- Format availability report  

**Hand-off**:  
Transcripts and media files returned to Stage 1 for potential visual adaptation  

*Continuity Rationale*: Transcript content may inspire additional visual concepts, creating a virtuous cycle of content development.

## Output Format

**Standard Hand-off Structure**:  
```json
{
  "workflow_id": "UUID",
  "current_stage": "completed_stage_name",
  "content_package": {
    "images": [{
      "description": "string",
      "style_reference": "string",
      "generated_files": ["url"]
    }],
    "article": {
      "title": "string",
      "body": "string",
      "integrated_visuals": ["image_reference_ids"]
    },
    "reference_materials": [{
      "source_url": "string",
      "transcript": "string",
      "available_formats": ["string"]
    }]
  },
  "next_action": "string"
}
```

**Continuity Fields**:  
- `workflow_id`: Maintains package cohesion across stages  
- `next_action`: Indicates recommended next step (new visuals, article edit, etc.)  

## Examples & Best Practices

**Effective Use Cases**:  
1. Campaign launch packages with coordinated visuals and messaging  
2. Research-backed whitepapers with data visualizations  
3. Serialized content with consistent branding across installments  

**Quality Assurance Tips**:  
- Provide detailed style guides in initial image prompts  
- Specify target reader personas for article composition  
- Verify video sources before transcript processing  

**Maintenance Guidance**:  
- Review generated image libraries quarterly for brand alignment  
- Update writer style references with new voice samples  
- Test video download capabilities against platform changes  
```
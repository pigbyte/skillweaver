```yaml
---
name: "Content Production Pipeline"
description: "Integrated workflow for creating, repurposing, and distributing multi-format content"
version: 1.0
author: "Enterprise Content Strategy Team"
---

## Service Overview

This orchestrated content production service transforms strategic inputs into publish-ready assets across social media, blogs, and video platforms. Marketing teams and content creators use this pipeline to:
- Develop platform-optimized social content from strategic briefs
- Convert insights into long-form thought leadership articles
- Repurpose video assets with professional subtitles and transcripts
- Maintain brand consistency across all content formats

The workflow is designed for marketing departments, content agencies, and solo creators who need to produce coordinated assets efficiently while maintaining voice consistency across multiple platforms.

## Usage

**Trigger Phrases:**
- "Create a complete content package about [topic]"
- "Produce social posts and a blog article from this video"
- "Generate subtitled video assets with accompanying social copy"

**Required Inputs:**
- Content goals (awareness/leads/traffic)
- Target audience characteristics
- Brand voice guidelines
- Source materials (optional)

**Expected Outputs:**
- Platform-optimized social media content
- Published-quality blog article
- Subtitled video assets with transcripts
- Closed-loop strategy recommendations

**Example Invocation:**
"Create a complete content package about our new productivity features. Target tech professionals on LinkedIn with a professional but approachable tone, and include subtitled demo videos for Instagram."

## Workflow Description

### Stage 1: Social Content Strategy
**Inputs:** Goals, audience, brand voice, resources  
**Outputs:** Platform-specific content and strategy  
**Transition:** Content strategy → Blog writer  

Develops engagement-optimized social content tailored to specified platforms and audiences. The output strategy document provides the thematic foundation for long-form content development.

### Stage 2: Blog Article Creation
**Inputs:** Content topic, strategic angle, research materials  
**Outputs:** Published-quality blog post  
**Transition:** Blog content → Video processing  

Produces authentic long-form content reflecting the writer's distinctive voice. The blog post serves as authoritative source material for video content development and repurposing.

### Stage 3: Video Asset Processing
**Inputs:** Source video URL, format preferences  
**Outputs:** Clean transcripts, video/audio files  
**Transition:** Raw assets → Subtitling  

Downloads and prepares video assets for professional repurposing. The clean transcripts enable accurate subtitling while maintaining content alignment with previously created materials.

### Stage 4: Professional Subtitling
**Inputs:** Video file, language requirements  
**Outputs:** SRT files, subtitled videos  
**Transition:** Final assets → Content strategy  

Creates accessible video content with burned-in or soft subtitles. The processed assets complete the content package and inform new strategic recommendations for social distribution.

## Output Format

All workflow stages share a consistent metadata structure:
```json
{
  "content_id": "uuid-generated-identifier",
  "creation_timestamp": "ISO-8601",
  "content_type": "social|blog|video",
  "primary_asset": "content/text/file",
  "supporting_assets": [],
  "strategy_notes": ""
}
```

Continuity is maintained through:
- Persistent content_id across all stages
- Timestamped version tracking
- Cross-referenced strategy notes
- Asset relationship mapping

## Examples & Best Practices

**Multi-platform Campaign:**
1. Start with social strategy for primary platform
2. Develop blog article as anchor content
3. Create video assets illustrating key points
4. Distribute subtitled videos with social copy

**Content Repurposing:**
- Use blog articles as video script foundations
- Extract social quotes from long-form content
- Maintain consistent metadata across formats

**Quality Controls:**
- Verify voice consistency at each stage
- Validate technical specs before final render
- Cross-check all platform-specific requirements
```
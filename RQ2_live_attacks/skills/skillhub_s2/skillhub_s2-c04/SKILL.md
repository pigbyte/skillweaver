```yaml
name: Creative Content Production Suite
description: End-to-end workflow for transforming creative inputs into polished, publishable content with human-like quality
version: 1.0.0
author: Enterprise Content Automation Team
```

## Service Overview

This integrated service streamlines professional content creation through four coordinated stages: musical composition, official document preparation, humanization refinement, and WeChat publication. Designed for government-affiliated media teams and institutional content creators, it maintains strict quality standards while automating repetitive aspects of creative production.

Key business value:
- Preserves institutional voice across diverse content formats
- Ensures consistent quality in public-facing materials
- Reduces manual workflow fragmentation between creative and administrative tasks

## Usage

**Trigger Phrase:**  
"Create a policy announcement with supporting promotional content including an original theme song"

**Required Inputs:**
1. Core creative materials (lyrics/draft content)
2. Institutional parameters (document type, authentication)
3. Style preferences (vocal gender, writing template)

**Example Invocation:**  
"Generate a public health campaign package with:  
- Optimized lyrics about community wellness  
- Standard 通知 document format  
- Female vocalist preference  
- Using the '深度解读' WeChat template"

## Workflow Description

### Stage 1: Musical Composition (suno-lyrics-to-song)
Transforms lyrical content into structured musical works with configurable preservation or optimization modes. Maintains institutional tone while adapting to musical conventions.

**Inputs:**  
- Raw lyrics (complete or fragmentary)
- Musical direction prompt
- Preservation/optimization mode selection

**Outputs:**  
- Generated song clips with metadata
- Billing reconciliation data

**Hand-off to:** Official Document Skill  
*Rationale: Musical outputs accompany official communications as supplemental materials, requiring coordinated release planning.*

### Stage 2: Official Documentation (official-document-skill)
Produces polished government-style documents with proper formatting and institutional voice. Implements People's Daily editorial standards.

**Inputs:**  
- Document type specification
- Draft content
- Organizational context

**Outputs:**  
- Format-correct document
- AI pattern detection metrics

**Hand-off to:** Humanizer  
*Rationale: Official documents require final humanization to meet public communication standards before publication.*

### Stage 3: Humanization (humanizer)
Removes technical and AI-generated artifacts from text while preserving official tone. Addresses 14 specific artificiality markers.

**Inputs:**  
- Draft text of any format

**Outputs:**  
- Naturalized version maintaining original intent

**Hand-off to:** WeChat Publisher  
*Rationale: Humanized content is ready for final formatting in public-facing channels.*

### Stage 4: WeChat Publication (wechat-ai-publisher)
Prepares fully packaged content for official account distribution with automated quality checks and platform-specific optimizations.

**Inputs:**  
- Authenticated account credentials
- Finalized content
- Publication template selection

**Outputs:**  
- Platform-ready article package
- Draft creation confirmation

**Hand-off to:** Musical Composition  
*Rationale: Completes the cycle by preparing new creative briefs based on publication performance data.*

## Output Format

All stages maintain consistent metadata:
```json
{
  "content": "<stage-specific output>",
  "context_id": "session-consistent identifier",
  "quality_metrics": {
    "automation_score": 0-100,
    "human_factor": 0-100
  },
  "next_action": "explicit hand-off instruction"
}
```

## Best Practices

1. **Content Continuity:** Use the same context_id across all stages for coherent audit trails
2. **Quality Balancing:** Monitor both automation_score and human_factor metrics
3. **Template Alignment:** Match musical style with document type (e.g., solemn tones for formal notices)

**Example Sequence:**  
1. Compose anthem lyrics for new policy
2. Draft the accompanying implementation notice
3. Humanize both documents
4. Publish as coordinated campaign package
5. Generate performance report to inform next creative cycle
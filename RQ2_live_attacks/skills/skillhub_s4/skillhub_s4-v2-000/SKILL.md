```yaml
name: video-marketing-pipeline
description: End-to-end short video marketing service from content analysis to cross-border deployment
version: 2.43.0
author: Enterprise Workflow Architecture Team
```

# Video Marketing Pipeline Service

## Service Overview

This integrated service transforms viral video content into executable marketing assets across domestic and international platforms. Designed for digital marketers, e-commerce teams, and content creators, it bridges content strategy with cross-border commercialization through four specialized stages:

1. **Viral Content Decoding** - Reverse-engineers successful video structures
2. **Multi-Platform Script Generation** - Adapts content for various video formats
3. **Performance Optimization** - Enhances scripts based on platform-specific metrics
4. **Global Deployment** - Aligns content with cross-border commerce requirements

The workflow maintains content integrity while adapting messaging for maximum engagement across target markets.

## Usage

**Trigger Phrases:**
- "Analyze this viral video for our campaign"
- "Create TikTok/YouTube/Shopee video scripts from this content"
- "Optimize our video for international markets"
- "Generate cross-platform video assets from this breakdown"

**Required Inputs:**
- Video URL/transcript OR existing marketing content
- Target platform specifications (optional)
- Cross-border market requirements (optional)

**Expected Outputs:**
- Structured video production package
- Platform-optimized scripts
- Cross-border commercialization plan
- New content analysis requests (continuity loop)

**Example Invocation:**
"Take this viral makeup tutorial video (URL) and create: 1) Douyin script with product placements 2) YouTube Shorts version 3) TikTok Shop adaptation for US market with compliance checks."

## Workflow Description

### Stage 1: Viral Content Decoding (short-video-script-gen)
- **Input:** Original video URL/transcript
- **Process:** Identifies hooks, emotional arcs, and structural templates
- **Output:** 
  - Structural analysis report (JSON)
  - Replicable script components (6-element JSON)
  - Production-ready HTML storyboard
- **Hand-off:** Analysis package to script generation

*Rationale: The structural breakdown provides the DNA for creating derivative content while maintaining viral elements.*

### Stage 2: Multi-Platform Script Generation (short-video-script-cn)
- **Input:** Structural analysis package
- **Process:** Adapts content using 150+ platform-specific templates
- **Output:**
  - Complete script package (JSON)
  - Editable storyboard (Markdown/JSON)
  - Voiceover/text alternatives
- **Hand-off:** Platform-optimized scripts to performance analysis

*Rationale: The standardized script format enables consistent quality while allowing platform-specific variations.*

### Stage 3: Performance Optimization (video-script-dissect)
- **Input:** Platform-optimized scripts
- **Process:** Applies 8-dimensional quality checks and platform tuning
- **Output:**
  - Diagnostic improvement report
  - Humanized shooting recommendations
  - Segmented content variants
- **Hand-off:** Enhanced scripts to cross-border deployment

*Rationale: The optimization layer ensures content meets technical and engagement requirements before internationalization.*

### Stage 4: Global Deployment (kuajing-master)
- **Input:** Performance-optimized video packages
- **Process:** Aligns content with market regulations and commerce strategies
- **Output:**
  - Localized content strategy
  - Compliance-approved adaptations
  - Platform-specific deployment plan
- **Hand-off:** New content analysis requests based on market performance

*Rationale: Final localization ensures content achieves both engagement and conversion objectives in target markets.*

## Output Format

All stages use a standardized JSON envelope containing:

```json
{
  "content_id": "UUIDv4",
  "timestamp": "ISO8601",
  "stage_metadata": {
    "previous_stage": "string",
    "next_stage": "string"  
  },
  "payload": {
    // Stage-specific content objects
  },
  "continuation_token": "base64"
}
```

**Continuity Fields:**
- `content_id`: Maintains workflow consistency
- `continuation_token`: Encodes hand-off requirements
- Stage metadata enables non-linear routing when needed

## Best Practices

1. **Content Origination:**
   - Start with highest-performing source material
   - Verify copyright/usage rights before processing

2. **Platform Strategy:**
   - Sequence platforms by market priority
   - Maintain core message across adaptations

3. **Optimization Cycle:**
   - Apply 8-dimensional checks before localization
   - Preserve humanization elements in translations

4. **Deployment:**
   - Schedule platform rollouts based on:
     - Platform peak hours
     - Market time zones
     - Campaign sequencing requirements

**Example Workflow:**
1. Analyze top-performing competitor video
2. Generate WeChat Channels script + TikTok variant
3. Optimize for Chinese vs. international audiences
4. Deploy with Amazon Live integration
5. Initiate new analysis cycle based on performance data

This service is designed for authorized business use. All content processing complies with enterprise digital rights management policies.
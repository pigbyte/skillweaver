```yaml
name: "Cross-Platform Video Script Factory"
description: "End-to-end service for analyzing viral videos and generating production-ready scripts across platforms"
version: "2.4.0"
author: "Digital Content Automation Team"
```

# Cross-Platform Video Script Factory

## Service Overview

This integrated workflow enables content teams to systematically:
1. Deconstruct successful videos across Douyin, Xiaohongshu, and international platforms
2. Generate production-ready scripts with all required components (titles, shot lists, voiceovers)
3. Optimize existing content through diagnostic analysis
4. Adapt scripts for cross-border e-commerce integration

**Intended Users:**
- Social media content teams
- E-commerce live stream operators
- Digital marketing agencies
- Independent content creators

**Usage Context:**
- Pre-production script development
- Competitive content analysis
- Performance optimization cycles
- Cross-platform content adaptation

## Usage

**Trigger Phrases:**
- "Analyze this viral video and make a similar script"
- "Convert my product demo into short video formats"
- "Diagnose why my videos aren't performing"
- "Generate TikTok scripts from our webinar recording"

**Required Inputs:**
- Video URL/transcript OR existing script content
- Target platform specifications (optional)
- Task type selection (analysis/recreation/optimization)

**Expected Outputs:**
- Structured HTML shooting card
- Multi-platform adapted scripts
- Diagnostic optimization reports
- E-commerce integration recommendations

**Example Invocation:**
"Take this Xiaohongshu makeup tutorial video (URL), analyze its structure, and create three adapted versions for TikTok Shop - include product placement hooks and cross-border compliance checks."

## Workflow Description

### Stage 1: Viral Video Deconstruction
- **Input:** Video URL/transcript + target platform
- **Process:** Identifies hook structures, emotional arcs, and platform-specific patterns using 12 verified templates
- **Output:** Structured analysis report with replicable components
- **Hand-off:** Analysis data to script generation engine

*Rationale:* The structural analysis provides the foundational patterns that inform script recreation while maintaining platform-specific effectiveness.

### Stage 2: Multi-Platform Script Generation
- **Input:** Analysis report + optional voice/audio inputs
- **Process:** Generates complete production package (title matrix, shot list, voiceover) adapted for specified platforms
- **Output:** Ready-to-shoot script package in JSON/HTML formats
- **Hand-off:** Production package to optimization engine

*Rationale:* The standardized output structure enables consistent quality evaluation and platform-specific adjustments.

### Stage 3: Performance Optimization
- **Input:** Script package + performance goals
- **Process:** Provides 8-dimensional diagnostics (copy, pacing, hooks etc.) with platform-specific improvement suggestions
- **Output:** Optimization report with executable recommendations
- **Hand-off:** Optimized content to cross-border adaptation

*Rationale:* The diagnostic layer ensures content meets platform algorithms' requirements before final deployment.

### Stage 4: Cross-Border Adaptation
- **Input:** Optimized script + target market parameters
- **Process:** Adds localization elements, compliance checks, and platform-specific adjustments
- **Output:** Market-ready script package with implementation guide
- **Hand-off:** Final package back to Stage 1 for iteration

*Rationale:* Closes the loop by feeding market performance data back into the content improvement cycle.

## Output Format

All stages use a standardized JSON structure:
```json
{
  "content_id": "UUIDv4",
  "platform_target": ["douyin","tiktok"],
  "structural_components": {
    "hooks": [],
    "emotional_arc": {}
  },
  "production_assets": {
    "titles": [],
    "shot_list": [],
    "voiceover": ""
  },
  "optimization_markers": {
    "platform_specific": {},
    "compliance_checks": []
  },
  "continuity": {
    "generation_timestamp": "ISO8601",
    "workflow_version": "2.4.0"
  }
}
```

## Examples & Best Practices

**Effective Use Cases:**
1. Competitive Benchmarking:
   - Input 3 competitor videos
   - Output standardized comparison matrix
   - Generate differentiated scripts

2. Content Repurposing:
   - Input long-form webinar
   - Receive segmented short clips
   - Get platform-optimized versions

3. Performance Recovery:
   - Input underperforming video
   - Receive diagnostic report
   - Get remake recommendations

**Pro Tips:**
- Always specify target platforms early
- Use the HTML shooting card for team alignment
- Schedule optimization checks quarterly
- Maintain a library of successful structures

**Integration Guidance:**
- Connect to CMS via webhook endpoints
- Use content_id for version tracking
- Map optimization markers to analytics platforms
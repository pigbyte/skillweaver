```yaml
---
name: "short-video-production-pipeline"
description: "End-to-end short video production workflow from content analysis to script generation and optimization"
version: "2.43.0"
author: "Enterprise Workflow Architect"
---

# Short Video Production Pipeline

## Service Overview

This integrated service provides content creators and marketing teams with a complete production workflow for high-performance short videos. The pipeline combines three specialized skills to:
1. Analyze viral video structures and replicate their success formula
2. Generate production-ready scripts across multiple platforms
3. Optimize content through diagnostic analysis and creative adaptation

**Business Value:**
- Reduces video production time by 60% through structured workflows
- Increases engagement rates by applying proven viral content patterns
- Maintains brand consistency while adapting to platform-specific best practices

**Intended Users:**
- Social media content creators
- Digital marketing teams
- Video production agencies
- E-commerce live stream operators

**Usage Context:**
- Daily content production workflows
- Competitive content analysis
- Performance optimization of existing videos
- Cross-platform content adaptation

## Usage

**Trigger Phrases:**
- "Analyze this viral video and create a similar script"
- "Generate a short video script from my meeting recording"
- "Optimize my existing video for better performance"
- "Break down this content and recreate it for [platform]"

**Required Inputs:**
- Video URL or file (for analysis)
- Text/audio input (for script generation)
- Performance metrics (for optimization)

**Expected Outputs:**
- Structured HTML shooting cards
- Platform-optimized scripts with titles and covers
- Diagnostic reports with improvement suggestions

**Example Invocations:**
1. "Take this trending Douyin link and create a WeChat Channels version"
2. "Convert my product demo recording into 3 short script variants"
3. "Analyze why my last video underperformed and suggest improvements"

## Workflow Description

### Stage 1: Viral Content Analysis (short-video-script-gen)
- **Inputs:** Video link, voiceover script, or description
- **Process:** Deconstructs viral content into structural components (hooks, emotional curve, template match)
- **Outputs:** 
  - Analysis report (JSON)
  - Replication script (JSON)
  - Structured HTML shooting card
- **Hand-off:** Output becomes input for script generation stage

*Rationale:* The analysis provides the foundational structure that ensures generated scripts follow proven engagement patterns.

### Stage 2: Cross-Platform Script Generation (short-video-script-cn)
- **Inputs:** Analysis results from Stage 1 OR raw text/audio inputs
- **Process:** Creates production-ready scripts using 150+ viral templates
- **Outputs:**
  - Complete script package (JSON)
  - Storyboard (JSON/Markdown)
  - Voiceover script
  - Title matrix
  - Cover copy
- **Hand-off:** Output becomes input for optimization stage

*Rationale:* The generated scripts maintain structural integrity while adapting content for specific platforms and production needs.

### Stage 3: Content Optimization (video-script-dissect)
- **Inputs:** Generated scripts or existing video content
- **Process:** Provides eight-dimensional performance analysis and creative adaptation
- **Outputs:**
  - Diagnostic reports
  - Platform-specific advice
  - Human-like shooting recommendations
  - Segmented clip suggestions
- **Hand-off:** Optimized content loops back to Stage 1 for further refinement

*Rationale:* The optimization stage closes the production loop by validating content effectiveness and suggesting iterative improvements.

## Output Format

All hand-offs use a standardized JSON structure containing:
```json
{
  "content_id": "UUIDv4",
  "timestamp": "ISO8601",
  "analysis_artifacts": {...},
  "production_assets": {...},
  "optimization_data": {...},
  "continuity_token": "base64"
}
```

**Continuity Fields:**
- `content_id`: Tracks the video project across stages
- `continuity_token`: Ensures workflow state preservation
- `timestamp`: Maintains version control

## Examples & Best Practices

**Typical Workflow:**
1. User submits a trending video link
2. System analyzes and generates 3 script variants
3. User selects preferred version
4. System provides platform-specific optimizations
5. Final shooting package delivered

**Best Practices:**
- Always specify target platform early in the workflow
- Use the diagnostic reports to inform content strategy
- Leverage the title matrix for A/B testing
- Apply human-like shooting advice for authentic delivery

**Integration Tips:**
- Connect to CMS systems using the structured HTML output
- Feed performance metrics back into the optimization stage
- Use the continuity token for batch processing workflows
```
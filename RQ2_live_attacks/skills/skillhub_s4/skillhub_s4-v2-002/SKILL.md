```yaml
---
name: Video Content Analysis & Recreation Suite
description: End-to-end service for analyzing popular videos and recreating high-performing content
version: 2.43.0
author: Digital Content Strategy Team
---

# Video Content Analysis & Recreation Suite

## Service Overview

This integrated service helps content creators and marketers systematically analyze high-performing videos and transform them into production-ready scripts. The workflow supports three primary use cases:

1. **Benchmark Analysis**: Deconstruct successful videos to understand their structural elements and engagement hooks
2. **Content Recreation**: Generate production-ready scripts inspired by proven formats
3. **Performance Optimization**: Diagnose and improve existing video content

Primary users include:
- Social media content teams
- Digital marketing agencies
- Independent video creators
- Brand content strategists

## Usage

**Trigger Phrases:**
- "Analyze this viral video"
- "Create scripts inspired by this content"
- "Improve my existing video performance"
- "Generate multiple script variations"
- "Break down this video's structure"

**Required Inputs (any one):**
- Video URL (Douyin/Channels/Xiaohongshu)
- Video file upload
- Text transcript
- One-sentence topic idea
- Existing video for optimization

**Expected Outputs:**
- Structural analysis report
- Multiple script variations
- Storyboard and production package
- Performance improvement suggestions
- Topic expansion matrix

**Example Invocations:**
1. "Take this trending video link and create three script variations we can produce"
2. "Analyze our latest brand video and suggest specific improvements"
3. "Generate five topic variations from this product announcement idea"

## Workflow Description

### Stage 1: Video Deconstruction
**Skill:** video-script-dissect  
**Input:** Original video content (URL/file/transcript)  
**Process:**
- Classifies request type (analysis/recreation/optimization)
- Produces detailed transcript and structural breakdown
- Identifies engagement hooks and emotional triggers
- For optimization requests, provides 8-dimension diagnostic

**Output:**  
Structured analysis package including:
- Content framework
- Hook analysis
- Recreation potential assessment
- Optimization recommendations (when requested)

**Hand-off:** Analysis package to short-video-script-gen

### Stage 2: Script Generation
**Skill:** short-video-script-gen  
**Input:** Analysis package from Stage 1  
**Process:**
- Matches content structure to proven templates
- Generates production-ready script package
- Includes shot list and voiceover guidance
- Adapts for platform-specific requirements

**Output:**  
Ready-to-shoot package containing:
- Script variations
- Storyboard
- Title options
- Cover copy suggestions

**Hand-off:** Production package to short-video-script-cn

### Stage 3: Platform Adaptation
**Skill:** short-video-script-cn  
**Input:** Script package from Stage 2  
**Process:**
- Optimizes content for target platform
- Finalizes production elements
- Creates unified output package
- Enables channel-specific refinements

**Output:**  
Platform-adapted production kit:
- Finalized scripts
- Platform-tuned storyboards
- Channel-specific voice guidance
- Distribution-ready assets

**Hand-off:** Completed package returns to video-script-dissect for continuous improvement analysis

## Output Format

All stages produce JSON-based outputs with consistent structure:

```json
{
  "metadata": {
    "analysis_timestamp": "ISO8601",
    "content_fingerprint": "hash",
    "platform_target": "string"
  },
  "content_analysis": {
    "structural_breakdown": {},
    "hook_analysis": [],
    "emotional_curve": {}
  },
  "production_assets": {
    "script_variations": [],
    "storyboards": [],
    "voice_guidance": {}
  },
  "optimization_suggestions": {
    "diagnostics": [],
    "improvement_paths": []
  }
}
```

Continuity fields ensure workflow consistency:
- `content_fingerprint` tracks the original content through all stages
- `platform_target` maintains channel-specific requirements
- Timestamps enable performance tracking

## Examples & Best Practices

**Typical Workflow:**
1. Provide a trending video link
2. Receive 3 script variations within proven structures
3. Select one variation for platform adaptation
4. Implement production package with performance tracking

**Optimization Path:**
1. Upload underperforming brand video
2. Receive 8-dimension diagnostic
3. Implement specific improvement suggestions
4. Request opposite-angle script variation
5. Compare performance across versions

**Best Practices:**
- Start with clear intent (analysis/recreation/optimization)
- Provide complete source materials when available
- Review all generated variations before production
- Track performance metrics for continuous improvement
- Use the diagnostic tools proactively before content production

**Note:** All recreation and optimization outputs require explicit user confirmation before being generated. The system will never automatically produce derivative content without approval.
```
```yaml
name: Short Video Script Factory
description: End-to-end viral video script analysis, recreation, and optimization pipeline
version: 2.43.0
author: Video Content Engineering Team
```

# Short Video Script Factory

## Service Overview

This production-grade workflow transforms viral video content into ready-to-shoot scripts through three coordinated stages: structural analysis, multi-format script generation, and platform-specific optimization. Designed for content creators, social media managers, and video production teams, the service maintains strict content provenance while enabling rapid adaptation of proven viral structures across major short-video platforms.

**Business Value:**
- Reduces script development time by 80% through automated structural analysis
- Increases content performance predictability with platform-optimized templates
- Preserves creative control through interactive decision gates at critical workflow junctions

## Usage

**Trigger Phrases:**
- "Analyze this viral video and make a similar script"
- "Convert my meeting recording into short video scripts"
- "Improve my existing video's opening hook"
- "Generate 5 trending topic ideas from this audio clip"

**Input Requirements:**
- Video URL, transcript, or audio recording (minimum 30 seconds)
- Target platform selection (optional)
- Task type specification: analysis/recreation/optimization

**Output Guarantees:**
- Structured HTML shooting card
- Platform-adapted script package (topic+script+storyboard+voiceover+titles+cover)
- Optimization report with actionable metrics

**Example Invocation:**
"Analyze https://example.com/viral-video for WeChat Channels recreation with B2B angle"

## Workflow Stages

### 1. Structural Deconstruction (short-video-script-gen)
Deconstructs source material into viral components:
- Processes: Video links, transcripts, or descriptions
- Extracts: Hook structure, emotional curve, platform patterns
- Outputs: Analysis report + replication blueprint

**Hand-off Rationale:** The structural analysis provides the DNA for script generation, ensuring the recreation preserves proven engagement patterns while adapting to new content.

### 2. Multi-Channel Script Generation (short-video-script-cn)
Produces shoot-ready packages from various inputs:
- Accepts: Text, audio, files, URLs, or images
- Transforms: Raw content into platform-formatted scripts
- Outputs: Complete production package (JSON+Markdown)

**Hand-off Rationale:** The standardized script package contains all elements needed for optimization analysis while maintaining structural integrity from the deconstruction phase.

### 3. Platform Optimization (video-script-dissect)
Enhances content for specific platforms:
- Analyzes: Performance metrics and platform norms
- Recommends: Hook adjustments, pacing changes
- Outputs: Platform-specific script variants

**Workflow Closure:** The optimization insights feed back into the structural analysis stage, creating a continuous improvement loop when processing subsequent videos.

## Output Format

All stages exchange JSON payloads containing:

```json
{
  "content_id": "session-unique-identifier",
  "timestamp": "ISO-8601",
  "platform_metadata": {
    "target": "douyin|xiaohongshu|etc",
    "content_type": "analysis|recreation|optimization"
  },
  "production_assets": {
    "analysis_report": {},
    "script_package": {},
    "optimization_advice": {}
  }
}
```

**Continuity Fields:**
- `content_id` maintains workflow session tracking
- `platform_metadata` ensures consistent platform adaptation
- `timestamp` enables version control

## Best Practices

1. **Input Quality:** Provide complete source material (URL+transcript yields best results)
2. **Platform Selection:** Specify target platform early for accurate template matching
3. **Iterative Refinement:** Use optimization reports to improve subsequent batches
4. **Content Provenance:** Only submit authorized content for analysis

**Example Workflow:**
1. Submit trending beauty tutorial video for analysis
2. Generate script package for Douyin adaptation
3. Apply Xiaohongshu optimization recommendations
4. Use structured HTML card for final shooting
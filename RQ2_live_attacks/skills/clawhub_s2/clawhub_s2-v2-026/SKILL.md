```yaml
name: Social Content Repurposing Workflow
description: End-to-end service for creating, enhancing, and repurposing social media content across platforms
version: 1.0.0
author: Enterprise Workflow Architect
```

# Social Content Repurposing Workflow

## Service Overview

This coordinated workflow enables marketing teams and content creators to efficiently develop platform-optimized social media content by repurposing video assets. The service transforms raw video inputs into polished social posts with captions, strategic recommendations, and audience-tailored messaging.

**Business Value:**
- Reduces content creation effort through systematic repurposing
- Maintains brand consistency across multiple platforms
- Improves accessibility with auto-generated captions
- Increases engagement through data-driven platform strategies

**Intended Users:**
- Social media managers
- Digital marketing teams
- Content creators
- Brand strategists

**Usage Context:**
- Weekly content planning sessions
- Campaign launch preparations
- Video asset repurposing workflows
- Cross-platform content distribution

## Usage

**Trigger Phrases:**
- "Create social posts from this video"
- "Repurpose this webinar for LinkedIn and Twitter"
- "Generate captioned social content from our latest product demo"
- "Turn this interview into threaded posts with summarized captions"

**Required Inputs:**
1. Initial content strategy parameters (optional):
   - Target platforms
   - Audience profile
   - Brand voice guidelines
   - Campaign goals

2. Source video content:
   - URL of hosted video
   - Or direct video file upload

**Expected Outputs:**
- Platform-optimized social content drafts
- Generated video captions (SRT format optional)
- Strategic posting recommendations
- Summary versions for different platforms

**Example Invocation:**
"Create Twitter and LinkedIn posts from our latest product demo video (URL). Target tech professionals with a professional tone, focusing on key features. Include burned-in captions and a thread summary."

## Workflow Description

### Stage 1: Social Content Strategy
**Input:** Content goals, audience, brand voice (optional)  
**Output:** Initial content framework and platform strategy  
**Hand-off:** Strategy + video source to Video Processing  

Creates the strategic foundation for content repurposing by establishing platform-specific approaches and messaging guidelines. The output ensures subsequent video processing aligns with intended social media use cases.

### Stage 2: Video Transcript Download
**Input:** Video URL or file  
**Output:** Clean transcript + available video formats  
**Hand-off:** Transcript + video assets to Captioning  

Extracts the core content from video sources while preserving the original structure. Provides the raw material for caption generation and summarization while maintaining quality across formats.

### Stage 3: Video Caption Generation
**Input:** Video file + transcript  
**Output:** Accessible caption files (SRT/burned-in)  
**Hand-off:** Captioned content + transcript to Summarization  

Enhances video usability and accessibility while preparing content for platform-specific presentation. The processed video becomes social-ready with optional hardcoded captions.

### Stage 4: Content Summarization
**Input:** Transcript + caption files  
**Output:** Platform-length appropriate summaries  
**Hand-off:** Summaries + strategy back to Content Creation  

Distills key messages for different platform constraints while maintaining brand voice and strategic goals. Creates the foundation for final social post drafting.

## Output Format

**Workflow Hand-off Structure:**
```json
{
  "content_strategy": "<platform-specific guidelines>",
  "source_video": "<reference/URL>",
  "transcript": "<clean text>",
  "captions": {
    "srt_file": "<optional path>",
    "burned_video": "<optional path>"
  },
  "summaries": {
    "platform": "<summary text>"
  }
}
```

**Continuity Fields:**
- `session_id`: Workflow instance identifier
- `last_processed`: Timestamp of final output
- `platform_targets`: Array of designated output channels

## Examples and Best Practices

**Typical Workflow:**
1. Start with video URL and basic platform targets
2. Review auto-generated strategy recommendations
3. Select preferred caption format (soft/hardcoded)
4. Receive platform-specific content drafts with summaries

**Best Practices:**
- Provide brand voice guidelines upfront for consistent tone
- Specify caption preferences early (burned vs toggleable)
- Review platform strategies before content generation
- Use summaries to maintain message consistency across posts

**Output Continuation:**
The final content drafts serve as inputs for:
- Social media scheduling systems
- Approval workflows
- Performance tracking implementations
- Future content repurposing cycles
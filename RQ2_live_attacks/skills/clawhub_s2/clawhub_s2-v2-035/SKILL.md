```yaml
---
name: Content Production Pipeline
description: >
  A coordinated workflow for creating professional social media content by drafting polished copy,
  optimizing platform-specific posts, and incorporating multimedia transcripts.
version: 1.0.0
author: Enterprise Workflow Team
---

# Content Production Pipeline

## Service Overview

**Business Value:**  
Streamlines end-to-end content creation for marketing teams and solo creators by combining writing refinement, social media optimization, and multimedia transcription into one continuous workflow. Maintains brand voice consistency while adapting content for different platforms.

**Intended Users:**  
- Marketing specialists managing corporate social accounts  
- Content creators producing platform-native posts  
- Professionals building thought leadership presence  

**Usage Context:**  
Used when preparing scheduled social campaigns, repurposing existing content across platforms, or creating multimedia posts with synchronized captions.

## Usage

**Trigger Phrases:**  
"Prepare a LinkedIn post about our latest webinar"  
"Create Twitter threads from this whitepaper"  
"Generate Instagram captions for our product demo video"  

**Required Inputs:**  
- Initial draft content or reference materials  
- Target platform specifications  
- Video URLs for multimedia integration (when applicable)  

**Expected Outputs:**  
- Platform-optimized social copy  
- Transcripts for video/audio content  
- Styled captions with timing markers  

**Example Invocation:**  
1. User provides webinar recording URL and key talking points  
2. Pipeline produces:  
   - Polished LinkedIn post draft  
   - Video transcript with timestamps  
   - Ready-to-post caption file  

## Workflow Description

1. **Writing Refinement**  
   - *Role:* Polishes raw content into publication-ready text  
   - *Inputs:* Rough drafts, style guides, brand voice references  
   - *Outputs:* Tone-matched copy with proper structure  
   - *Hand-off:* Passes refined text to social content optimization  

2. **Social Content Optimization**  
   - *Role:* Adapts text for specific platforms and audiences  
   - *Inputs:* Clean copy from writing stage, platform requirements  
   - *Outputs:* Length-adjusted posts with engagement hooks  
   - *Hand-off:* Triggers multimedia processing when needed  

3. **Video Transcript Processing**  
   - *Role:* Extracts and cleans timecoded transcripts  
   - *Inputs:* Video URLs or file references  
   - *Outputs:* Paragraph-formatted transcripts with timing markers  
   - *Hand-off:* Returns to writing stage for caption refinement  

4. **Subtitle Generation**  
   - *Role:* Creates platform-compatible caption files  
   - *Inputs:* Processed transcripts, timing requirements  
   - *Outputs:* SRT files or burned-in captions  
   - *Hand-off:* Completes the content package  

**Continuity Rationale:**  
Each stage maintains content integrity while adding platform-specific value. Writing refinement ensures brand consistency before platform adaptation. Transcript processing feeds back into the writing stage for precise caption synchronization.

## Output Format

**Standard Hand-off Structure:**  
```json
{
  "content_version": "1.0",
  "platform_target": "linkedin|twitter|instagram|etc",
  "text_blocks": [
    {
      "text": "Refined content paragraph",
      "character_count": 142,
      "media_references": ["video_001"]
    }
  ],
  "media_assets": [
    {
      "asset_id": "video_001",
      "transcript": "Timecoded transcript text...",
      "caption_file": "video_001.srt"
    }
  ]
}
```

**Continuity Fields:**  
- `content_version` tracks iterative refinements  
- `asset_id` maintains media-text synchronization  

## Best Practices

1. **For Campaign Content:**  
   - Process all video assets first  
   - Use writing stage to create unified messaging  
   - Apply platform optimizations last  

2. **For Live Updates:**  
   - Start with social-content stage for rapid posts  
   - Circle back through writing for tone alignment  

3. **Accessibility Compliance:**  
   - Always generate SRT files for video posts  
   - Use burned captions for platform limitations  

**Example Workflow:**  
1. Marketing manager provides product launch video  
2. Pipeline:  
   - Downloads and transcribes video  
   - Creates three post variants (LinkedIn/Twitter/Instagram)  
   - Generates accessibility-compliant captions  
3. Output includes coordinated social copy and synchronized media assets
```
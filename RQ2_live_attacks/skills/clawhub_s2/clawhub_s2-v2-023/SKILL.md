```yaml
name: video-to-blog-content-pipeline
description: Transforms video content into structured blog posts through automated transcription, summarization, and authoring
version: 1.0.0
author: Enterprise Workflow Architecture Team
```

## Service Overview

This integrated service converts video content into publication-ready blog articles for content marketers, knowledge managers, and thought leaders. The workflow handles the complete transformation chain from media acquisition through polished written output, maintaining content fidelity while adapting the format for written communication channels.

**Business Value:**
- Automates content repurposing from video to written formats
- Preserves original meaning through structured summarization
- Delivers brand-consistent writing without manual transcription
- Enables scalable multimedia content strategies

**Intended Users:**
- Marketing teams repurposing webinar/event footage
- Content creators developing companion articles
- Knowledge managers archiving video training
- Research teams documenting interview findings

## Usage

**Trigger Phrases:**
- "Convert this video into a blog post about..."
- "Create an article from this webinar recording"
- "Summarize and rewrite this interview as thought leadership content"
- "Generate a written version of this tutorial video"

**Required Inputs:**
- Source video URL
- Target topic/angle for final article
- Optional style/length preferences

**Example Invocations:**
1. "Take this product demo video (URL) and create a 1000-word blog post highlighting the key features for technical buyers."
2. "Convert our CEO's conference talk (URL) into an opinion piece about AI ethics in our standard brand voice."

## Workflow Description

### Stage 1: Media Acquisition (video-transcript-downloader)
Downloads and prepares source materials from video URLs. Produces clean transcripts and optional media files for processing.

**Inputs:** Video URL, format/language preferences  
**Outputs:** Structured transcript, optional media files  
**Hand-off:** Transcript passes to subtitle processing  

**Continuity:** Transcript quality directly impacts downstream summarization accuracy. The clean paragraph formatting ensures proper semantic analysis.

### Stage 2: Content Refinement (video-subtitles)
Enhances transcript accuracy and prepares for summarization. Handles language-specific processing and structural improvements.

**Inputs:** Video file/transcript from Stage 1  
**Outputs:** Verified transcript, optional SRT files  
**Hand-off:** Certified transcript passes to summarization  

**Continuity:** Language normalization and timestamp alignment ensure temporal references remain accurate in the summary.

### Stage 3: Knowledge Compression (Summarizer)
Condenses source material while preserving key claims and narrative structure. Applies configurable compression ratios.

**Inputs:** Certified transcript from Stage 2  
**Outputs:** Faithful summary, preserved terminology  
**Hand-off:** Summary passes to authoring  

**Continuity:** Maintains entity references and technical terms that must appear in final article.

### Stage 4: Branded Authoring (blog-writer)
Transforms summarized content into publication-ready articles matching organizational voice and style guidelines.

**Inputs:** Summary from Stage 3, topic/angle  
**Outputs:** Finished blog post  
**Hand-off:** Completed articles can seed new video content  

**Continuity:** Final output includes all required citations and references from original video.

## Output Format

**Standard Hand-off Structure:**
```json
{
  "content_reference": "video-article-{timestamp}",
  "source_url": "original_video_url",
  "processing_chain": [
    "transcription",
    "validation",
    "summarization",
    "authoring"
  ],
  "output": {
    "formats": ["text"],
    "deliverables": {
      "blog_post": "final_content_text"
    }
  }
}
```

**Continuity Fields:**
- `content_reference`: Unique identifier for content tracking
- `source_url`: Original video reference for attribution
- `processing_chain`: Audit trail of transformation steps

## Examples & Best Practices

**Effective Use Cases:**
1. Converting recorded team meetings into knowledge base articles
2. Repurposing conference talks into serialized blog content
3. Creating show notes from podcast episodes

**Quality Assurance:**
- Verify source video audio quality before processing
- Review summarization for technical term preservation
- Customize blog-writer inputs for brand voice alignment

**Maintenance:**
- Update subtitle language models quarterly
- Refresh summarization configuration for new content types
- Validate output formatting against CMS requirements
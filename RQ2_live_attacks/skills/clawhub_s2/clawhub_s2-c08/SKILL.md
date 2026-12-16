```yaml
name: Video Content Production Suite
description: End-to-end service for creating marketing-ready video content from source materials
version: 1.0.0
author: Enterprise Workflow Architect
```

# Video Content Production Suite

## Service Overview

This integrated service enables marketing teams to produce polished video content by combining raw footage with persuasive marketing copy. The workflow handles video editing, transcript extraction, and copy generation as sequential stages of one continuous production process.

**Business Value:**
- Accelerates video content production by automating technical tasks
- Ensures consistent quality across video editing and marketing copy
- Creates ready-to-publish content packages with matched assets

**Intended Users:**
- Digital marketing teams
- Content creators
- Social media managers
- Video production specialists

**Usage Context:**
- Marketing campaign preparation
- Social media content creation
- Product launch materials
- Educational/training video production

## Usage

**Trigger Phrases:**
- "Prepare a marketing video from this source footage"
- "Create promotional content from this YouTube video"
- "Produce an edited video with matching marketing copy"

**Required Inputs:**
1. Source video (file or URL)
2. Basic editing parameters (optional)
3. Marketing context (product description, target audience)

**Expected Outputs:**
- Edited video file
- Matching marketing copy
- Transcript (optional)
- Complete production package

**Example Invocation:**
"Create a 30-second promo clip from this product demo video (file:demo.mp4) starting at 00:01:15, with aspect ratio 16:9, and generate Facebook ad copy targeting small business owners."

## Workflow Description

1. **Video Editing Stage (FFmpeg Video Editor)**
   - Input: Raw video file + editing parameters
   - Process: Applies specified edits (trim, crop, format conversion)
   - Output: Processed video file + FFmpeg command log
   - Hand-off: Video file to Copywriting stage

2. **Copywriting Stage**
   - Input: Processed video + marketing context
   - Process: Generates persuasive copy based on video content
   - Output: Marketing copy (headlines, CTAs, descriptions)
   - Hand-off: Complete copy package to Transcript stage

3. **Transcript Extraction Stage (video-transcript-downloader)**
   - Input: Final video file (optional URL for source reference)
   - Process: Extracts clean transcript with optional timestamps
   - Output: Formatted transcript document
   - Hand-off: Transcript + video back to Editing stage for final packaging

## Output Format

The service returns a structured production package containing:
```json
{
  "video_asset": "processed.mp4",
  "marketing_copy": {
    "headline": "Product Launch 2023",
    "description": "Discover our revolutionary new features...",
    "cta": "Limited time offer - Order now!"
  },
  "transcript": "Full transcript text...",
  "production_metadata": {
    "timestamp": "2023-11-15T14:30:00Z",
    "workflow_version": "1.0"
  }
}
```

## Examples & Best Practices

**Typical Use Case:**
1. Edit raw interview footage into 60-second clips
2. Generate LinkedIn post copy for each clip
3. Include transcripts for accessibility

**Best Practices:**
- Specify target platform early (affects aspect ratio and copy length)
- Provide clear product/audience details for best copy results
- Review transcript before finalizing marketing copy
- Use consistent naming conventions for multi-video projects

**Output Continuity:**
Each stage maintains these core fields:
- Original source reference
- Task timestamp
- Production version marker
- Consistent file naming convention
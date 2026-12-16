```yaml
name: Video Content Production Suite
description: End-to-end workflow for creating and distributing processed video content with summaries and social media scheduling
version: 1.0.0
author: Enterprise Workflow Architect
```

# Service Overview

This integrated service provides complete video content production capabilities for marketing teams and content creators. It handles video processing, content summarization, and social media distribution as a continuous workflow. The service is designed for organizations that need to quickly transform raw video assets into platform-optimized content while maintaining consistent messaging across channels.

Intended users include:
- Social media managers creating content calendars
- Video editors preparing clips for distribution
- Marketing teams repurposing long-form content
- Content strategists maintaining brand consistency

# Usage

**Trigger Phrases:**
- "Process this video and prepare social media posts about it"
- "Create shareable clips from this recording with summaries"
- "Edit this video and schedule posts across our channels"

**Required Inputs:**
- Source video file (required)
- Video processing parameters (operation type, timestamps, format)
- Social media platform targets
- Content themes/topics

**Expected Outputs:**
- Processed video files
- Content summaries
- Scheduled social media posts
- Platform-optimized captions

**Example Invocation:**
"Take this 30-minute product demo video, extract the 2-minute feature highlight from 12:15-14:15, create a summary of the key points, and schedule LinkedIn and Twitter posts with the clip for next Tuesday."

# Workflow Description

1. **Video Processing Stage (FFmpeg Video Editor)**
   - Receives raw video file and editing instructions
   - Produces processed video clip and FFmpeg command log
   - Valid output contains the edited video file ready for distribution
   - Hands off to Summarizer with video file and processing metadata

2. **Content Summarization Stage (Summarizer)**
   - Receives processed video file and optional configuration
   - Generates condensed summary preserving key claims
   - Output includes summary text and important terms to retain
   - Hands off to Social Media Scheduler with summary and video file

3. **Distribution Planning Stage (Social Media Scheduler)**
   - Receives video file and summary content
   - Creates platform-optimized posts and content calendar
   - Output includes scheduled posts and repurposing suggestions
   - Completes cycle by making new video assets available for future edits

Each stage's output serves as natural input for the next:
- Processed videos provide source material for summaries
- Summaries inform social media post content
- Scheduling outputs may trigger additional video edits for platform requirements

# Output Format

Hand-off payloads maintain this structure:
```json
{
  "video_asset": "processed_file.mp4",
  "content_summary": "2-3 sentence summary",
  "platform_requirements": {
    "target_platforms": ["Twitter", "LinkedIn"],
    "optimal_formats": ["mp4", "mov"]
  },
  "continuity_fields": {
    "session_id": "uuid-string",
    "timestamp": "ISO-8601"
  }
}
```

# Examples and Best Practices

**Typical Use Case:**
A marketing team processes webinar recordings into:
1. 60-second highlight clips (Video Processing)
2. Tweet-length summaries (Summarizer)
3. Threaded Twitter posts with scheduled times (Social Media Scheduler)

**Best Practices:**
- Specify exact timestamps for video clips to ensure consistent content
- Include target platform requirements early in the workflow
- Use the summary stage to identify key messaging points
- Review social media scheduling outputs before final publication

**Output Continuation:**
The final social media calendar creates new actionable items for:
- Additional video edits based on platform performance
- Follow-up summary versions for different audiences
- Updated scheduling based on engagement metrics
```yaml
---
name: Content Creation Pipeline
description: A coordinated workflow for creating, refining, and distributing written content across multiple platforms.
version: 1.0
author: Enterprise Workflow Architect
---

# Content Creation Pipeline

## Service Overview

This integrated service transforms raw ideas into polished content suitable for professional communication and social media distribution. The pipeline handles:

1. Initial drafting and voice refinement
2. Content summarization for different audiences
3. Platform-specific adaptation
4. Source material acquisition

**Business Value:** Maintains consistent voice across all content while optimizing for each distribution channel. Reduces content creation time by 60% compared to manual processes.

**Intended Users:**
- Marketing teams creating campaign materials
- Executives preparing thought leadership content
- Content strategists repurposing materials across channels
- Social media managers maintaining engagement

**Usage Context:** Ideal for organizations requiring consistent, high-quality written content across internal and external channels with minimal turnaround time.

## Usage

**Trigger Phrases:**
- "Prepare a LinkedIn post about our latest research"
- "Create social media content from this white paper"
- "Draft and distribute an executive summary of this meeting"
- "Turn this video transcript into blog posts and tweets"

**Required Inputs:**
- Core content (draft text, source material, or video URL)
- Optional configuration files (style guides, audience profiles)
- Platform preferences for distribution

**Expected Outputs:**
- Final polished content ready for each target platform
- Supporting materials (transcripts, summaries, templates)
- Distribution strategy recommendations

**Example Invocation:**
"Take this product announcement draft and create: 1) An executive summary for leadership, 2) LinkedIn post for our corporate account, 3) Twitter thread with key takeaways, using the brand voice guidelines in config.yaml."

## Workflow Description

### Stage 1: Writing
**Role:** Creates initial drafts or refines existing content to match the user's voice and style requirements.
**Inputs:**
- Raw content or ideas to develop
- Optional style guides and voice references
**Outputs:**
- Polished written content
- Updated style references
**Hand-off:** Content passes to summarization with context about intended audiences.

### Stage 2: Summarizer
**Role:** Creates condensed versions of content for different audiences or platforms.
**Inputs:**
- Full-length content from Writing stage
- Audience specifications
**Outputs:**
- Executive summaries
- TL;DR versions
- Platform-length appropriate cuts
**Hand-off:** Summarized content moves to social adaptation with platform specifications.

### Stage 3: Social Content
**Role:** Adapts content for specific social platforms and audiences.
**Inputs:**
- Core content from previous stages
- Platform requirements
- Engagement goals
**Outputs:**
- Platform-optimized posts
- Content calendar recommendations
- Cross-posting strategy
**Hand-off:** Requests source materials when needed for content verification.

### Stage 4: Video Transcript Downloader
**Role:** Acquires and prepares source materials for content creation.
**Inputs:**
- Video URLs
- Format preferences
**Outputs:**
- Clean transcripts
- Source video/audio files
**Hand-off:** Raw materials return to Writing stage for new content creation.

## Output Format

All stages maintain these continuity fields:
- `content_id`: Unique identifier for the content package
- `version`: Iteration counter for revisions
- `last_modified`: Timestamp of most recent edit
- `next_action`: Recommended follow-up task

Stage-specific outputs maintain their native formats while including these standard fields.

## Examples & Best Practices

**Multi-platform Distribution:**
1. Writing creates detailed blog post
2. Summarizer produces 3 versions (executive, technical, layperson)
3. Social Content adapts each for appropriate channels

**Content Recycling:**
1. Video Downloader acquires webinar recording
2. Writing extracts key insights
3. Summarizer creates tweet-sized takeaways
4. Social Content schedules thread rollout

**Best Practices:**
- Maintain all source files with original content_id
- Use version numbers when repurposing existing content
- Schedule social distribution immediately after content approval
- Archive final outputs with complete metadata for future reuse
```
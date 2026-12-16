```yaml
name: Content Creation Pipeline
description: A coordinated workflow for producing professional written content, blog posts, social media material, and video transcripts in a unified voice.
version: 1.0
author: Enterprise Workflow Architect
```

# Content Creation Pipeline

## Service Overview

This integrated service enables professionals to create polished content across multiple formats while maintaining consistent voice and style. The pipeline handles:
- Initial drafting and voice-aligned writing
- Long-form blog/article composition
- Social media content generation
- Video transcript extraction

**Intended Users:** Content creators, marketing professionals, thought leaders, and knowledge workers who need to produce cohesive written materials across multiple platforms.

**Business Value:** Maintains brand voice consistency while streamlining content production from initial draft through social media distribution. Reduces context-switching between different content creation tools.

## Usage

**Trigger Phrases:**
- "Help me create a blog post about [topic] and promote it on social media"
- "Draft an article about [subject] and prepare supporting social content"
- "Create content about [theme] for our blog and social channels"

**Required Inputs:**
- Core topic/subject matter
- Optional: Target length, audience details, platform preferences

**Expected Outputs:**
- Completed blog post
- Platform-optimized social content
- Clean video transcripts (when requested)

**Example Invocation:**
"Create a 1200-word blog post about AI productivity tools for tech professionals, with accompanying LinkedIn and Twitter content. Include transcripts from these three reference videos."

## Workflow Description

1. **Writing Stage**
   - Role: Creates initial drafts and edits content in the user's authentic voice
   - Inputs: Optional configuration files for writing preferences and project context
   - Outputs: Polished written content, style/template artifacts
   - Hand-off: Passes refined content to blog composition

2. **Blog Composition**
   - Role: Develops long-form content matching the writer's distinctive style
   - Inputs: Core topic, research materials, target length
   - Outputs: Complete blog post or article
   - Hand-off: Routes content for social media adaptation

3. **Social Content Creation**
   - Role: Adapts core content for various social platforms
   - Inputs: Platform goals, audience details, brand voice guidelines
   - Outputs: Platform-optimized posts and engagement strategy
   - Hand-off: Optionally passes to transcript processing

4. **Transcript Processing**
   - Role: Extracts clean transcripts from reference videos
   - Inputs: Video URLs, language preferences, formatting options
   - Outputs: Text transcripts and optional media files
   - Hand-off: Returns to writing stage for incorporation

Each stage's output serves as valid input for the next:
- Writing provides voice-consistent raw material for blog composition
- Blog posts contain substantive content for social adaptation
- Social strategy may reference video transcripts
- Transcripts feed back into the writing process for content enhancement

## Output Format

**Standard Hand-off Structure:**
```json
{
  "content": "<primary textual output>",
  "metadata": {
    "content_type": "<blog|social|transcript>",
    "source_references": [],
    "continuation_token": "<optional session identifier>"
  }
}
```

**Continuity Fields:**
- `continuation_token`: Maintains workflow context when cycling back to earlier stages
- `source_references`: Tracks incorporated materials across stages

## Examples and Best Practices

**Effective Use Cases:**
1. Thought leadership content development:
   - Draft core article
   - Adapt for LinkedIn long-form and Twitter threads
   - Incorporate supporting video references

2. Content repurposing:
   - Extract key insights from video transcripts
   - Develop into blog post
   - Create social media snippets

**Best Practices:**
- Begin with clear topic definition for consistent messaging
- Maintain style guides across all content types
- Use transcript processing to incorporate multimedia references
- Schedule social content shortly after blog publication

**Anti-Patterns:**
- Mixing multiple unrelated topics in one workflow
- Omitting audience specifications for social adaptation
- Using raw transcripts without editorial refinement
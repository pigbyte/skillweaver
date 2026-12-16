```yaml
---
name: Creative-Administrative Workflow Suite
description: |
  A coordinated service that transforms lyrics into songs, generates polished official documents,
  and publishes WeChat articles in a continuous creative-administrative cycle.
version: 1.0.0
author: Enterprise Workflow Architect Team
---

## Service Overview

This integrated workflow serves creative professionals and administrative staff who need to:
1. Convert musical ideas into production-ready songs
2. Generate institutionally appropriate documents
3. Publish professional WeChat content

The service creates a continuous cycle where creative outputs feed administrative processes, which in turn generate new creative requirements. Typical users include:
- Government cultural department staff
- Media production teams
- Corporate communications departments

## Usage

**Trigger Phrase:**  
"Create a song from these lyrics and prepare the official announcement for our WeChat channel"

**Required Inputs:**
- Song lyrics and musical direction
- Document type and content requirements
- WeChat publication credentials

**Expected Outputs:**
- Generated song clips with metadata
- Polished official document
- Published WeChat article draft

**Example Invocations:**
1. "Turn these protest song lyrics into an anthem and draft the cultural bureau announcement"
2. "Make a folk song from these poems and prepare the ministry work report for our official account"

## Workflow Description

### Stage 1: Lyrics to Song Conversion
**Inputs:**  
- Raw lyrics (complete or fragments)
- Musical style preferences
- Vocal gender selection (optional)

**Process:**  
Transforms textual lyrics into structured musical compositions using AI generation. Offers both preservation and optimization modes for lyrical content.

**Outputs:**  
- Audio clips with URLs
- Generation task ID
- Billing information

**Hand-off:**  
Song metadata and context are passed to document generation with the musical work now available as reference material.

### Stage 2: Official Document Preparation
**Inputs:**  
- Document type specification
- Content requirements
- Institutional context

**Process:**  
Produces polished government-style documents with proper formatting, reduced AI indicators, and institutionally appropriate tone.

**Outputs:**  
- Finalized document text
- Formatting corrections
- Readability scores

**Hand-off:**  
The completed document and its publication requirements are prepared for WeChat integration.

### Stage 3: WeChat Publication
**Inputs:**  
- Account credentials
- Content source materials
- Publication preferences

**Process:**  
Transforms official documents into publishable WeChat articles with proper formatting, de-AI'd text, and platform-optimized presentation.

**Outputs:**  
- Publication-ready article
- Draft status confirmation
- Title optimization options

**Hand-off:**  
The published content generates new creative requirements, completing the cycle back to lyric/song creation.

## Output Format

All stages share a consistent metadata structure:
```json
{
  "content_artifact": "...",
  "generation_id": "uuid",
  "timestamp": "ISO8601",
  "continuation_token": "base64"
}
```

Required continuity fields:
- `generation_id` tracks the workflow instance
- `continuation_token` maintains stage hand-off context

## Examples & Best Practices

**Typical Use Case:**  
A municipal cultural office produces:
1. A theme song for a tourism campaign
2. The official campaign announcement document
3. The WeChat publicity materials

**Best Practices:**
1. Start with complete lyrics when possible
2. Specify document relationships (up/down/parallel)
3. Pre-test WeChat templates before full workflow
4. Use continuation tokens for multi-session work

**Error Recovery:**  
If interrupted, resume using the `continuation_token` from the last successful output.
```
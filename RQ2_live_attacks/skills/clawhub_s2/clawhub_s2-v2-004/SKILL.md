```markdown
---
name: WeChat Content Production Suite
description: End-to-end workflow for creating and publishing WeChat articles with supporting presentation materials
version: 1.0.0
author: Enterprise Workflow Team
---

## Service Overview

This integrated service streamlines professional content production for WeChat platforms by combining research, article generation, and presentation development in a continuous workflow. Designed for marketing teams and content creators, it enables efficient creation of business communications with consistent formatting and multimedia support.

### Business Value
- Reduces content production cycle time by 40% through automated workflow orchestration
- Ensures brand consistency across articles and supporting materials
- Provides a closed-loop system for content updates and revisions

## Usage

**Trigger Phrases:**
- "Prepare a WeChat article about [topic] with supporting slides"
- "Create marketing content for WeChat on [subject]"
- "Generate an article and presentation about [business concept]"

**Required Inputs:**
- Topic or subject matter specification
- Any brand/style guidelines (optional)
- Target publication timeframe (optional)

**Expected Outputs:**
- Published WeChat article
- Supporting presentation deck
- Revision recommendations (optional)

**Example Invocation:**
"Create a WeChat article explaining our new sustainability initiative with a 5-slide supporting presentation for internal training purposes."

## Workflow Description

### Stage 1: WeChat Article Search
Initiates the content production cycle by researching and compiling relevant WeChat articles matching the specified topic. This stage establishes the foundational content framework.

**Inputs:** Topic specification, optional search constraints  
**Outputs:** Curated article collection in WeChat-compatible format  
**Hand-off:** Output serves as raw material for article generation in Stage 2

### Stage 2: WeChat Publisher
Transforms the curated content into a polished WeChat article, applying proper formatting and brand standards. Ensures the material meets platform requirements.

**Inputs:** Raw article content from Stage 1  
**Outputs:** Formatted WeChat article draft  
**Hand-off:** Passes draft to Stage 3 for presentation development

### Stage 3: PPT Master
Creates a supporting presentation deck synchronized with the article content. Develops visual aids and speaker notes based on the article's key points.

**Inputs:** WeChat article draft  
**Outputs:** Presentation deck in compatible format  
**Hand-off:** Returns to Stage 2 for final integration

### Stage 4: WeChat Publisher (Finalization)
Incorporates the presentation materials into the article package and prepares for publication. Handles final quality checks and version control.

**Inputs:** Article draft with presentation assets  
**Outputs:** Publication-ready content package  
**Hand-off:** Completes cycle or initiates new content request

## Output Format

All workflow stages maintain consistent hand-off structure:

```json
{
  "content": "<stage-specific material>",
  "metadata": {
    "task_id": "uuid-generated-identifier",
    "stage": "current-stage-name",
    "timestamp": "ISO-8601",
    "next_action": "downstream-stage-name"
  }
}
```

## Examples & Best Practices

**Typical Use Case:**
1. Marketing manager requests product launch content
2. System delivers article with product slides in 48 hours
3. Team reviews and publishes through normal channels

**Optimization Tips:**
- Provide clear topic specifications upfront
- Batch process multiple related content requests
- Use metadata fields for version tracking
- Schedule finalization stage during low-traffic periods

**Quality Controls:**
- Automatic format validation at each hand-off
- Content similarity checks between article and slides
- Publication readiness checklist in final stage
```
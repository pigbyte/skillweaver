```markdown
---
name: "Content Production Suite"
description: "End-to-end workflow for professional content creation, branding, and official documentation"
version: "1.0.0"
author: "Enterprise Content Automation Team"
---

## Service Overview

This integrated service streamlines professional content production for corporate communications teams, government relations specialists, and marketing professionals. The workflow combines article creation, brand asset generation, official documentation drafting, and natural language refinement into one continuous production chain.

Key business value:
- Maintains institutional voice across all content types
- Ensures brand consistency between published materials and visual identity
- Reduces repetitive manual formatting and quality control tasks
- Preserves document authenticity while removing AI artifacts

Intended users:
- Corporate communications departments
- Government agency public affairs teams
- Marketing and branding professionals
- Institutional content producers

Usage context:
- Official announcements and policy communications
- Brand-aligned thought leadership content
- Regulated industry documentation
- Government-to-citizen information dissemination

## Usage

**Trigger Phrases:**
- "Prepare an official announcement with matching brand assets"
- "Create a policy document package with supporting media"
- "Produce brand-consistent communications materials"
- "Generate compliant documentation with visual identity"

**Required Inputs:**
- Authentication credentials (WeChat app_id/app_secret)
- Content source material (text, URLs, or topics)
- Brand identity parameters (name, industry, color preferences)
- Document specifications (type, purpose, audience)

**Expected Outputs:**
- WeChat-ready article in draft status
- Brand-aligned logo variants
- Format-compliant official document
- Humanized final text version

**Example Invocation:**
```json
{
  "app_id": "wx123456789",
  "app_secret": "abcdef123456",
  "content": "Q3 sustainability initiatives",
  "brand_name": "GreenFuture",
  "industry_or_style": "environmental",
  "document_type": "通知",
  "purpose": "announce office recycling program"
}
```

## Workflow Description

1. **Content Creation (wechat-ai-publisher)**
   - Inputs: Raw materials, topics, or URLs
   - Processing: Structured article development through:
     - Material collection
     - Topic scoring
     - Template-based writing
     - AI pattern removal
     - Visual optimization
   - Outputs: Publication-ready article draft
   - Hand-off: Brand identity parameters to logo maker

2. **Brand Asset Generation (ai-logo-maker)**
   - Inputs: Brand specifications from prior stage
   - Processing: Visual identity development through:
     - Design concept exploration
     - Color scheme application
     - Format optimization
   - Outputs: Professional logo variants
   - Hand-off: Visual identity context to document skill

3. **Official Documentation (official-document-skill)**
   - Inputs: Content draft with brand context
   - Processing: Institutional formatting through:
     - Document type validation
     - Tone alignment
     - Fact verification
     - Format compliance
   - Outputs: Polished official document
   - Hand-off: Text for final humanization

4. **Natural Language Refinement (humanizer)**
   - Inputs: Formatted document text
   - Processing: Authenticity enhancement through:
     - AI pattern detection
     - Institutional voice calibration
     - Natural phrasing adjustment
   - Outputs: Human-sounding final version
   - Hand-off: Completed package to publisher

Each stage's output provides necessary context for the next:
- The article draft establishes content parameters for branding
- Logo assets inform document formatting requirements
- Official document structure guides natural language adjustments
- Humanized text finalizes the production cycle

## Output Format

The workflow maintains these consistent hand-off elements:

```json
{
  "content_package": {
    "article": "<formatted_html>",
    "brand_assets": {
      "primary_logo": "<url>",
      "variants": ["<url>", "<url>"]
    },
    "official_document": "<formatted_text>",
    "humanized_version": "<final_text>",
    "production_metadata": {
      "timestamp": "ISO8601",
      "cycle_id": "UUID"
    }
  }
}
```

## Examples and Best Practices

**Typical Use Case:**
A municipal government needs to announce a new recycling program through:
1) Official bulletin (下行文)
2) Public WeChat article
3) Program branding

**Best Practices:**
1. Start with complete brand parameters
2. Verify document type matches purpose
3. Review humanized output before publishing
4. Use cycle_id to track revisions

**Quality Control:**
- Compare topic scores against audience needs
- Validate logo scalability across use cases
- Check document format compliance
- Verify humanization preserves key facts

**Continuity Tips:**
- Reuse cycle_id for related content packages
- Maintain brand color consistency
- Preserve institutional voice across outputs
- Track formatting requirements through stages
```
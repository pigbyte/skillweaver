```yaml
---
name: "Chinese Official Content Production Suite"
description: "End-to-end service for creating, refining, and publishing institution-grade Chinese content with reduced AI detection signatures"
version: 1.0.0
author: "Enterprise Workflow Architecture Team"
---

# Service Overview

This coordinated service transforms raw content into polished official documents and WeChat articles while systematically reducing AI detection signatures. The workflow maintains institutional tone and formatting standards through four specialized processing stages, creating production-ready materials for government agencies and official media outlets.

**Business Value:**
- Ensures compliance with Chinese official writing standards
- Systematically removes AI-generation artifacts while preserving content integrity
- Provides audit trails of all content transformations
- Maintains single workflow from draft to publication-ready materials

**Intended Users:**
- Government document drafters
- Official media content producers
- Institutional communication teams
- Policy research departments

**Usage Context:**
- Preparing official notices and reports
- Drafting institutional communications
- Publishing authoritative content on official platforms
- Revising externally-facing documents

# Usage

**Trigger Phrases:**
- "Prepare an official [document type] about [subject] with reduced AI detection"
- "Create a WeChat article from this content while removing AI patterns"
- "Revise this draft to meet institutional standards and sound more natural"
- "Process this text through full official content refinement"

**Required Inputs:**
1. Source content (text or draft)
2. Target format specifications (document type or publication template)
3. Institutional context (issuer, recipient relationship when applicable)

**Expected Outputs:**
- Fully processed document or article
- Transformation audit log
- AI signature reduction metrics
- Format compliance verification

**Example Invocations:**
1. "Create a 通知 about the new policy using this draft text, making it sound natural for our department"
2. "Turn this research summary into a 深度解读 WeChat article using the institutional template"

# Workflow Description

## Stage 1: AI Signature Reduction
**Input:** Raw source text  
**Processing:** Applies five-layer transformation to reduce detectable AI patterns while preserving factual accuracy  
**Outputs:** 
- Rewritten text
- Detailed transformation log
- Five-metric quality scores  
**Hand-off:** Passes to humanizer with structural metadata

*Rationale: Establishes baseline content integrity before stylistic refinement*

## Stage 2: Humanization
**Input:** AI-reduced text  
**Processing:** Removes remaining AI writing patterns through 12-point naturalization checklist  
**Outputs:** 
- Human-like text with natural flow  
**Hand-off:** Passes to official document formatter with content classification

*Rationale: Prepares content for institutional formatting while maintaining authentic voice*

## Stage 3: Official Document Preparation
**Input:** Humanized content + document specifications  
**Processing:** Applies correct document format, institutional tone, and People's Daily expression standards  
**Outputs:** 
- Polished official document
- Format compliance verification
- Final AI signature score  
**Hand-off:** For WeChat articles, passes to publisher with full metadata

*Rationale: Ensures proper institutional presentation of finalized content*

## Stage 4: WeChat Publication Preparation
**Input:** Official-ready content + publication parameters  
**Processing:** Converts to WeChat format with template application, final AI check, and automated drafting  
**Outputs:** 
- Publication-ready article
- Draft status confirmation
- Title optimization options  
**Hand-off:** Completes cycle or returns to Stage 1 for revisions

*Rationale: Delivers finished product ready for official channels*

# Output Format

All stages maintain consistent metadata structure:
```json
{
  "content": "<processed_text>",
  "metadata": {
    "processing_log": "<transformation_steps>",
    "quality_scores": {
      "ai_reduction": 0-100,
      "human_likeness": 0-100,
      "format_compliance": 0-100
    },
    "continuity_id": "<session_identifier>",
    "timestamps": {
      "stage_entry": "ISO8601",
      "stage_exit": "ISO8601"
    }
  }
}
```

# Examples & Best Practices

**Typical Workflow:**
1. Submit draft policy explanation
2. Receive AI-reduced version with audit log
3. Review humanized text adjustments
4. Obtain properly formatted official document
5. Publish to WeChat with automatic drafting

**Optimization Tips:**
- Provide complete institutional context upfront
- Review transformation logs before finalizing
- Use quality scores to guide revisions
- Maintain continuity IDs for multi-session work

**Quality Indicators:**
- AI flavor score below 20/100
- Human likeness score above 80/100
- Format compliance at 100/100
- Complete transformation audit trail

This service completes when content reaches publication-ready state with verified quality metrics, or when returned for additional refinement cycles.
```
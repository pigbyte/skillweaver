```yaml
---
name: "WeChat Official Document Publishing Workflow"
description: "An end-to-end service for creating, refining, and publishing official documents on WeChat Official Accounts"
version: "1.0"
author: "Enterprise Workflow Architecture Team"
---

# Service Overview

This workflow provides a complete solution for government agencies and official organizations to produce polished, institutionally appropriate content for WeChat Official Accounts. The service transforms raw materials into publication-ready documents through structured refinement stages while maintaining strict format compliance and natural expression.

**Business Value:**
- Ensures consistent document quality meeting institutional standards
- Reduces repetitive manual editing and formatting work
- Maintains proper official tone while avoiding detectable AI patterns
- Streamlines the publishing process from draft to WeChat submission

**Intended Users:**
- Government public affairs officers
- Institutional communication teams
- Official account operators requiring formal documentation

**Usage Context:**
- Preparing official announcements and policy communications
- Creating institutional reports for public dissemination
- Producing formal documents requiring People's Daily-style expression

# Usage

**Trigger Phrases:**
- "Prepare an official document for our WeChat account"
- "Create a polished government report for publication"
- "Draft and publish an institutional announcement"

**Required Inputs:**
- WeChat authentication credentials (app_id, app_secret)
- Document type specification (通知, 报告, 请示, etc.)
- Source content or reference materials

**Expected Outputs:**
- Publication-ready document in WeChat draft system
- Quality assurance metrics (AI flavor score, fact density)
- Alternative title options (when applicable)

**Example Invocation:**
"Prepare a 报告 document about our new policy initiative for WeChat publication, using these briefing notes as source material. Ensure proper institutional tone and minimize AI patterns."

# Workflow Description

1. **Content Preparation (wechat-ai-publisher)**
   - Receives raw materials and document specifications
   - Applies institutional writing templates
   - Performs initial formatting and structure optimization
   - Output: Structured draft document with proper initial formatting

2. **Official Document Refinement (official-document-skill)**
   - Receives structured draft from previous stage
   - Applies government writing standards and formats
   - Ensures proper institutional tone and document type compliance
   - Output: Format-corrected document with institutionally appropriate expression

3. **First Humanization Pass (humanizer)**
   - Receives formatted official document
   - Removes detectable AI writing patterns
   - Adjusts for natural bureaucratic expression
   - Output: Document with reduced AI artifacts while maintaining formal tone

4. **Second Humanization Pass (humanizer)**
   - Receives humanized document for final polish
   - Addresses any remaining stylistic artifacts
   - Ensures consistency with institutional voice
   - Output: Publication-ready document with natural official tone

The workflow then returns to the first stage for final WeChat formatting and submission preparation, creating a continuous improvement cycle for official communications.

# Output Format

**Hand-off Structure:**
```json
{
  "document_content": "Full text of the processed document",
  "format_validation": "Confirmation of proper document structure",
  "style_metrics": {
    "ai_flavor_score": "Quantified assessment of remaining AI patterns",
    "formality_score": "Measurement of appropriate institutional tone"
  },
  "publication_ready": "Boolean indicating draft readiness"
}
```

**Continuity Fields:**
- document_id: Tracking identifier for multi-stage processing
- processing_timestamp: Time markers for workflow coordination
- version_history: Incremental revision tracking

# Examples & Best Practices

**Typical Use Case:**
1. Operator submits policy briefing notes requesting a 报告 document
2. Workflow processes through all refinement stages
3. Returns draft with:
   - Proper red-head formatting
   - Institutionally appropriate language
   - Minimized AI artifacts
   - Ready for WeChat submission

**Quality Assurance Tips:**
- Verify document type matches intended purpose
- Check relationship markers (上行/下行/平行) are accurate
- Review fact density scores for substantive content
- Use secondary humanization pass for high-profile documents

**Performance Notes:**
- Works best with clear source materials and defined document purposes
- Multiple humanization passes recommended for sensitive communications
- Title optimization works best when provided with clear document intent
```
```markdown
---
name: WeChat Content Production Suite
description: Orchestrated workflow for creating and publishing WeChat articles with presentation assets
version: 1.0.0
author: Enterprise Workflow Architect Team
---

## Service Overview

This integrated service streamlines professional content production for WeChat platforms by coordinating specialized tools in a sequenced workflow. Designed for corporate communications teams and digital content producers, it handles the complete lifecycle from research to polished publication with embedded presentation materials.

The service operates in regulated content production environments where brand consistency, source attribution, and multimedia integration are mandatory requirements. It ensures proper formatting and compliance throughout the publishing process while maintaining workflow continuity.

## Usage

**Trigger Phrases:**
- "Prepare a WeChat article with supporting presentation slides about [topic]"
- "Create a branded content package for WeChat covering [subject]"
- "Generate publication-ready materials for our WeChat channel on [theme]"

**Required Inputs:**
- Topic specification (textual description or keywords)
- Any source references or existing materials (optional)

**Expected Outputs:**
- Published WeChat article with integrated presentation elements
- Complete production audit trail

**Example Invocation:**
"Create a WeChat content package explaining our Q3 sustainability initiatives, including presentation slides for key metrics."

## Workflow Description

1. **Article Research (wechat-article-search)**
   - Searches and curates relevant content for the specified topic
   - Outputs structured research materials including text, references, and media links
   - Hand-off to: Content Assembly

2. **Content Assembly (wechat-publisher)**
   - Formats research into WeChat-compatible article structure
   - Applies brand styling and compliance checks
   - Outputs draft article with placeholder markers for presentation assets
   - Hand-off to: Presentation Production

3. **Presentation Production (ppt-master)**
   - Generates professional slides from article content
   - Ensures visual consistency with brand guidelines
   - Outputs presentation files and embed codes
   - Hand-off to: Final Publication

4. **Final Publication (wechat-publisher)**
   - Integrates presentation assets into article
   - Performs final quality checks
   - Publishes complete package to WeChat platform
   - Outputs publication confirmation and analytics setup
   - Hand-off to: New Research Cycle

Each stage's output provides necessary inputs for the next:
- Research provides raw materials for article drafting
- Draft article structures content for presentation generation
- Presentation assets complete the multimedia package
- Published materials trigger new research needs through engagement analytics

## Output Format

All hand-offs maintain this core structure:
```json
{
  "content_id": "session-unique-identifier",
  "production_phase": "current-stage-name",
  "materials": {
    "text_content": [],
    "media_references": [],
    "compliance_marks": []
  },
  "next_actions": []
}
```

Continuity is maintained through:
- Persistent content_id across all stages
- Phase tracking for audit purposes
- Timestamped materials versioning

## Examples & Best Practices

**Effective Use:**
1. Start with clear topic parameters and audience definition
2. Review intermediate outputs before major phase transitions
3. Verify all compliance marks before final publication

**Common Patterns:**
- Recurrent corporate announcements
- Product launch packages
- Quarterly report dissemination

**Quality Checks:**
- Validate presentation asset sizing before final publish
- Confirm all external references have proper attribution
- Test mobile rendering of integrated content
```
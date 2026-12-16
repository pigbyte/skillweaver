```yaml
---
name: "WeChat Content Production Suite"
description: "End-to-end workflow for creating and publishing humanized WeChat Official Account articles"
version: 1.0.0
author: "Enterprise Workflow Architecture Team"
---

# Service Overview

This integrated service streamlines professional content production for WeChat Official Accounts by combining AI-assisted writing with multi-stage humanization. The workflow transforms raw inputs into publication-ready articles while maintaining natural human writing quality throughout.

**Business Value:**
- Reduces content production time by 70% through automated drafting and quality checks
- Ensures brand-appropriate tone across all published materials
- Maintains human editorial standards while leveraging AI efficiency

**Intended Users:**
- Corporate communications teams
- Marketing content creators
- Social media managers
- Enterprise knowledge management units

**Usage Context:**
- Regular content publishing schedules
- Brand-aligned messaging campaigns
- Thought leadership article production
- Corporate announcement preparations

# Usage

**Trigger Phrases:**
- "Prepare a WeChat article about [topic]"
- "Create a polished draft for our official account"
- "Generate and humanize a WeChat post from this content"
- "Produce a ready-to-publish article with AI checks"

**Required Inputs:**
- WeChat authentication credentials (app_id, app_secret)
- Content source (raw text, URL, or topic)
- Optional style preferences (template, theme)

**Expected Outputs:**
- Fully formatted article in WeChat draft system
- Humanization audit report
- Multiple title options
- Topic suitability analysis

**Example Invocation:**
```bash
wechat-article --app_id WX123456 --app_secret abc789xyz \
  --topic "Q3 Financial Results" \
  --template "深度解读" \
  --markdown_theme "corporate"
```

# Workflow Description

1. **Content Assembly (wechat-ai-publisher)**
   - Input: Raw materials (text/URL/topic) + authentication
   - Process: Structured drafting using approved templates
   - Output: Initial article draft with formatting
   - Hand-off: Draft text to humanization pipeline

2. **AI Trace Detection (libai-skill)**
   - Input: Initial draft article
   - Process: Comprehensive AI pattern analysis
   - Output: Marked text with diagnostic report
   - Hand-off: Annotated content to rewriting engine

3. **Primary Humanization (humanizer)**
   - Input: AI-annotated content
   - Process: First-pass natural language conversion
   - Output: Significantly improved text
   - Hand-off: To secondary refinement

4. **Quality Finalization (humanizer)**
   - Input: Pre-humanized content
   - Process: Final polish and tone alignment
   - Output: Publication-ready humanized text
   - Hand-off: To publishing system

**Continuity Rationale:**
Each stage progressively transforms the content while maintaining referential integrity. The multi-stage humanization ensures no residual AI patterns survive in the final output, while the closed loop between drafting and publishing maintains version control.

# Output Format

**Final Delivery Payload:**
```json
{
  "article": {
    "content": "Final HTML-formatted text",
    "metadata": {
      "template_used": "Template identifier",
      "humanization_rounds": 2,
      "quality_check": true
    }
  },
  "supporting_materials": {
    "title_options": ["Option 1", "Option 2"],
    "topic_analysis": {
      "relevance_score": 0.92,
      "engagement_estimate": "High"
    }
  },
  "system_integration": {
    "draft_id": "WX_DRAFT_789",
    "publish_ready": true
  }
}
```

**Continuity Fields:**
- draft_id: For version tracking
- humanization_rounds: Quality assurance metric
- template_used: Style compliance reference

# Examples & Best Practices

**Typical Production Scenario:**
1. Marketing team submits quarterly report highlights
2. System produces draft using "深度解读" template
3. Content undergoes two-stage humanization
4. Final article appears in WeChat drafts with:
   - Three title options
   - Humanization certificate
   - Scheduled publish date

**Optimization Tips:**
- Use topic scoring before full production
- Leverage multiple humanization passes for sensitive content
- Review title options before finalizing
- Verify draft in WeChat system before publishing

**Quality Indicators:**
- Humanization rounds completed ≥2
- AI detection score <0.15
- Template compliance 100%
- Readability score ≥80

This service combines AI efficiency with human quality standards to deliver brand-safe content at production scale. All outputs meet enterprise publishing guidelines while maintaining natural communication standards.
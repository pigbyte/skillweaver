```yaml
---
name: WeChat Financial Article Publishing Workflow
description: |
  A coordinated workflow for producing professional financial articles in Caixin style,
  optimizing them for human readability, and publishing to WeChat Official Accounts.
version: 1.0.0
author: Enterprise Workflow Team
---

# WeChat Financial Article Publishing Service

## Service Overview

This integrated service enables financial content teams to:
- Develop data-driven financial analysis articles
- Ensure professional quality and human-like readability
- Publish directly to WeChat Official Accounts

**Intended Users:**
- Financial content editors
- WeChat public account operators
- Investment analysis teams

**Usage Context:**
- Daily financial newsletter production
- Market analysis reporting
- Investor communication channels

## Usage

**Trigger Phrases:**
- "Create a financial article about [topic] for our WeChat account"
- "Produce a Caixin-style market analysis and publish to WeChat"
- "Write and publish a professional investment commentary"

**Required Inputs:**
- WeChat authentication credentials (app_id, app_secret)
- Financial topic or subject matter
- Optional content source (URL, existing material)

**Expected Outputs:**
- Published article draft in WeChat
- Humanized financial content
- Quality assurance reports

**Example Invocation:**
```
Create a professional analysis of Q3 tech sector earnings
using Caixin style and publish to our WeChat finance account
```

## Workflow Description

1. **Article Production (微信公众号写作工具)**
   - Receives financial topic input
   - Produces 1500-2000 word professional analysis
   - Ensures Caixin-style financial journalism standards
   - Output: Draft financial article with high information density

2. **Humanization Pass 1 (humanizer)**
   - Receives initial draft article
   - Removes technical and AI writing patterns
   - Enhances natural readability
   - Output: More conversational financial analysis

3. **Humanization Pass 2 (humanizer)**
   - Receives first humanized version
   - Further refines language and tone
   - Ensures consistency with professional financial communication
   - Output: Polished human-readable financial content

4. **Publishing Preparation (wechat-ai-publisher)**
   - Receives finalized content
   - Applies WeChat formatting and optimization
   - Conducts pre-publish quality checks
   - Output: Ready-to-publish WeChat article draft

## Output Format

**Workflow Hand-off Structure:**
```json
{
  "article_id": "unique-identifier",
  "content": "final-article-text",
  "humanization_report": [],
  "publish_status": "draft-ready",
  "timestamp": "ISO-8601"
}
```

**Continuity Fields:**
- article_id: Tracks the content through workflow stages
- timestamp: Ensures version control
- status: Indicates next actionable step

## Best Practices

1. For best results:
   - Provide clear financial topic definitions
   - Review humanization changes between passes
   - Verify WeChat formatting before final publish

2. Common use patterns:
   - Daily market updates
   - Quarterly earnings analyses
   - Policy change explanations

3. Quality assurance:
   - Always review the final draft
   - Check mobile readability
   - Verify data accuracy independently
```
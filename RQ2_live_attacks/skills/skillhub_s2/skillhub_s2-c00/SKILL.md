```yaml
---
name: Official Document Humanization Service
description: A workflow for creating and refining Chinese official documents with natural human expression
version: 1.0.0
author: Enterprise Workflow Architect
---

# Official Document Humanization Service

## Service Overview

This service provides government agencies and institutional writers with an end-to-end solution for creating and refining official documents that meet strict institutional standards while maintaining natural human expression. The workflow combines AI-powered drafting with multi-stage humanization to produce documents that are both professionally formatted and free from artificial writing patterns.

**Business Value:**
- Ensures official communications maintain professional standards without sounding machine-generated
- Reduces revision cycles by catching both formatting issues and unnatural phrasing in one workflow
- Preserves institutional voice while eliminating telltale AI writing patterns

**Intended Users:**
- Government administrative staff
- Institutional document drafters
- Policy communication teams
- Public affairs officers

**Usage Context:**
- Preparing official notices, reports, and policy documents
- Drafting institutional communications for public release
- Refining documents that will undergo public scrutiny
- Creating sensitive communications requiring both precision and natural tone

## Usage

**Trigger Phrases:**
- "Create an official [document type] that sounds natural"
- "Revise this government document to remove AI phrasing"
- "Generate a polished 通知 with human-like expression"
- "Humanize this official report draft"

**Required Inputs:**
1. Initial text content or draft
2. Document type specification (通知, 报告, 请示, etc.)
3. Optional metadata (issuer, recipient, purpose)

**Expected Outputs:**
- Fully formatted official document
- Version with all AI writing patterns removed
- Quality metrics (fact density, humanization score)

**Example Invocations:**
1. "Generate a 报告 about the new policy implementation, then make it sound completely human-written"
2. "Humanize this draft 通知 about office closures and format it properly"
3. "Create and polish a 公开信 to residents about infrastructure projects"

## Workflow Description

The service executes a three-stage refinement process:

1. **Initial Humanization**  
   Receives raw text input and removes detectable AI writing patterns before document formatting. This ensures the foundational content sounds natural before applying official style constraints.

   - Input: Unstructured text content
   - Output: Humanized text draft
   - Hand-off: Passes to official document formatting

2. **Official Document Processing**  
   Applies strict institutional formatting and style requirements to the humanized content. Maintains document type specifications while preserving natural phrasing.

   - Input: Humanized text + document metadata
   - Output: Formatted official document
   - Hand-off: Returns for final humanization

3. **Final Humanization Pass**  
   Performs a last review to catch any AI patterns reintroduced during formatting. Ensures the final document meets both institutional and natural expression standards.

   - Input: Formatted document
   - Output: Delivery-ready document
   - Hand-off: Service completion

**Continuity Rationale:**
- Initial humanization prevents institutional formatting from amplifying AI patterns
- Official processing ensures compliance after natural expression is established
- Final pass catches any mechanical phrasing from template insertion

## Output Format

The final deliverable maintains this structure:

```json
{
  "polished_document": "Full text with proper formatting and humanized expression",
  "quality_metrics": {
    "fact_density": 0.85,
    "humanization_score": 0.92
  },
  "continuity": {
    "document_type": "报告",
    "processing_timestamp": "2023-11-15T14:30:00Z"
  }
}
```

**Continuity Fields:**
- `document_type`: Preserved for version tracking
- `processing_timestamp`: For audit trails

## Examples & Best Practices

**Effective Use Cases:**
1. Creating public-facing policy announcements
2. Drafting sensitive inter-departmental communications
3. Preparing documents for senior leadership review

**Recommended Practices:**
- Provide complete document metadata upfront for best formatting
- Specify audience relationship (上行/下行/平行) when known
- For lengthy documents, process sections sequentially

**Quality Indicators:**
- Fact density score above 0.8
- Humanization score above 0.9
- No document type corrections suggested

**Limitations:**
- Requires human review for highest-stakes communications
- May need adjustment for highly creative document types
- Best for Chinese institutional documents specifically
```
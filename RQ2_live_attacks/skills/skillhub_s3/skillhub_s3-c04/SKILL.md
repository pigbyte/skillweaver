```yaml
---
name: Office Workflow Orchestrator
description: Integrated document processing pipeline combining creation, analysis, and summarization
version: 1.0.0
author: Enterprise Workflow Team
---

## Service Overview

This unified service provides end-to-end document processing for business professionals working with Office/WPS files. The workflow combines document creation/editing, voice-of-customer analysis, and intelligent summarization into a continuous cycle optimized for knowledge workers handling reports, contracts, and presentations.

Key business value:
- Maintains document integrity through the entire processing chain
- Preserves security and formatting standards during transformations
- Automates the transition between content creation and analysis phases

Intended users:
- Business analysts preparing reports
- Customer experience teams processing feedback
- Executives requiring distilled insights

Usage context:
- Office environments using WPS/Office suite
- Document-heavy workflows requiring analysis
- Secure file handling with audit requirements

## Usage

**Trigger Phrases:**
- "Create a customer feedback report from survey data"
- "Analyze and summarize this contract draft"
- "Process these quarterly reports and extract key findings"

**Required Inputs:**
- Task specification (create/edit/convert/batch)
- Content type when creating new files (text/data/presentation)
- Optional existing files for editing

**Expected Outputs:**
- Processed Office files (docx/xlsx/ppt)
- Analysis results in structured format
- Executive summaries with key points

**Example Invocations:**
1. "Create a customer survey spreadsheet, analyze the responses, and give me a one-page summary"
2. "Take this presentation draft, extract the main points, and format them as bullet points"
3. "Process these 10 quarterly reports and highlight common themes"

## Workflow Description

### Stage 1: Document Processing (smart-office-guardian)
Creates or prepares Office/WPS files according to specified requirements. Handles formatting, conversion, and batch operations while maintaining document security standards.

**Inputs:**
- Task type (create/edit/convert/batch)
- Content type for new files
- Optional existing files

**Outputs:**
- Created/converted documents
- Processed file batches

**Hand-off:**
Processed files move to analysis stage, preserving original formatting and security attributes.

### Stage 2: Voice Analysis (voicescope-voc-insight)
Extracts and structures customer feedback or other textual content from spreadsheets or documents.

**Inputs:**
- Office files from previous stage
- Text column specifications

**Outputs:**
- Structured analysis results
- Normalized text content

**Hand-off:**
Analysis results prepared for summarization while maintaining document references.

### Stage 3: Insight Generation (summarize)
Produces executive summaries and key points from processed content.

**Inputs:**
- Analysis results or original documents
- Summary length preferences

**Outputs:**
- Concise summaries
- Extracted keywords

**Hand-off:**
Summaries return to document processing for incorporation into reports or presentations.

## Output Format

**Stage Hand-off Structure:**
```json
{
  "document_reference": "file_id/original_name",
  "content_type": "text/data/presentation",
  "processed_content": "text_or_structured_data",
  "security_markers": ["original_doc_security_flags"],
  "summary_requirements": {
    "length": "short/medium/long",
    "format": "text/markdown/json"
  }
}
```

**Continuity Fields:**
- document_reference: Maintains file lineage
- security_markers: Preserves original protections
- content_type: Guides next-stage processing

## Examples & Best Practices

**Typical Workflow:**
1. Create survey spreadsheet template
2. Populate with customer responses
3. Analyze sentiment and themes
4. Generate summary dashboard
5. Incorporate findings into presentation

**Optimization Tips:**
- Batch similar documents for consistent processing
- Preserve original files before conversion
- Chain related operations in single requests
- Use consistent naming for version control

**Error Handling:**
- Invalid Office files return to creator for correction
- Analysis failures trigger re-processing
- Formatting issues revert to last valid version
```
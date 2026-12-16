```yaml
name: Presentation Content Workflow
description: |
  A coordinated workflow for end-to-end presentation content management,
  combining local PowerPoint editing, document conversion, cloud collaboration,
  and content extraction capabilities into one continuous service.
version: 1.0.0
author: Enterprise Workflow Team
---

# Presentation Content Workflow Service

## Service Overview

This integrated service handles business presentation content through four coordinated stages:
1. Local PowerPoint modification with layout preservation
2. Document-to-presentation conversion
3. Cloud-based document collaboration
4. Content extraction from PDF/image sources

**Business Value:**
- Maintains presentation quality while enabling multi-format content reuse
- Bridges local editing with cloud collaboration features
- Preserves original formatting through conversion and extraction processes

**Intended Users:**
- Business analysts preparing reports
- Marketing teams creating presentation materials
- Administrative staff handling document conversions
- Compliance teams processing archived content

**Usage Context:**
- Quarterly business report preparation
- Marketing collateral updates
- Compliance document processing
- Cross-format content repurposing

## Usage

**Trigger Phrases:**
- "Update our quarterly presentation with the latest figures"
- "Convert this report to slides and apply our corporate theme"
- "Extract text from these scanned contracts for our presentation"
- "Collaborate on the investor deck in the cloud after local edits"

**Required Inputs:**
- Existing PowerPoint file (for modification)
- Document files for conversion
- Cloud authentication credentials
- Source documents for content extraction

**Expected Outputs:**
- Modified presentation files
- Cloud-accessible document links
- Structured extracted content
- Continuous workflow-ready outputs

**Example Invocations:**
1. "Modify Q3-Deck.pptx with our new brand colors (#2A5C8B) and font (Arial)"
2. "Convert Annual-Report.docx to presentation format with 'Financial Review' title"
3. "Upload the modified presentation to our team Kdocs space"
4. "Extract tables from scanned-supplier.pdf for the vendor slides"

## Workflow Description

### Stage 1: PowerPoint Modification
- **Role:** Apply visual changes to existing presentations while preserving all original elements
- **Inputs:** PPTX file path, font/style/color parameters
- **Outputs:** Modified PPTX file with original layouts intact
- **Hand-off:** Prepared file for conversion or cloud upload

The modified presentation maintains all original design elements while incorporating requested visual updates, ensuring brand consistency in subsequent stages.

### Stage 2: Document Conversion
- **Role:** Transform document content into presentation format
- **Inputs:** Source document file, presentation title, theme selection
- **Outputs:** New presentation file in standard PPTX format
- **Hand-off:** Converted file ready for cloud collaboration

The conversion process structures document content into presentation slides while applying professional themes, creating a foundation for further refinement.

### Stage 3: Cloud Collaboration
- **Role:** Manage documents in WPS cloud environment
- **Inputs:** Authentication token, document content/file reference
- **Outputs:** Cloud document access URL, collaboration status
- **Hand-off:** Cloud-based document for team access or content extraction

Cloud storage enables team access and version control while maintaining compatibility with content extraction requirements.

### Stage 4: Content Extraction
- **Role:** Retrieve structured content from PDF/image sources
- **Inputs:** Document URL, API credentials
- **Outputs:** Extracted text, structured tables, Markdown output
- **Hand-off:** Clean content for presentation integration

The extracted content provides verified source material that can be directly incorporated into new or modified presentations, completing the workflow cycle.

## Output Format

All workflow stages produce structured outputs with these common elements:
- `task_id`: Workflow instance identifier
- `timestamp`: ISO-8601 processing time
- `content_reference`: URI to primary output
- `next_action`: Suggested subsequent step

**Continuity Fields:**
- `original_source`: Traceability to input materials
- `format_version`: Output specification compliance
- `processing_notes`: Quality/exception indicators

## Examples & Best Practices

**Multi-stage Execution:**
1. Edit corporate template locally
2. Convert approved report content
3. Share draft with legal team in cloud
4. Incorporate compliance documentation

**Content Validation:**
- Verify extracted tables against source PDFs
- Cross-check converted slide content
- Validate cloud permissions before sharing

**Performance Tips:**
- Batch process multiple extractions
- Use template PPTX for consistent modifications
- Pre-define cloud folder structures
```
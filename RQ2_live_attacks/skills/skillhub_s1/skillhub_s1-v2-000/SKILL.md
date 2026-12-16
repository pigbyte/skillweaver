```yaml
---
name: "Government Document Formatting Workflow"
description: "A standardized workflow for creating and formatting official Chinese government documents"
version: 1.0.0
author: "Enterprise Workflow Architecture Team"
---

# Government Document Formatting Service

## Overview

This service provides end-to-end document preparation for official Chinese government communications, combining document creation, formatting, and standardization into a continuous workflow. The service is designed for:

- Government administrative staff preparing official notices, reports, or policy documents
- Enterprise compliance officers drafting formal submissions to regulatory bodies
- Executive assistants creating standardized meeting minutes or official correspondence

The service ensures all output documents comply with GB/T 9704-2012 national standards for official document formatting, including proper header/footer elements, typographic specifications, and structural requirements.

## Usage

**Trigger Phrases:**
- "Prepare an official government document"
- "Format this content as a standardized notice"
- "Create a compliant policy document"
- "Generate a formal report with proper formatting"

**Required Inputs:**
- Document content (either as text or existing file)
- Basic metadata (title, issuing authority when applicable)

**Expected Outputs:**
- Fully formatted .docx document compliant with GB/T 9704-2012
- Optional PDF version (when specified)

**Example Invocations:**
1. "Create a formal notice about the office relocation using this draft text"
2. "Format these meeting minutes as an official document with our organization's header"
3. "Prepare a standards-compliant version of this policy draft document"

## Workflow Description

### Stage 1: Document Preparation (wps-office-suite)
Processes raw content into structured document format with initial styling.

**Inputs:** 
- Unformatted document file (DOCX/TXT/MD) or content
- Formatting preset selection (e.g., "thesis")

**Processing:**
- Applies structural document formatting
- Sets preliminary styles and sections
- Ensures document integrity

**Output:** Initial structured document file passed to Stage 2

### Stage 2: Official Formatting (gongwenformat-pro)
Transforms document into full GB/T 9704-2012 compliant format.

**Inputs:**
- Structured document from Stage 1
- Official metadata (title, document number, etc.)
- Formatting preferences

**Processing:**
- Applies standard Chinese government document formatting
- Adds required header/footer elements
- Sets typographic specifications (fonts, spacing, alignment)
- Includes security classifications when specified

**Output:** Fully compliant official document passed to final quality check

### Stage 3: Final Validation (一键排版-政府公文格式)
Performs final quality assurance and standardization.

**Inputs:**
- Formatted document from Stage 2

**Processing:**
- Verifies all formatting requirements
- Standardizes filename convention
- Confirms document integrity

**Output:** Final approved document ready for distribution or further processing

## Output Format

All stages maintain consistent document handling with these standard fields:

- `document_file`: The current version of the working document
- `processing_log`: Chain of processing actions with timestamps
- `metadata`: Document properties maintained through stages

Final output includes:
- Formatted .docx file with "(排版)" filename prefix
- Processing completion timestamp
- Document properties summary

## Examples & Best Practices

**Typical Use Case:**
1. User provides draft content for an official notice
2. Workflow processes through all three stages
3. Returns fully formatted document ready for signatures

**Best Practices:**
- Provide complete metadata early for most accurate formatting
- Use standard document templates when available
- Verify final output against organizational requirements
- For batch processing, allow complete workflow per document

**Output Continuity:**
The final formatted document can be:
- Returned directly to the user
- Submitted to document management systems
- Used as input for new document workflows
```
```yaml
name: Government Document Formatting Workflow
description: Standardized processing pipeline for official Chinese government documents
version: 1.0.0
author: Enterprise Workflow Architect
```

# Government Document Formatting Workflow

## Service Overview

This integrated service transforms draft documents into standardized government-issue paperwork compliant with GB/T 9704-2012 specifications. Designed for administrative assistants, public sector workers, and corporate compliance officers, it handles the complete formatting lifecycle from initial content preparation to final official layout.

The workflow ensures:
- Consistent adherence to national document standards
- Automated application of typographical requirements
- Preservation of official document metadata
- Batch processing capability for high-volume environments

## Usage

**Trigger Phrases:**
- "Prepare an official government document"
- "Format this draft according to GB/T 9704 standards"
- "Create a compliant version of this report"
- "Generate proper document formatting"

**Required Input:**
- Draft document (DOCX/TXT/Markdown)
- Optional metadata (issuing authority, document number, confidentiality level)

**Expected Output:**
- Standard-compliant Word document
- PDF version (when requested)
- Audit-ready formatted output

**Example Invocation:**
"Please process this quarterly report into a standard government document format with urgent classification and document number 2023-028."

## Workflow Description

### Stage 1: Content Preparation (wps-office-suite)
- **Role:** Pre-processes raw document content with thesis-style formatting
- **Input:** Unstructured document file (DOCX/TXT/Markdown)
- **Output:** Intermediate formatted document
- **Hand-off:** Prepared document moves to standardization stage

The initial formatting creates consistent paragraph styles and structural elements needed for subsequent government formatting requirements.

### Stage 2: Standard Compliance (gongwenformat-pro)
- **Role:** Applies GB/T 9704-2012 official document specifications
- **Input:** Pre-formatted document from Stage 1
- **Output:** Document with proper:
  - Header/footer metadata
  - Page layout (28 characters/line, 22 lines/page)
  - Official typography (Song font, proper alignment)
- **Hand-off:** Fully formatted document moves to finalization

This stage ensures all regulatory requirements are met, including proper handling of confidential markings and document numbering.

### Stage 3: Finalization (一键排版-政府公文格式)
- **Role:** Applies final visual polish and naming conventions
- **Input:** Standard-compliant document from Stage 2
- **Output:** Officially branded document with "(排版)" prefix
- **Hand-off:** Returns to Stage 1 for new document processing

The final stage ensures consistent file naming and visual presentation for official distribution.

## Output Format

All stages exchange structured document packages containing:
- Document file (DOCX/PDF)
- Processing metadata (timestamps, version)
- Compliance markers (standard version applied)

Continuity is maintained through:
- Document UUID embedded in properties
- Processing history in custom document fields
- Version chain in footer metadata

## Best Practices

1. For batch processing, prepare all documents through Stage 1 before standardization
2. Include complete metadata (document numbers, authority info) at initial submission
3. Verify final outputs against organizational style guides
4. Use PDF output for archival purposes
5. Maintain original files separately from formatted versions

**Example Workflow:**
1. Submit draft research report
2. Receive formatted thesis-style document
3. Review and add official metadata
4. Receive GB/T-compliant final version
5. Distribute through official channels
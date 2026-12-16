```yaml
name: "Document Processing Pipeline"
description: "Automated workflow for extracting, converting, and managing document content across WPS cloud services"
version: 1.0.0
author: "Enterprise Workflow Team"
---

## Service Overview

This integrated service provides end-to-end document processing for knowledge workers who need to:
- Extract text from PDFs/images
- Convert documents between formats
- Manage content in WPS cloud storage
- Automate financial document processing

Primary users include:
- Accounting teams processing invoices
- Legal departments managing contracts
- Knowledge workers organizing research materials
- Administrative staff converting documents

## Usage

**Trigger Phrases:**
- "Process this invoice PDF and update our financial records"
- "Extract text from these scanned contracts and save to WPS"
- "Convert these meeting notes to Excel format"

**Required Inputs:**
1. Initial document (PDF/image URL or WPS file ID)
2. Authentication tokens for WPS and RedFox services

**Expected Outputs:**
- Processed document in target format
- Updated cloud document with extracted content
- Structured financial data in spreadsheet format

**Example Invocations:**
1. "Take this invoice PDF [URL], extract the amounts, and update our WPS financial tracker [FILE_ID]"
2. "Convert these scanned contracts [URL] to editable Word docs in my WPS Contracts folder"

## Workflow Description

### Stage 1: WPS Cloud Document Preparation (kdocs)
- **Role:** Retrieve or prepare target document in WPS cloud environment
- **Inputs:** Authentication token, optional file ID or base64 content
- **Outputs:** Document access URL for processing
- **Hand-off:** URL passed to text extraction service

The WPS document URL provides a standardized access point for subsequent processing stages while maintaining cloud-based version control.

### Stage 2: Content Extraction (pdf-image-text-extractor)
- **Role:** Extract structured content from PDFs/images
- **Inputs:** Document URL, API credentials
- **Outputs:** Formatted text, tables (JSON), optional Markdown
- **Hand-off:** Structured data passed to conversion service

Extracted content preserves original formatting and table structures needed for accurate conversion to spreadsheet formats.

### Stage 3: Document Conversion (wps-office-suite)
- **Role:** Transform content to required business formats
- **Inputs:** Extracted text/tables, target format specification
- **Outputs:** Processed document in target format (e.g., Excel)
- **Hand-off:** Converted file returned to WPS cloud storage

The conversion process prepares data for direct business use while maintaining compatibility with cloud storage requirements.

## Output Format

**Standard Hand-off Structure:**
```json
{
  "document_reference": "WPS_FILE_ID|URL",
  "content_type": "text/table/markdown",
  "processed_data": "Extracted content or conversion result",
  "timestamp": "ISO-8601",
  "next_action": "update|convert|archive"
}
```

**Continuity Fields:**
- `document_reference` maintains chain of custody
- `next_action` directs subsequent workflow steps
- Timestamp enables audit trails

## Examples & Best Practices

**Invoice Processing Scenario:**
1. User uploads PDF invoice to WPS
2. System extracts amounts/vendor data
3. Data populates accounting spreadsheet
4. Updated spreadsheet saved to WPS

**Best Practices:**
- Store credentials securely in environment variables
- Verify file permissions before processing
- Review extracted tables before conversion
- Use WPS version history for audit trails
```
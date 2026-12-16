```yaml
name: Document Processing Pipeline
description: A coordinated workflow for end-to-end document management, including cloud operations, version control, text extraction, and format conversion
version: 1.0
author: Enterprise Workflow Team
---

# Document Processing Pipeline

## Service Overview

This integrated service provides business users with a complete document lifecycle management solution, combining cloud document operations with local version control and format conversion capabilities. The workflow is designed for knowledge workers who need to:
- Create and edit documents in cloud storage
- Maintain versioned snapshots of important documents
- Extract text from PDFs and images
- Convert between document formats while preserving structure

Typical use cases include contract management, financial reporting, knowledge base maintenance, and document archival workflows where traceability and format flexibility are required.

## Usage

**Trigger Phrases:**
- "Process this document through our standard workflow"
- "Create a versioned copy of my contract document"
- "Extract the tables from this PDF and save to our cloud storage"
- "Convert these scanned invoices to searchable documents"

**Required Inputs:**
- Kdocs authentication token
- Source document (cloud file ID or local file path)
- RedFox API key for OCR operations
- Target directory for version snapshots

**Expected Outputs:**
- Cloud document URL
- Versioned snapshot metadata
- Extracted structured text
- Converted document in target format

**Example Invocation:**
"Take this contract PDF from our shared drive, extract all clauses as searchable text, save a versioned copy in my workspace, and upload the final version to our legal team's Kdocs folder."

## Workflow Description

1. **Cloud Document Operations (kdocs)**
   - Inputs: Authentication token, document ID or content
   - Actions: Creates/edits cloud documents, handles sharing and organization
   - Outputs: Document URL for downstream processing
   - Why: Establishes the authoritative cloud copy before local processing

2. **Version Snapshot Management (doc-snapshot)**
   - Inputs: Target directory, change description
   - Actions: Creates timestamped versions with change tracking
   - Outputs: Version metadata and operation log
   - Why: Provides audit trail and rollback capability before format conversion

3. **Text Extraction (pdf-image-text-extractor)**
   - Inputs: File URL, API credentials
   - Actions: OCR processing with structure preservation
   - Outputs: Structured text and tables in markdown format
   - Why: Prepares scanned content for editable document conversion

4. **Format Conversion (wps-office-suite)**
   - Inputs: Extracted text or tables
   - Actions: Converts between document formats (e.g., PDF to Excel)
   - Outputs: Standardized document in target format
   - Why: Produces final work product ready for cloud storage

The workflow loops back to cloud storage (kdocs) to complete the cycle, creating a continuous document improvement process where each conversion can initiate new versioned iterations.

## Output Format

All stages produce JSON-formatted payloads with these common fields:
- `document_id`: Persistent identifier for the processed item
- `stage_timestamp`: ISO 8601 timestamp of operation completion
- `operation_summary`: Human-readable activity description

Stage-specific additions:
- kdocs: Includes `cloud_url` and `permissions_summary`
- doc-snapshot: Adds `version_tree` and `change_history`
- text-extractor: Contains `text_blocks` and `table_json`
- wps-office: Provides `conversion_metrics` and `format_details`

## Examples & Best Practices

**Invoice Processing Example:**
1. Upload scanned invoice to Kdocs
2. Create "Unprocessed Invoices" snapshot version
3. Extract line items and vendor data via OCR
4. Convert to standardized Excel template
5. Upload to accounting team's Kdocs folder

**Best Practices:**
- Always create snapshots before format conversion
- Use descriptive version names (e.g., "Pre-OCR Contract v1")
- Chain conversions through markdown intermediate format when possible
- Verify cloud permissions after each upload operation
```
```yaml
---
name: "Document Processing Workflow"
description: "Coordinated document management service covering cloud operations, version control, content extraction, and office automation"
version: 1.0
author: "Enterprise Workflow Architect"
---

# Document Processing Workflow

## Service Overview

This unified workflow provides business users with an end-to-end document processing pipeline for knowledge workers, administrative staff, and content managers. The service combines cloud document operations with local version control, automated content extraction, and office suite integration for continuous document lifecycle management.

Key business value:
- Maintains document integrity through versioned snapshots
- Bridges cloud and local document ecosystems
- Automates content extraction from unstructured sources
- Provides audit trails for compliance requirements

Primary users:
- Technical writers maintaining product documentation
- Finance teams processing invoices and receipts
- Legal teams managing contract revisions
- Knowledge managers curating organizational content

## Usage

**Trigger Phrases:**
- "Process this document through our standard workflow"
- "Create a new version-controlled cloud document"
- "Extract and structure content from these scanned files"
- "Generate an office document from extracted data"

**Required Inputs:**
- Cloud service authentication tokens
- Source documents (cloud files or local uploads)
- Version descriptions for snapshot tracking

**Expected Outputs:**
- Processed documents in target formats
- Versioned snapshots with change history
- Structured content extracted from source files
- Office suite compatible output files

**Example Invocations:**
1. "Take this contract PDF, extract the clauses, and save as a version-controlled Word document in our team Kdocs"
2. "Process these scanned invoices into our accounting spreadsheet and create a new snapshot version"

## Workflow Description

### Stage 1: Cloud Document Operations (kdocs)
- **Role**: Initial document creation/retrieval in cloud environment
- **Inputs**: Authentication token, document identifiers or content
- **Outputs**: Document access links, operation status
- **Hand-off**: Prepared document for version snapshotting

Cloud operations prepare the document for processing while maintaining accessibility across the workflow. Output links provide the foundation for version control.

### Stage 2: Version Snapshotting (doc-snapshot)
- **Role**: Document state preservation with audit trail
- **Inputs**: Target directory, change description, platform context
- **Outputs**: Version metadata, operation logs
- **Hand-off**: Version-stamped document for content extraction

Snapshotting creates immutable reference points in the document lifecycle. The structured metadata enables traceability through subsequent processing stages.

### Stage 3: Content Extraction (pdf-image-text-extractor)
- **Role**: Text and data extraction from unstructured sources
- **Inputs**: Document URL, API credentials
- **Outputs**: Structured text, table data, Markdown files
- **Hand-off**: Processed content for office suite integration

Extraction transforms source material into structured formats while preserving original layout information. The output maintains fidelity for downstream formatting.

### Stage 4: Office Suite Automation (wps-office-suite)
- **Role**: Document conversion and formatting
- **Inputs**: Extracted content files
- **Outputs**: Office-format documents
- **Hand-off**: Formatted documents ready for cloud storage

Final processing ensures business-ready output while completing the workflow cycle. The generated documents feed back into cloud storage for continuous access.

## Output Format

**Standard Hand-off Structure:**
```json
{
  "document_reference": "cloud_file_id|local_path",
  "content_type": "text|table|markdown",
  "processing_timestamp": "ISO8601",
  "version_chain": ["v1", "v1.1"],
  "source_metadata": {
    "original_format": "pdf|docx|etc",
    "extraction_method": "ocr|native"
  }
}
```

**Continuity Fields:**
- `version_chain` maintains document lineage
- `processing_timestamp` enables temporal queries
- `source_metadata` preserves origin context

## Examples & Best Practices

**Typical Workflow:**
1. User uploads contract PDF to Kdocs
2. System creates initial version snapshot
3. PDF content extracted to structured text
4. Text converted to formatted Word document
5. Final document saved back to Kdocs with new version

**Optimization Tips:**
- Group similar document types in batch operations
- Use descriptive version names for important milestones
- Schedule resource-intensive extractions during off-peak
- Maintain consistent metadata across versions

**Error Handling:**
- Failed extractions automatically revert to previous version
- Cloud operations retry with exponential backoff
- Version conflicts trigger manual resolution workflows
```
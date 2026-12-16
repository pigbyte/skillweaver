```yaml
name: Document Workflow Orchestrator
description: Coordinates document creation, versioning, and text extraction as a unified business service
version: 1.0.0
author: Enterprise Workflow Team
```

# Document Lifecycle Management Service

## Service Overview

This orchestrated service provides end-to-end document management for business users working with cloud documents. The workflow combines cloud document operations, version control, and content extraction capabilities into a continuous business process suitable for:

- Legal teams managing contract revisions
- Technical writers maintaining product documentation
- Business analysts processing research materials
- Administrative staff handling form-based workflows

Key business value:
- Maintains document integrity through automated versioning
- Enables content reuse through structured extraction
- Provides audit trails for compliance requirements

## Usage

**Trigger Phrases:**
- "Create and version a new contract document"
- "Extract text from this PDF and save to our knowledge base"
- "Update the requirements document and preserve a snapshot"

**Required Inputs:**
- Kdocs authentication token
- RedFox API key (for text extraction)
- Source document reference (URL, file ID, or path)

**Expected Outputs:**
- Versioned document in cloud storage
- Structured text extraction results
- Complete audit trail of operations

**Example Invocation:**
1. "Create a new version of our service agreement from this scanned PDF"
2. "Extract the pricing tables from this vendor document and update our master price list"
3. "Save today's meeting notes as version 2.1 in our project folder"

## Workflow Description

### Stage 1: Cloud Document Operations (kdocs)
- **Role**: Primary interface for cloud document management
- **Inputs**: Authentication token, document reference, optional content
- **Outputs**: Document access URL, operation status
- **Hand-off**: Version metadata to doc-snapshot

Processes initial document creation or modification in the cloud environment. Output URLs provide the foundation for subsequent version control operations.

### Stage 2: Version Control (doc-snapshot)
- **Role**: Automated version preservation
- **Inputs**: Document location, change description
- **Outputs**: Version identifier, metadata, audit log
- **Hand-off**: Document reference to pdf-image-text-extractor

Captures document state after modifications. The version metadata enables traceability while maintaining the document's chain of custody for compliance purposes.

### Stage 3: Content Extraction (pdf-image-text-extractor)
- **Role**: Structured content recovery
- **Inputs**: Document URL, API credentials
- **Outputs**: Extracted text, tables, formatted output
- **Hand-off**: Structured content to kdocs

Transforms static documents into reusable content. The structured output feeds back into the cloud environment, creating new actionable documents.

## Output Format

All hand-offs maintain consistent metadata:
```json
{
  "document_reference": "string",
  "version_identifier": "string",
  "timestamp": "ISO8601",
  "content_type": "enum[text,table,file]",
  "extracted_content": "object"
}
```

Continuity is maintained through:
- Document reference chains
- Version identifiers
- Timestamp sequencing

## Best Practices

1. **Version Naming**: Use descriptive version names (e.g., "Contract-v1.2-2023Q4") for easier tracking
2. **Extraction Preparation**: Ensure source documents have sufficient resolution for accurate OCR
3. **Batch Processing**: Group related documents before initiating workflows to maintain context

**Example Scenario:**
1. User requests contract template update
2. System:
   - Creates new version in Kdocs
   - Snapshots previous version
   - Extracts clauses from reference PDFs
   - Returns consolidated document for review

The workflow completes when new documents are created from extracted content, ready for the next cycle of review and versioning.
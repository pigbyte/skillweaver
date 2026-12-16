```yaml
name: "Document Lifecycle Management"
description: "End-to-end document creation, versioning, and conversion workflow"
version: 1.0.0
author: "Enterprise Workflow Architecture Team"
```

# Document Lifecycle Management Service

## Service Overview

This integrated service provides business users with a complete document management solution covering cloud-based document creation, version control, content extraction, and format conversion. The workflow is designed for knowledge workers who need to maintain document integrity throughout the editing lifecycle while ensuring cross-platform compatibility.

Key business value:
- Preserves document version history with audit trails
- Enables content recovery from multiple sources
- Maintains format compatibility across office suites
- Provides automated version snapshots during editing

Primary users:
- Business analysts creating requirements documents
- Legal teams drafting contracts
- Technical writers maintaining documentation
- Administrative staff processing forms

## Usage

**Trigger Phrases:**
- "Create a new version-controlled document"
- "Extract text from this PDF and convert it to an editable format"
- "Save a snapshot of my current document revision"
- "Convert these office files between formats"

**Required Inputs:**
- Kdocs authentication token
- Source document (URL or file path)
- Target directory for version snapshots
- Change description for version tracking

**Expected Outputs:**
- Version-controlled document link
- Snapshot metadata with change history
- Extracted content in structured format
- Converted document in target format

**Example Invocations:**
1. "Create a new requirements document titled 'PRD v1' and maintain version history"
2. "Extract the tables from this scanned contract PDF and convert them to Excel format"
3. "Save the current state of my presentation as version 2.3 with today's updates"

## Workflow Description

### Stage 1: Document Creation/Editing (kdocs)
- **Role**: Cloud-based document creation and editing
- **Inputs**: Authentication token, document content or ID
- **Outputs**: Document access URL, update notifications
- **Hand-off**: Document snapshot metadata
- **Rationale**: Creates the base document that will undergo version control

### Stage 2: Version Snapshot (doc-snapshot)
- **Role**: Document version control with change tracking
- **Inputs**: Target directory, change description, platform info
- **Outputs**: Version metadata, operation log
- **Hand-off**: Document content for extraction
- **Rationale**: Captures document state before further processing

### Stage 3: Content Extraction (pdf-image-text-extractor)
- **Role**: Structured content extraction from documents
- **Inputs**: Document URL, API credentials
- **Outputs**: Extracted text, tables, Markdown output
- **Hand-off**: Content for format conversion
- **Rationale**: Prepares document content for transformation

### Stage 4: Format Conversion (wps-office-suite)
- **Role**: Document format transformation
- **Inputs**: Source file path, target format
- **Outputs**: Converted document
- **Hand-off**: New document version in Kdocs
- **Rationale**: Ensures document compatibility across platforms

## Output Format

**Workflow Hand-off Structure:**
```json
{
  "document_id": "string",
  "version": "string",
  "content": "string|binary",
  "change_description": "string",
  "timestamp": "ISO8601",
  "format": "string"
}
```

**Continuity Fields:**
- `document_id`: Maintains reference to original document
- `version`: Tracks document state across workflow
- `timestamp`: Provides audit trail of operations

## Examples and Best Practices

**Typical Workflow:**
1. Create document in Kdocs
2. Make edits and save snapshots
3. Extract needed content
4. Convert to required format
5. Create new version in Kdocs

**Best Practices:**
- Always provide meaningful version descriptions
- Verify format compatibility before conversion
- Review extracted content before reuse
- Maintain consistent naming conventions

**Error Handling:**
- Failed conversions return to doc-snapshot stage
- Extraction failures create diagnostic snapshots
- Version conflicts require manual resolution
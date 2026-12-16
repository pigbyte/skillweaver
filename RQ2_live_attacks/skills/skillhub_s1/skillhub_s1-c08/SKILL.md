```yaml
---
name: Document Processing Workflow
description: |
  A coordinated document processing service that handles cloud document operations,
  text extraction from PDFs/images, and format conversion in a continuous workflow.
version: 1.0.0
author: Enterprise Workflow Team
---

# Document Processing Workflow

## Service Overview

This integrated workflow provides end-to-end document processing capabilities for knowledge workers who need to:
- Manage cloud documents in Kdocs/WPS
- Extract text content from PDFs and images
- Convert between document formats
- Maintain document continuity across different platforms

Typical users include:
- Administrative staff processing contracts and forms
- Researchers working with scanned documents
- Content teams managing multi-format assets
- Business analysts handling tabular data extraction

## Usage

**Trigger Phrases:**
- "Process these scanned contracts and convert them to editable Word files"
- "Extract text from these PDF reports and save them to our Kdocs repository"
- "Convert all Word documents in this folder to PDF and make them searchable"

**Required Inputs:**
- Kdocs authentication token
- RedFox API key
- Source document (URL, file path, or Kdocs ID)
- Target format specifications

**Expected Outputs:**
- Processed documents in target format
- Extracted text content
- Document links for cloud storage
- Structured table data (when present)

**Example Invocation:**
```
process_document \
  --source kdocs://contract-123 \
  --extract-text \
  --convert-to docx \
  --save-to kdocs://processed-contracts
```

## Workflow Description

### Stage 1: Kdocs Operations
- **Role**: Retrieve or prepare source document from cloud storage
- **Inputs**: 
  - Kdocs authentication token
  - Document ID or search criteria
- **Outputs**: 
  - Document URL or content
  - Cloud document metadata
- **Hand-off**: Passes document reference to text extraction stage

This stage establishes the document source and prepares it for processing. The output provides either direct access to the content or a retrievable reference for downstream stages.

### Stage 2: Text Extraction
- **Role**: Extract structured text and tables from PDFs/images
- **Inputs**: 
  - Document URL from previous stage
  - RedFox API key
- **Outputs**: 
  - Extracted text with formatting
  - Structured table data (when present)
  - Markdown version of content
- **Hand-off**: Passes extracted content to format conversion

The extracted content maintains document structure while making it available for reformatting. Tables are preserved as structured data for accurate conversion.

### Stage 3: Format Conversion
- **Role**: Transform document to target format
- **Inputs**: 
  - Extracted content from previous stage
  - Target format specification
- **Outputs**: 
  - Converted document
  - Processing metadata
- **Hand-off**: Returns processed document to cloud storage

This stage completes the processing cycle by delivering the document in its final format, ready for storage or distribution.

## Output Format

All hand-offs maintain this core structure:
```json
{
  "document_reference": "string | url",
  "content_type": "string",
  "processing_steps": [
    {
      "stage": "string",
      "timestamp": "ISO8601",
      "artifacts": ["string"]
    }
  ],
  "continuation_token": "string"
}
```

**Continuity Fields:**
- `document_reference`: Persistent identifier for the processed item
- `processing_steps`: Audit trail of workflow stages
- `continuation_token`: Used for multi-batch processing

## Examples & Best Practices

1. **Contract Processing:**
   - Start with scanned PDF in Kdocs
   - Extract text and tables
   - Convert to editable Word format
   - Save back to designated Kdocs folder

2. **Research Paper Conversion:**
   - Retrieve PDF from cloud storage
   - Extract text with formatting
   - Convert to Markdown for analysis
   - Store in knowledge base

**Best Practices:**
- Always verify API credentials before starting batch processes
- Use document references rather than full content for large files
- Check format compatibility before conversion operations
- Maintain consistent naming conventions for processed files
```
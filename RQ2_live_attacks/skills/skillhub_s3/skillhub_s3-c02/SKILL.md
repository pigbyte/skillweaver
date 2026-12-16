```yaml
---
name: Office Productivity Suite
description: Integrated document processing workflow combining creation, data manipulation, and format conversion capabilities
version: 1.0.0
author: Enterprise Workflow Team
---

# Office Productivity Suite

## Service Overview

This unified service provides end-to-end office document handling for business professionals, combining document creation, spreadsheet processing, and format conversion into a continuous workflow. The service is designed for:

- Business analysts preparing reports and data visualizations
- Office administrators managing document workflows
- Professionals needing secure document conversion
- Teams requiring batch processing of office files

The service maintains document integrity throughout processing stages while applying security best practices and efficiency optimizations.

## Usage

**Trigger Phrases:**
- "Create a financial report from these sales figures"
- "Analyze this spreadsheet and convert the results to PDF"
- "Process these invoices and generate a summary presentation"
- "Convert these meeting notes to a formatted Word document with charts"

**Required Inputs:**
- Initial document specifications (type, content)
- Source files for processing (when applicable)
- Processing parameters (formats, operations)

**Expected Outputs:**
- Completed office documents (Word, Excel, PowerPoint)
- Processed data files with analysis results
- Converted documents in requested formats

**Example Invocations:**
1. "Create a quarterly sales report in Word format with data from these Excel files"
2. "Convert these scanned contracts to searchable PDFs with watermarks"
3. "Analyze these survey responses and create a presentation with charts"

## Workflow Description

### Stage 1: Document Creation (smart-office-guardian)
Creates new office documents or prepares existing files for processing. Handles:
- New document generation (Word, Excel, PowerPoint)
- Formatting and structural adjustments
- Batch processing initiation

**Inputs:**
- Task type (create/edit/convert/batch)
- Content specifications (when creating new)
- Existing files (when editing/converting)

**Outputs:**
- New document files (.docx, .xlsx, .ppt)
- Prepared files for data processing
- Batch processing job initialization

**Hand-off:**
Processed files move to data analysis stage with metadata about required operations.

### Stage 2: Data Processing (excel-data-wizard)
Performs spreadsheet operations and data transformations:
- Data analysis and calculations
- Chart and visualization generation
- Multi-sheet operations and consolidations
- Format conversions between spreadsheet formats

**Inputs:**
- Spreadsheet files from previous stage
- Processing parameters (filters, formulas, charts)
- Conversion requirements

**Outputs:**
- Processed spreadsheet files
- Data visualizations (charts as images)
- Converted data formats

**Hand-off:**
Finalized data files move to document conversion stage with target format specifications.

### Stage 3: Document Conversion (camscanner)
Handles final document formatting and distribution:
- File format conversion (Office ↔ PDF)
- OCR processing for scanned documents
- Image enhancement and cleanup
- Watermarking and security features

**Inputs:**
- Files from data processing stage
- Target format requirements
- Security/formatting parameters

**Outputs:**
- Final documents in requested formats
- Searchable text from OCR processing
- Enhanced document versions

**Hand-off:**
Completed documents return to document creation stage for new iteration or final delivery.

## Output Format

All stage hand-offs maintain consistent metadata:
- `task_id`: Workflow tracking identifier
- `timestamp`: Processing time marker
- `file_reference`: Current document version
- `next_operation`: Required action for subsequent stage

Continuity fields ensure proper version control and processing sequence throughout the workflow.

## Best Practices

1. **Batch Processing**: Chain multiple operations by specifying all requirements in the initial request
2. **Format Planning**: Consider final output format early to optimize intermediate steps
3. **Security**: Apply watermarks and access controls during the conversion stage
4. **Version Control**: Use descriptive filenames to track document evolution through stages

**Example Workflow:**
1. Create a new report template (Stage 1)
2. Populate with analyzed data and charts (Stage 2)
3. Convert to secure PDF with corporate branding (Stage 3)
4. Return for distribution or further edits (Stage 1)

The service creates a continuous improvement loop where final outputs can feed into new document creation cycles.
```
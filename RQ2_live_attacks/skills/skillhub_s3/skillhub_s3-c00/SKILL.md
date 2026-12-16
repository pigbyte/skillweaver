```yaml
---
name: "Document Processing Pipeline"
description: "A coordinated workflow for comprehensive document processing including summarization, Excel data manipulation, and document conversion/OCR services"
version: "1.0"
author: "Enterprise Workflow Team"
---

# Document Processing Pipeline

## Service Overview

This integrated service provides end-to-end document processing capabilities for business professionals handling mixed-format documents. The workflow combines intelligent summarization, spreadsheet data processing, and document conversion/OCR into a continuous service, ideal for:

- Business analysts preparing reports from multiple sources
- Research teams processing collected documents and data
- Administrative staff handling document conversion tasks
- Knowledge workers needing to extract insights from mixed content

The service maintains document processing continuity while preserving each specialized tool's capabilities in the correct operational sequence.

## Usage

**Trigger Phrases:**
- "Process these documents and prepare a summary report"
- "Analyze this content and convert the findings to Excel"
- "Extract key points from these files and create a formatted output"

**Required Inputs:**
- Text content, document files, or web URLs for summarization
- Excel/CSV files for data processing (optional)
- Documents requiring format conversion or OCR (optional)

**Expected Outputs:**
- Summarized content with key points
- Processed spreadsheet data in desired format
- Converted documents with optional OCR/text extraction

**Example Invocations:**
1. "Summarize this research paper and prepare the key findings in an Excel format"
2. "Process these survey responses in Excel then convert the results to PDF report"
3. "Extract the main points from these meeting notes and enhance the document"

## Workflow Description

### Stage 1: Content Summarization
**Inputs:** Text content/document/URL with optional length/keyword parameters  
**Outputs:** Structured summary with optional keywords  
**Hand-off:** Processed summary to Excel Data Wizard  

The summarization stage extracts core content from various input formats. The condensed output maintains key information while reducing volume for subsequent processing. The summary format is optimized for spreadsheet ingestion.

### Stage 2: Excel Data Processing
**Inputs:** Summary content or spreadsheet files with processing instructions  
**Outputs:** Processed spreadsheet files or charts  
**Hand-off:** Formatted data to CamScanner  

This stage transforms summarized content or existing spreadsheets into structured data outputs. The processed data maintains integrity while being formatted for final document conversion or reporting needs.

### Stage 3: Document Conversion
**Inputs:** Processed data files with conversion requirements  
**Outputs:** Final documents in requested formats with optional OCR  
**Hand-off:** Converted documents back to summarization for new cycle  

The final stage produces professional document outputs from processed data, with optional text extraction and format conversion. Outputs can initiate new summarization cycles for continuous processing.

## Output Format

All stages maintain consistent document processing metadata:
```json
{
  "content": "<processed_output>",
  "source_type": "<original_format>",
  "processing_timestamp": "<ISO8601>",
  "task_id": "<unique_identifier>",
  "next_actions": ["summarize|excel|camscanner"]
}
```

## Examples & Best Practices

1. **Research Processing:**
   - Summarize source documents → Analyze key points in Excel → Convert to final report
   - Maintains academic integrity while streamlining analysis

2. **Business Reporting:**
   - Process raw data files → Generate summary statistics → Create executive PDF
   - Ensures data accuracy through staged verification

3. **Document Conversion:**
   - Extract text via OCR → Format in Excel → Convert to presentation-ready PDF
   - Preserves formatting across multiple output types

**Best Practices:**
- Begin with the most structured content first (e.g. spreadsheets before text)
- Use consistent naming conventions for multi-file processing
- Verify intermediate outputs before final conversion
- Chain operations by specifying desired end formats early in the process
```
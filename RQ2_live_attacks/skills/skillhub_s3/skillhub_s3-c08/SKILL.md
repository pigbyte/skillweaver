```yaml
name: Office Document Workflow Suite
description: Integrated document processing service combining creation, conversion, and summarization capabilities
version: 1.0
author: Enterprise Workflow Architect
```

# Office Document Workflow Suite

## Service Overview

This integrated service provides end-to-end document processing for business professionals who need to create, convert, and analyze office documents while maintaining security and efficiency standards. The workflow combines three specialized capabilities into one continuous service:

1. Office document creation and editing (WPS/Office formats)
2. Document conversion and enhancement (CamScanner functionality)
3. Content summarization and analysis

The service is designed for knowledge workers who regularly handle document workflows requiring format conversion and content distillation, such as analysts preparing reports, executives compiling meeting materials, or administrators processing batch documents.

## Usage

**Trigger Phrases:**
- "Create a report and convert it to PDF with key points highlighted"
- "Process these scanned documents into formatted Word files with summaries"
- "Generate a presentation from these images and extract the main ideas"

**Required Inputs:**
- Initial document content (text/data) OR existing files to process
- Task specifications (create/edit/convert/batch process)
- Output format requirements

**Expected Outputs:**
- Processed documents in requested formats
- Content summaries and key insights
- Ready-to-use office files with proper formatting

**Example Invocation:**
"I need to create a quarterly sales report from these scanned receipts - please format it as a Word document with a one-page executive summary."

## Workflow Description

1. **Document Creation/Editing (smart-office-guardian)**
   - Receives: Task specifications and source content
   - Produces: Formatted office documents (Word, Excel, PowerPoint)
   - Hand-off: Files to conversion stage
   - Rationale: Prepares properly structured documents for subsequent processing

2. **Document Conversion (camscanner)**
   - Receives: Office documents from previous stage
   - Produces: Converted files in target formats (PDF, enhanced images, etc.)
   - Hand-off: Processed files to summarization stage
   - Rationale: Ensures content is in optimal format for analysis while maintaining quality

3. **Content Summarization (summarize)**
   - Receives: Processed documents from conversion stage
   - Produces: Key insights, executive summaries, and extracted keywords
   - Hand-off: Analysis results back to document creation stage for incorporation
   - Rationale: Distills processed content into actionable business intelligence

## Output Format

**Hand-off Structure:**
```json
{
  "document": "file_reference",
  "metadata": {
    "format": "string",
    "pages": "number",
    "processing_steps": "array",
    "timestamp": "ISO8601"
  },
  "analysis": {
    "summary": "string",
    "keywords": ["array"],
    "recommendations": "string"
  }
}
```

**Continuity Fields:**
- Timestamp for workflow tracking
- Processing steps log for audit purposes
- Format metadata for downstream compatibility

## Examples and Best Practices

1. **Batch Processing:**
   "Convert all these meeting notes to searchable PDFs and give me bullet-point summaries of each"

2. **Document Enhancement:**
   "Improve the quality of these scanned contracts and extract the key clauses"

3. **Full Workflow:**
   "Create a PowerPoint from these product images, convert it to PDF, and generate talking points"

**Best Practices:**
- Specify desired output formats early in the request
- Provide clear guidelines for summary length and focus
- For batch processing, organize files by priority before submission
- Verify format compatibility between stages (e.g., ensure OCR output matches summarization input requirements)
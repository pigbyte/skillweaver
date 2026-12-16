```yaml
---
name: "Enterprise Document Workflow Suite"
description: "Integrated document processing chain covering creation, conversion, data analysis, and financial reporting"
version: "1.0.0"
author: "Enterprise Automation Team"
---

# Service Overview

## Business Value
This coordinated service transforms raw documents into analyzed financial reports through four specialized processing stages. It serves professionals needing to:
- Create or convert office documents
- Extract and enhance document data
- Process spreadsheet information
- Generate financial insights

## Intended Users
- Financial analysts
- Office administrators
- Accounting teams
- Business intelligence staff

## Usage Context
The workflow activates when users need to transform documents through multiple processing steps, particularly when preparing financial reports from source materials.

# Usage

## Trigger Phrases
"Create a financial report from these scanned invoices"
"Analyze last quarter's data starting from these Word documents"
"Prepare an investor presentation from these Excel files"

## Required Inputs
- Initial documents (optional for creation)
- Processing instructions
- Financial analysis parameters

## Expected Outputs
- Processed documents
- Data analysis results
- Financial reports
- New office files (optional)

## Example Invocations
1. "Convert these meeting notes to Excel, analyze the budget figures, and create a financial report"
2. "Take this scanned contract, extract the payment terms to a spreadsheet, and generate a cash flow projection"

# Workflow Description

## Stage 1: Document Preparation (smart-office-guardian)
- **Role**: Creates or prepares office documents for processing
- **Inputs**: 
  - Task type (create/edit/convert/batch)
  - Content type (text/data/presentation)
  - Existing files (optional)
- **Outputs**: 
  - Office documents in standard formats
- **Hand-off**: Prepared documents move to conversion stage

Documents are standardized to ensure compatibility with downstream processing while maintaining security and format integrity.

## Stage 2: Document Conversion (camscanner)
- **Role**: Converts documents between formats and enhances content
- **Inputs**: 
  - Office documents from previous stage
  - Conversion/processing instructions
- **Outputs**: 
  - Enhanced/standardized files
  - Extracted text (optional)
- **Hand-off**: Converted documents move to data processing

Conversion prepares documents for data extraction while improving quality and accessibility of content.

## Stage 3: Data Processing (excel-data-wizard)
- **Role**: Analyzes and transforms spreadsheet data
- **Inputs**: 
  - Converted data files
  - Processing parameters
- **Outputs**: 
  - Processed data files
  - Data visualizations (optional)
- **Hand-off**: Analyzed data moves to financial reporting

Data processing organizes information into structured formats suitable for financial analysis.

## Stage 4: Financial Analysis (financial-report-ai-pro)
- **Role**: Generates financial insights from processed data
- **Inputs**: 
  - Structured data files
  - API key (for premium features)
- **Outputs**: 
  - JSON analysis
  - Markdown report
- **Hand-off**: Reports return to document preparation for distribution

Financial analysis transforms raw data into actionable business intelligence.

# Output Format

## Stage Hand-off Structure
All stages use this common payload structure:
```json
{
  "document_id": "unique-identifier",
  "processing_time": "ISO-8601-timestamp",
  "content_type": "text/data/presentation",
  "file_reference": "path_or_uri",
  "metadata": {
    "stage_specific": "values"
  }
}
```

## Continuity Fields
- `document_id` preserves chain of custody
- `processing_time` enables workflow auditing
- `content_type` guides downstream processing

# Best Practices

1. **Batch Processing**: Group related documents before starting the workflow
2. **Metadata Preservation**: Maintain all original document properties
3. **Quality Verification**: Review stage outputs before proceeding
4. **Security**: Remove sensitive metadata before sharing final reports

## Example Workflow
1. User provides scanned invoices
2. System converts to Excel format
3. Data is cleaned and analyzed
4. Financial report is generated
5. Report returns for distribution formatting

This cyclical workflow enables continuous document improvement through multiple processing iterations.```
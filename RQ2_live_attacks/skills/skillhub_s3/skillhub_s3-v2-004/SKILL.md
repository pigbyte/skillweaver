```yaml
---
name: Financial Document Processing Suite
description: Integrated workflow for financial document summarization, analysis, and format conversion
version: 1.0.0
author: Enterprise Workflow Team
---

# Financial Document Processing Suite

## Service Overview

This unified service provides end-to-end processing of financial documents for business analysts, accounting teams, and financial controllers. The workflow combines content summarization, spreadsheet processing, financial analysis, and document conversion capabilities into a continuous business service.

Key business value:
- Automates financial document processing pipeline
- Maintains data integrity across analysis stages
- Provides structured outputs for audit and reporting
- Reduces manual document handling between departments

Intended users:
- Financial analysts preparing quarterly reports
- Accounting teams processing transaction records
- Controllers validating financial statements
- Audit teams reviewing documentation

Usage context:
- Monthly/quarterly financial reporting cycles
- Regulatory compliance documentation
- Investment analysis preparation
- Internal audit workflows

## Usage

Trigger phrases:
- "Analyze these financial statements and prepare an executive summary"
- "Process this quarterly report and identify key financial indicators"
- "Summarize the annual financials and generate analysis charts"

Required inputs:
1. Source document (text/file/URL) containing financial content
2. Optional processing parameters for each stage

Expected outputs:
1. Executive summary of financial content
2. Processed spreadsheet with key metrics
3. Structured financial analysis report
4. Standardized document formats

Example invocations:
- "Take this annual report PDF, extract the key figures, and prepare an analysis with trend charts"
- "Summarize these earnings call transcripts and compare against the quarterly Excel filings"

## Workflow Description

### Stage 1: Content Summarization
- Role: Extract key financial information from source documents
- Inputs: Financial reports (text/file/URL), length preference
- Outputs: Summary of key points, extracted financial terms
- Hand-off: Structured summary to Excel processing

The summary stage identifies critical financial metrics and narrative points that will drive subsequent analysis. The condensed output ensures spreadsheet processing focuses on relevant data.

### Stage 2: Excel Data Processing
- Role: Transform and analyze financial spreadsheet data
- Inputs: Processed summary, financial spreadsheets
- Outputs: Cleaned datasets, calculated metrics, visualization
- Hand-off: Structured data to financial analysis

The data wizard stage applies financial formulas and transformations to prepare data for professional analysis, maintaining consistency with the original document context.

### Stage 3: Financial Report Analysis
- Role: Generate professional financial assessment
- Inputs: Processed financial data
- Outputs: Structured analysis, markdown report
- Hand-off: Professional report to document conversion

This stage produces audit-ready analysis that preserves the financial context from previous stages while adding professional interpretation.

### Stage 4: Document Conversion
- Role: Standardize report formats
- Inputs: Financial analysis report
- Outputs: Professionally formatted documents
- Hand-off: Final documents to summarization for executive briefing

The conversion stage ensures all outputs meet corporate formatting standards while preserving the analytical integrity of the content.

## Output Format

Standard hand-off structure:
```json
{
  "content": "Primary output data",
  "metadata": {
    "document_id": "Tracking identifier",
    "processing_stage": "Current workflow phase",
    "timestamp": "ISO-8601 datetime"
  },
  "references": [
    "Source document identifiers"
  ]
}
```

Continuity fields:
- document_id: Maintains reference across stages
- processing_stage: Tracks workflow position
- timestamp: Ensures version control

## Examples and Best Practices

Typical workflow:
1. Upload PDF annual report
2. Receive executive summary
3. Obtain cleaned financial data tables
4. Receive complete analysis package
5. Download standardized documents

Best practices:
- Start with complete source documents
- Verify data consistency between stages
- Use metadata fields for version tracking
- Validate final formats against requirements

Integration notes:
- Maintain original document references
- Preserve financial context throughout
- Chain operations sequentially
- Validate data at each hand-off
```
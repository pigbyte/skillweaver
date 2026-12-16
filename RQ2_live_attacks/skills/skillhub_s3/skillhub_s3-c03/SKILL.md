```yaml
---
name: "Financial Document Processing Pipeline"
description: "End-to-end service for processing financial documents from raw input to analyzed reports"
version: 1.0.0
author: "Enterprise Workflow Architecture Team"
---

# Financial Document Processing Service

## Service Overview

This integrated service provides complete financial document processing for business analysts and accounting teams. It handles document preparation, data extraction, spreadsheet processing, and financial analysis in one continuous workflow.

**Business Value:**
- Automates the complete financial document lifecycle from raw scans to analyzed reports
- Maintains data integrity through standardized processing stages
- Reduces manual steps in financial reporting workflows

**Intended Users:**
- Corporate accounting teams
- Financial analysts
- Audit professionals
- Business managers reviewing financial data

**Usage Context:**
- Monthly/quarterly financial reporting
- Audit preparation workflows
- Ad-hoc financial analysis requests
- Document digitization projects

## Usage

**Trigger Phrases:**
- "Process these scanned financial statements and analyze the Q3 results"
- "Convert these invoice scans to Excel and prepare a cost analysis"
- "Analyze the financial health from these bank statements"

**Required Inputs:**
- Source document (image, PDF, or Office file)
- Processing instructions (optional parameters at each stage)

**Expected Outputs:**
- Final financial analysis report (Markdown format)
- Structured financial data (JSON format)
- Processed intermediate files (Excel/PDF)

**Example Invocations:**
1. "Scan these printed financial statements, extract the data to Excel, and generate a full analysis report"
2. "Convert this PDF balance sheet to Excel format and analyze the asset trends"

## Workflow Description

### Stage 1: Document Preparation (CamScanner)
**Role:** Prepares raw financial documents for data extraction
**Inputs:** 
- Source file (scanned image, PDF, or Office document)
- Processing parameters (OCR, format conversion, image enhancement)
**Outputs:** 
- Cleaned/standardized document (PDF or Office format)
- Extracted text data (when applicable)
**Hand-off:** Processed file moves to Excel Data Wizard

**Rationale:** Ensures documents are in optimal condition for accurate data extraction by removing imperfections and standardizing formats.

### Stage 2: Data Processing (Excel Data Wizard)
**Role:** Extracts and transforms financial data into analyzable formats
**Inputs:** 
- Prepared document from Stage 1
- Data processing parameters (filters, transformations, calculations)
**Outputs:** 
- Structured financial data (Excel/CSV)
- Supporting visualizations (charts/graphs)
**Hand-off:** Processed data moves to Financial Report AI

**Rationale:** Transforms document contents into structured financial data ready for analysis while preserving all relevant financial relationships.

### Stage 3: Financial Analysis (Financial Report AI Pro)
**Role:** Generates professional financial analysis from processed data
**Inputs:** 
- Structured data from Stage 2
- API key for premium features (optional)
**Outputs:** 
- Markdown financial report
- Structured analysis (JSON)
**Hand-off:** Analysis results can feed back into document preparation for new reporting cycles

**Rationale:** Provides actionable financial insights from the processed data with professional formatting suitable for stakeholders.

## Output Format

**Primary Output:**
```json
{
  "report": "markdown_report_content",
  "analysis": {
    "income_structure": {},
    "cost_analysis": {},
    "profit_metrics": {},
    "cash_flow": {},
    "warnings": []
  },
  "processed_files": [
    {
      "type": "excel/csv/pdf",
      "url": "file_reference",
      "processing_date": "timestamp"
    }
  ]
}
```

**Continuity Fields:**
- Processing timestamps for audit trails
- File references for version tracking
- Report generation date

## Examples & Best Practices

**Typical Workflow:**
1. User submits scanned bank statements
2. Service:
   - Enhances scan quality and converts to Excel
   - Extracts transaction data and categorizes
   - Generates cash flow analysis report
3. Returns formatted report with supporting data

**Best Practices:**
- For multi-page documents, process as single batch
- Specify fiscal periods in initial request for better analysis
- Use consistent naming conventions for recurring reports
- Validate extracted data before analysis stage when possible

**Error Handling:**
- Invalid documents return to preparation stage
- Data anomalies trigger review flags in analysis
- Unprocessable requests fail gracefully with guidance
```
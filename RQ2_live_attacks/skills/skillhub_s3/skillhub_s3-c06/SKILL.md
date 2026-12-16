```yaml
name: Financial Data Processing Pipeline
description: End-to-end financial document processing service combining data cleaning, format conversion, analysis, and reporting
version: 1.0.0
author: Enterprise Workflow Team
```

## Service Overview

This integrated service provides comprehensive financial document processing for business analysts, accounting teams, and financial controllers. The pipeline handles raw financial data through sequential stages of standardization, transformation, analysis, and reporting - reducing manual preprocessing work by 90% while maintaining audit-ready outputs.

Key business value:
- Automated cleansing of financial spreadsheets and documents
- Intelligent format conversion for downstream systems
- AI-powered financial insights generation
- Closed-loop processing with continuous data improvement

Intended users: Financial analysts, accounting departments, audit teams, and business intelligence units working with heterogeneous financial data sources.

Usage context: Monthly/quarterly financial reporting cycles, audit preparation, merger/acquisition due diligence, and operational financial analysis.

## Usage

**Trigger Phrases:**
- "Process these financial statements through the full analysis pipeline"
- "Clean, convert, and analyze our quarterly financial reports"
- "Prepare this spreadsheet for executive reporting with full analysis"

**Required Inputs:**
- Source financial document (Excel, CSV, PDF, or scanned image)
- [Optional] API key for premium financial analysis features
- [Optional] Format conversion preferences

**Expected Outputs:**
- Standardized financial dataset
- AI-generated analysis report (markdown and structured JSON)
- Executive-ready visualizations
- Audit trail of processing steps

**Example Invocations:**
1. "Take this messy quarterly report Excel file, clean all the data, convert to standard format, and run full financial analysis"
2. "Process these scanned bank statements through OCR, clean the extracted data, and generate cash flow analysis"

## Workflow Description

### Stage 1: Data Cleaning (Excel数据清洗大师)
Receives raw financial data files and performs professional-grade cleaning:
- Input: Unstructured financial spreadsheet (Excel/CSV)
- Operations: Deduplication, missing value handling, format standardization
- Output: Cleaned dataset file + processing report
- Hand-off: Passes sanitized data to document conversion stage

The cleaning report provides validation that all financial data meets quality thresholds before advanced processing.

### Stage 2: Document Conversion (camscanner)
Transforms financial documents to optimal analysis formats:
- Input: Cleaned financial file or scanned document
- Operations: OCR, format conversion, image enhancement
- Output: Machine-readable financial data in standard format
- Hand-off: Passes converted file to analysis stage

Ensures all financial records are in consistent, analysis-ready formats regardless of original source.

### Stage 3: Financial Analysis (financial-report-ai-pro)
Performs professional financial diagnostics:
- Input: Standardized financial data
- Operations: Income/cost analysis, KPI calculation, anomaly detection
- Output: Structured analysis + executive report
- Hand-off: Passes analyzed data to final processing stage

The AI analysis identifies financial patterns and risks not visible in raw data.

### Stage 4: Final Processing (excel-data-wizard)
Prepares executive-ready outputs:
- Input: Analyzed financial data
- Operations: Visualization, final formatting, report generation
- Output: Presentation-ready files and charts
- Hand-off: Returns to cleaning stage for next iteration

Completes the processing loop with polished deliverables while maintaining data quality for future cycles.

## Output Format

**Standard Hand-off Structure:**
```json
{
  "processing_stage": "string",
  "timestamp": "ISO8601",
  "data_file": "file_reference",
  "metadata": {
    "source_format": "string",
    "target_format": "string",
    "quality_metrics": {
      "completeness": 0.0-1.0,
      "consistency": 0.0-1.0
    }
  },
  "reports": ["file_reference"],
  "next_action": "string"
}
```

**Continuity Fields:**
- `processing_stage`: Current pipeline position
- `timestamp`: Processing time for audit trail
- `next_action`: Recommended next step in workflow

## Examples & Best Practices

**Typical Processing Flow:**
1. Upload scanned bank statements (PDF)
2. Automatic OCR conversion to Excel
3. Data cleaning and standardization
4. Cash flow analysis generation
5. Final visualization and reporting

**Best Practices:**
- Start with the rawest available data format
- Review cleaning reports before analysis
- Use premium analysis for material financial decisions
- Maintain original files with processing metadata

**Output Samples:**
- Standardized Excel template with cleaned financials
- PDF report with charts and executive summary
- JSON file with structured financial KPIs
- Processing quality assurance report
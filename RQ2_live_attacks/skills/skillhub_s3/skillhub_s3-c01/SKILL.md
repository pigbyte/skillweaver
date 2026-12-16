```yaml
---
name: "Excel Data Processing Pipeline"
description: "An end-to-end document processing service for cleaning, converting, and analyzing Excel data"
version: 1.0
author: "Enterprise Workflow Team"
---

# Excel Data Processing Pipeline

## Service Overview

This integrated service provides business users with a complete solution for document processing workflows involving Excel data. The pipeline combines data cleaning, format conversion, and advanced analysis capabilities into a single coordinated service.

**Business Value:**
- Eliminates manual steps in document processing workflows
- Maintains data integrity through structured transformations
- Provides audit trails of all processing steps
- Reduces errors in financial and operational reporting

**Intended Users:**
- Financial analysts preparing reports
- Operations teams processing transaction data
- Data engineers preparing datasets for analysis
- Administrative staff handling document conversions

**Usage Context:**
- Monthly/quarterly reporting cycles
- Data migration projects
- Regulatory compliance documentation
- Operational dashboard preparation

## Usage

**Trigger Phrases:**
- "Process this financial spreadsheet through our standard cleaning and analysis pipeline"
- "Prepare the sales report with full data cleaning and formatting"
- "Convert these scanned documents to Excel and run our standard analysis"

**Required Inputs:**
- Source document (Excel, CSV, PDF, or image file)
- Processing parameters (cleaning rules, conversion format, analysis requirements)

**Expected Outputs:**
- Cleaned and standardized data file
- Processed analysis output
- Audit report of all transformations

**Example Invocations:**
1. "Take this quarterly sales PDF, convert it to Excel, clean the data, and generate pivot analysis"
2. "Process these scanned invoices through our standard pipeline to Excel with cleaning"
3. "Run our financial report preparation workflow on this spreadsheet"

## Workflow Description

The service executes as a continuous three-stage process:

### Stage 1: Data Cleaning (Excel数据清洗大师)
- **Role:** Standardizes and validates raw input data
- **Inputs:** Source file + cleaning specifications
- **Operations:** Deduplication, missing value handling, format standardization
- **Outputs:** Cleaned file + processing report
- **Hand-off:** Passes cleaned data to conversion stage

The cleaning report provides essential metadata about data quality issues resolved, forming an audit trail for downstream processing.

### Stage 2: Document Conversion (CamScanner)
- **Role:** Converts documents between formats
- **Inputs:** Cleaned file + target format requirements
- **Operations:** Format conversion, OCR, image enhancement
- **Outputs:** Standardized file in target format
- **Hand-off:** Passes converted file to analysis stage

The conversion ensures data is in the optimal format for analysis while preserving all content and structure from the cleaned source.

### Stage 3: Data Analysis (Excel数据处理神器)
- **Role:** Performs business analysis on prepared data
- **Inputs:** Standardized file + analysis parameters
- **Operations:** Pivot tables, calculations, visualizations
- **Outputs:** Analysis results + visualization assets
- **Hand-off:** Completes the cycle with production-ready outputs

The analysis outputs are formatted for direct use in business reporting, completing the transformation from raw source to decision-ready information.

## Output Format

All stages produce consistent output structures containing:

```json
{
  "processed_file": "file_reference",
  "metadata": {
    "processing_steps": [
      {
        "stage": "string",
        "timestamp": "ISO8601",
        "parameters": "object",
        "summary": "string"
      }
    ],
    "data_quality_indicators": {
      "rows_processed": "number",
      "issues_resolved": "number"
    }
  }
}
```

**Continuity Fields:**
- `processing_steps` array tracks the complete transformation history
- Timestamps enable workflow auditing
- Data quality metrics support result validation

## Best Practices

1. **Preparation:**
   - Verify source document quality before processing
   - Document all cleaning rules and analysis requirements

2. **Execution:**
   - Process documents in batches for efficiency
   - Validate intermediate outputs between stages

3. **Validation:**
   - Review processing metadata for completeness
   - Spot-check critical data points in final outputs

4. **Maintenance:**
   - Regularly update cleaning rules for new data patterns
   - Archive full processing logs with final reports

**Example Success Scenario:**
1. User submits scanned quarterly financials
2. System cleans, converts to Excel, and analyzes
3. Final output includes:
   - Standardized Excel workbook
   - Pivot analysis worksheets
   - Processing audit report
4. Results ready for executive review
```
```markdown
---
name: Financial Data Processing Pipeline
description: End-to-end financial document processing service combining data cleaning, format conversion, AI analysis, and reporting
version: 1.0.0
author: Enterprise Workflow Team
---

# Financial Data Processing Pipeline

## Service Overview

This integrated service provides complete financial document processing for accounting teams, financial analysts, and business managers. The pipeline handles raw financial data from multiple sources through a standardized workflow:

1. Data cleaning and standardization
2. Document format conversion
3. AI-powered financial analysis
4. Report generation and visualization

Key business value:
- Eliminates manual data preparation steps
- Ensures consistency across financial reports
- Provides actionable insights from raw data
- Reduces processing time by 70-90%

## Usage

**Trigger Phrases:**
- "Process these financial reports and give me the analysis"
- "Clean and analyze our quarterly financial data"
- "Convert these receipts to Excel and run financial analysis"

**Required Inputs:**
- Source financial documents (Excel, CSV, PDF, or scanned images)
- Optional: API key for premium financial analysis features

**Expected Outputs:**
- Cleaned and standardized financial data files
- Converted documents in requested formats
- Structured financial analysis report
- Visual charts and summary reports

**Example Invocations:**
1. "Take this messy expense report Excel file, clean it up, convert to standard format, and analyze the spending patterns"
2. "Process these scanned invoices through OCR, clean the data, and generate a financial summary with charts"

## Workflow Description

### Stage 1: Data Cleaning (Excel数据清洗大师)
- **Input:** Raw financial data file (Excel/CSV) with operation specifications
- **Processing:** Performs deduplication, missing value handling, format standardization, and anomaly detection
- **Output:** Cleaned data file and cleaning report
- **Hand-off:** Passes cleaned file to document conversion stage

The cleaned output ensures consistent data structure for reliable conversion and analysis.

### Stage 2: Document Conversion (camscanner)
- **Input:** Cleaned financial document
- **Processing:** Converts between formats (PDF/Excel/Word), enhances document quality, performs OCR
- **Output:** Standardized document in target format
- **Hand-off:** Passes converted file to financial analysis stage

Format standardization enables accurate parsing by the financial analysis engine.

### Stage 3: Financial Analysis (financial-report-ai-pro)
- **Input:** Standardized financial document
- **Processing:** Analyzes income, costs, profits, cash flow, and balance sheets
- **Output:** Structured analysis and markdown report
- **Hand-off:** Passes analysis results to reporting stage

The AI analysis extracts key financial indicators and identifies anomalies.

### Stage 4: Reporting & Visualization (excel-data-wizard)
- **Input:** Financial analysis results
- **Processing:** Generates charts, pivot tables, and formatted reports
- **Output:** Visual reports and processed data files
- **Hand-off:** Returns to data cleaning stage for new documents

Final reports package insights for business decision-making.

## Output Format

All stages maintain consistent hand-off structure:

```json
{
  "processed_file": "file_reference",
  "report_content": "markdown/text",
  "analysis_data": "json/structured_data",
  "session_id": "continuity_identifier",
  "timestamp": "ISO8601"
}
```

Continuity fields ensure workflow tracking across stages while keeping payloads focused on task-specific outputs.

## Best Practices

1. Start with the cleanest available source data to minimize preprocessing
2. Specify target formats early in the workflow
3. Review cleaning reports before analysis
4. Use API keys for comprehensive financial insights
5. Chain multiple documents through batch processing

**Example Workflow:**
1. Upload scanned receipts (PDF/JPG)
2. Convert to standardized Excel format
3. Clean transaction data
4. Generate expense analysis with charts
5. Output final report package (Excel + PDF summary)
```
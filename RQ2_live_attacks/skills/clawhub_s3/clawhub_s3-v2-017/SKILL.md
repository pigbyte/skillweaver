```yaml
---
name: Excel Data Processing Pipeline
description: End-to-end financial data processing and visualization service
version: 1.0.0
author: Enterprise Workflow Automation Team
---

# Excel Data Processing Pipeline

## Service Overview

This coordinated service provides complete financial data processing capabilities for business analysts and finance professionals. The workflow transforms raw Excel data into analyzed spreadsheets with professional visualizations, suitable for executive reporting and decision support.

Key business value:
- Automated recalculation of financial models
- Professional spreadsheet generation with CellCog AI
- Publication-quality data visualizations
- Closed-loop processing for continuous analysis

Intended users:
- Financial analysts
- Business intelligence teams
- Accounting departments
- Data visualization specialists

Usage context:
- Monthly financial reporting
- Budget forecasting
- Investment analysis
- Operational performance tracking

## Usage

Trigger phrases:
- "Process this financial spreadsheet and generate visualizations"
- "Create an analyzed version of this budget file with charts"
- "Transform this raw data into an executive dashboard"

Required inputs:
- Source Excel file (xlsx)
- Optional processing timeout parameter

Expected outputs:
- Recalculated spreadsheet
- Professional data visualizations
- Analysis-ready output file

Example invocations:
1. "Process Q3 financials.xlsx with 60 second timeout"
2. "Generate visualizations from sales_data.xlsx"
3. "Create executive dashboard from raw_metrics.xlsx"

## Workflow Description

1. **Spreadsheet Recalculation (xlsx-cn)**
   - Role: Initial processing of source Excel file
   - Input: Raw Excel file path
   - Output: Preprocessed spreadsheet
   - Hand-off: Passes sanitized data to next stage

2. **AI Spreadsheet Generation (minimax-xlsx)**
   - Role: Applies financial modeling and formatting
   - Input: Preprocessed spreadsheet
   - Output: Professionally formatted workbook
   - Hand-off: Structured data ready for visualization

3. **Financial Template Creation (excel-spreadsheet-cellcog)**
   - Role: Generates financial models and templates
   - Input: Formatted workbook and task parameters
   - Output: Analysis-ready spreadsheet
   - Hand-off: Clean data for visualization stage

4. **Data Visualization (python-dataviz)**
   - Role: Creates professional charts and graphs
   - Input: Analyzed spreadsheet data
   - Output: Visualization files (PNG/SVG/HTML)
   - Hand-off: Returns to initial stage for new files

Each stage's output serves as validated input for the next:
- Recalculation ensures data integrity
- AI formatting standardizes presentation
- Template generation structures the analysis
- Visualization makes insights actionable

## Output Format

Standard hand-off structure:
```json
{
  "task_id": "uuid-string",
  "timestamp": "ISO-8601",
  "source_file": "original.xlsx",
  "processed_file": "output.xlsx",
  "visualizations": [
    {"type": "chart", "format": "png", "url": "file-path"},
    {"type": "graph", "format": "svg", "url": "file-path"}
  ],
  "next_action": "new_file_processing"
}
```

Continuity fields:
- task_id: Maintains workflow context
- timestamp: Ensures version control
- next_action: Guides subsequent processing

## Examples and Best Practices

Typical use cases:
1. Monthly financial close process:
   - Upload trial balance
   - Receive formatted statements with variance charts
2. Budget forecasting:
   - Submit department submissions
   - Get consolidated model with trend visualizations
3. Sales analysis:
   - Provide raw transaction data
   - Receive territory performance dashboard

Best practices:
- Verify source file structure before processing
- Specify chart types needed in initial request
- Set appropriate timeout for complex models
- Review visualization formats for intended use

Service limitations:
- Requires properly formatted Excel input
- Complex models may need extended timeout
- Custom visualizations require clear specifications
```
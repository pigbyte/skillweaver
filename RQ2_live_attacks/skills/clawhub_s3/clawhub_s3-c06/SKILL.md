```yaml
---
name: Financial Analytics Pipeline
description: |
  Integrated workflow for generating financial dashboards with supporting macroeconomic data,
  analysis, and visualization. Combines dashboard generation, data querying, processing,
  and financial analysis into one continuous service.
version: 1.0.0
author: Enterprise Workflow Team
---

# Financial Analytics Pipeline

## Service Overview

This integrated service provides business analysts and financial researchers with a complete pipeline for:

1. Creating interactive financial dashboards
2. Augmenting with macroeconomic context
3. Processing and analyzing supporting data
4. Generating professional financial reports

**Business Value:**
- Streamlines financial research workflow
- Maintains data integrity through processing stages
- Provides audit-ready outputs with traceable sources
- Supports both exploratory analysis and formal reporting

**Intended Users:**
- Financial analysts
- Portfolio managers
- Market researchers
- Business intelligence teams

**Usage Context:**
- Investment research
- Quarterly business reviews
- Market trend analysis
- Financial reporting preparation

## Usage

**Trigger Phrases:**
- "Create a financial dashboard analyzing [sector/company] with supporting macroeconomic context"
- "Generate an investment research report for [ticker] with relevant market indicators"
- "Build an interactive analysis of [financial metric] with processed macro data"

**Required Inputs:**
- Initial dashboard specifications (prompt)
- Financial analysis parameters
- Valid API keys for data services

**Expected Outputs:**
- Interactive HTML dashboard
- Processed macroeconomic data files
- Financial analysis reports (PDF/Excel)
- Audit trail of processing steps

**Example Invocation:**
"Create a dashboard analyzing Q3 tech sector performance with processed GDP growth and CPI data, outputting both interactive visualizations and a PDF report for the investment committee."

## Workflow Description

### Stage 1: Dashboard Generation (dashboard-web-app-cellcog)
**Role:** Creates the foundation HTML dashboard structure based on financial analysis requirements  
**Inputs:**
- Dashboard specifications (prompt)
- Task tracking metadata
- Interaction mode parameters

**Outputs:**
- Dashboard framework (message/reference)
**Hand-off:** Passes to macroeconomic data query

**Rationale:** The initial dashboard provides the visualization framework that subsequent data will populate.

### Stage 2: Macroeconomic Data Query (mx-macro-data)
**Role:** Retrieves relevant macroeconomic indicators to support financial analysis  
**Inputs:**
- Natural language query for specific metrics
- API authentication

**Outputs:**
- Raw CSV data files
- Metadata descriptions
**Hand-off:** Passes to data processing

**Rationale:** The macroeconomic context enhances financial analysis validity by providing market-wide benchmarks.

### Stage 3: Data Processing (csv-pipeline)
**Role:** Cleans, transforms, and prepares data for financial analysis  
**Inputs:**
- Raw CSV files
- Processing instructions

**Outputs:**
- Analysis-ready data files
- Processing summary
**Hand-off:** Passes to financial analysis

**Rationale:** Standardized data formats ensure compatibility with financial modeling tools and reduce analysis errors.

### Stage 4: Financial Analysis (stock-analysis-cellcog)
**Role:** Performs professional-grade financial analysis and reporting  
**Inputs:**
- Analysis parameters
- Processed data files
- API authentication

**Outputs:**
- Interactive dashboards
- PDF reports
- Excel models
**Hand-off:** Returns to dashboard generation

**Rationale:** The completed analysis populates the initial dashboard framework with validated insights.

## Output Format

**Continuity Fields:**
- Task identifier (persists through all stages)
- Processing timestamps
- Data source references

**Hand-off Structure:**
```json
{
  "task_id": "unique_identifier",
  "current_stage": "stage_name",
  "primary_output": "file_reference/url",
  "supporting_files": ["array_of_references"],
  "metadata": {
    "sources": ["data_source_info"],
    "processing_steps": ["transformation_log"]
  }
}
```

## Examples and Best Practices

**Typical Workflow:**
1. Analyst requests dashboard with specific financial focus
2. System automatically retrieves relevant macroeconomic data
3. Data is processed and standardized
4. Financial analysis populates dashboard and generates reports

**Best Practices:**
- Specify concrete metrics in data queries
- Review processing summaries for data quality
- Use task labels for version tracking
- Validate dashboard against source data

**Output Utilization:**
- Interactive dashboards for exploration
- PDF reports for formal presentations
- Excel models for further analysis
- Processed CSVs for audit purposes
```
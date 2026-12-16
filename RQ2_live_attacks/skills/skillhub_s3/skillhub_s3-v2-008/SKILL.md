```yaml
---
name: Financial Data Analysis Pipeline
description: End-to-end financial data processing service combining Excel cleaning, report analysis, SQL optimization, and data transformation
version: 1.0.0
author: Enterprise Workflow Team
---

# Financial Data Analysis Pipeline

## Service Overview

This unified service provides business analysts, financial teams, and operations staff with a complete workflow for financial data processing - from raw data cleaning to executive-ready analysis. The pipeline combines four specialized skills into one continuous service:

1. **Data Preparation**: Cleanse and standardize raw financial data
2. **Report Analysis**: Extract business insights from financial statements
3. **Query Optimization**: Enhance data access through SQL tuning
4. **Data Transformation**: Prepare final outputs for stakeholders

**Business Value**: Reduces manual data processing time by 90% while ensuring consistent quality across financial reporting workflows. Enables teams to focus on analysis rather than data wrangling.

**Intended Users**: 
- Financial analysts preparing quarterly reports
- Operations teams processing transaction data
- Business intelligence specialists
- Accounting departments

**Usage Context**: Monthly/quarterly financial reporting cycles, ad-hoc analysis requests, audit preparation, and operational data review processes.

## Usage

**Trigger Phrases**:
- "Process our financial data from raw files to final reports"
- "Clean, analyze, and optimize our quarterly financial dataset"
- "Prepare executive-ready analysis from transaction records"

**Required Inputs**:
1. Initial Excel/CSV file containing financial data
2. Data cleaning specifications (operations and formats)
3. Optional: API key for premium financial analysis features
4. Optional: SQL dialect for database optimization

**Expected Outputs**:
1. Cleaned and standardized financial data file
2. Markdown report with financial analysis
3. Optimized SQL queries for data access
4. Final processed data file with visualizations

**Example Invocation**:
"Process our Q3 sales transactions Excel file - remove duplicates, standardize date formats, analyze profit margins, optimize our PostgreSQL queries, and generate final charts."

## Workflow Description

### Stage 1: Excel Data Cleaning
**Role**: Prepares raw financial data for analysis by handling common quality issues  
**Inputs**: 
- Source Excel/CSV file
- Cleaning operations (deduplication, formatting, etc.)
**Outputs**: 
- Cleaned data file
- Cleaning process report  
**Hand-off**: Passes standardized data to financial analysis stage

The cleaning report provides audit documentation and helps financial analysts understand any data transformations applied before their review.

### Stage 2: Financial Report Analysis
**Role**: Extracts business insights from standardized financial data  
**Inputs**: 
- Cleaned data file
- Optional API key for advanced features  
**Outputs**: 
- Structured financial analysis (JSON)
- Markdown executive report  
**Hand-off**: Provides analyzed data to SQL optimization stage

The analysis results feed directly into database optimization decisions, ensuring queries align with the actual financial data patterns.

### Stage 3: SQL Optimization
**Role**: Improves data access efficiency for reporting systems  
**Inputs**: 
- Financial analysis results
- SQL dialect specification  
**Outputs**: 
- Optimized SQL queries
- Index recommendations
- Execution plans  
**Hand-off**: Delivers performance insights to final data processing stage

The optimization outputs ensure the final data transformation stage can efficiently process large financial datasets.

### Stage 4: Data Transformation
**Role**: Produces stakeholder-ready outputs  
**Inputs**: 
- Analyzed financial data
- Visualization requirements  
**Outputs**: 
- Final processed file (multiple formats)
- Optional chart images  
**Hand-off**: Completes the cycle by providing clean data that could initiate a new analysis request

The final outputs maintain continuity through consistent file naming conventions and metadata for version tracking.

## Output Format

**Standard Hand-off Structure**:
```json
{
  "data_file": "processed_data.xlsx",
  "analysis_summary": "markdown_text",
  "technical_artifacts": {
    "cleaning_report": "markdown_text",
    "sql_optimizations": ["query1", "query2"],
    "visualizations": ["chart1.png"]
  },
  "metadata": {
    "processing_date": "ISO8601_timestamp",
    "data_version": "1.0",
    "initiating_user": "email@domain.com"
  }
}
```

**Continuity Fields**:
- `processing_date`: Ensures temporal consistency across pipeline stages
- `data_version`: Tracks iterations of the same dataset
- `initiating_user`: Maintains audit trail

## Examples & Best Practices

**Typical Workflow**:
1. Upload raw financial statements
2. Specify cleaning operations (e.g., "Standardize all date columns to YYYY-MM-DD")
3. Review automated financial analysis
4. Receive optimized SQL for your data warehouse
5. Download final charts and processed files

**Best Practices**:
- Start with small test files to verify cleaning operations
- Document all cleaning parameters for audit purposes
- Use consistent naming conventions for output files
- Schedule pipeline runs during off-peak hours for large datasets
- Review SQL optimizations before production deployment

**Version Control**: 
The pipeline maintains processing metadata to support:
- Reproduction of previous analyses
- Comparison between reporting periods
- Audit compliance requirements
```
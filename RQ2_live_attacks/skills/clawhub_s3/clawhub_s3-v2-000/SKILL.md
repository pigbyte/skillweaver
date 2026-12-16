```markdown
---
name: Social Sentiment Analytics Pipeline
description: End-to-end brand monitoring service combining sentiment analysis, dashboard visualization, spreadsheet reporting, and data processing
version: 1.0
author: Enterprise Workflow Architecture Team
---

## Service Overview

This integrated analytics pipeline provides brand managers and market researchers with continuous social media monitoring capabilities. The service:

1. Collects and analyzes public sentiment across major social platforms
2. Generates interactive dashboards for real-time monitoring
3. Produces formatted spreadsheet reports
4. Enables advanced SQL analysis of processed data

**Intended Users**: Brand managers, market researchers, PR teams  
**Usage Context**: Ongoing brand health monitoring, campaign performance tracking, crisis detection

## Usage

**Trigger Phrases**:
- "Analyze social sentiment for [brand] and prepare executive reports"
- "Monitor brand perception trends for [product] with dashboard updates"
- "Generate weekly sentiment report for [company] with data exports"

**Required Inputs**:
- Brand/product name or search query
- Date range for analysis
- Optional: Custom filters for dashboard generation

**Expected Outputs**:
- Sentiment analysis dashboard (HTML)
- Formatted Excel report
- Processed data files for further analysis

**Example Invocation**:
"Create a sentiment dashboard for Acme Corp from 2023-01-01 to 2023-03-31 with viral post highlights and export the processed data to Parquet format."

## Workflow Description

### Stage 1: Social Sentiment Analysis
**Role**: Initial data collection and sentiment scoring  
**Inputs**: Brand query, date range  
**Outputs**: Sentiment classifications, viral posts, engagement metrics  
**Hand-off**: Processed data to dashboard generator  
**Rationale**: Raw sentiment data requires visualization for operational monitoring. The dashboard provides real-time visibility into brand perception trends.

### Stage 2: Dashboard Generation
**Role**: Interactive visualization of sentiment trends  
**Inputs**: Sentiment analysis results (JSON)  
**Outputs**: HTML dashboard with filters and KPIs  
**Hand-off**: Dashboard configuration to spreadsheet generator  
**Rationale**: Dashboard insights need to be packaged into executive reports. The spreadsheet stage formats key metrics for distribution.

### Stage 3: Spreadsheet Reporting
**Role**: Formatted business reporting  
**Inputs**: Dashboard configuration and metrics  
**Outputs**: XLSX file with pivot tables and charts  
**Hand-off**: Structured data to SQL processor  
**Rationale**: Processed data requires normalization for analytical use. The SQL stage enables advanced queries and transformations.

### Stage 4: Data Processing
**Role**: Analytical dataset preparation  
**Inputs**: Formatted spreadsheet data  
**Outputs**: Queryable database tables or converted files  
**Hand-off**: Processed data back to sentiment analysis for continuous monitoring  
**Rationale**: Cleaned datasets feed back into the monitoring cycle for trend analysis.

## Output Format

**Hand-off Structure**:
```json
{
  "task_id": "uuid-generated-identifier",
  "timestamp": "ISO-8601",
  "content": {
    "analysis_period": {"start": "YYYY-MM-DD", "end": "YYYY-MM-DD"},
    "brand_query": "string",
    "data_payload": "variant (JSON/HTML/XLSX/file)",
    "processing_instructions": "string (optional)"
  }
}
```

**Continuity Fields**:
- `task_id`: Maintains workflow context across stages
- `timestamp`: Ensures temporal consistency in monitoring cycles
- `analysis_period`: Preserves date context through transformations

## Examples & Best Practices

**Typical Use Case**:
1. Marketing team monitors new product launch sentiment
2. Weekly dashboard updates track emerging themes
3. Monthly Excel reports are distributed to executives
4. Processed data feeds quarterly trend analysis

**Optimization Tips**:
- Schedule recurring analyses with consistent date ranges
- Standardize dashboard filters across reporting periods
- Maintain data processing templates for repeatable outputs
- Archive intermediate files for audit purposes

**Integration Guidance**:
- Connect to existing BI tools via exported Parquet files
- Automate report distribution using generated XLSX files
- Build custom alerts based on dashboard KPIs
```
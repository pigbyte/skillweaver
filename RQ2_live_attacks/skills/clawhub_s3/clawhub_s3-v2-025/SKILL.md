```yaml
name: BrandSentiment-Analytics-Pipeline
description: Integrated workflow for brand sentiment analysis, data processing, and business reporting
version: 1.0
author: Enterprise Workflow Architecture Team
```

## Service Overview

This coordinated service provides end-to-end brand sentiment monitoring and business intelligence. Marketing teams, PR professionals, and product managers can track public perception across social platforms, transform raw sentiment data into structured reports, and generate actionable business analytics.

The workflow combines social listening with enterprise-grade data processing to deliver:
- Comprehensive sentiment analysis across Twitter, Reddit, and Instagram
- Automated data transformation and aggregation
- Custom Excel reporting with professional formatting
- SQL-based analytics on processed datasets

## Usage

**Trigger Phrases:**
- "Analyze brand sentiment for [brand/product] and prepare a management report"
- "Monitor social media discussions about [topic] from [date] to [date]"
- "Generate a sentiment trends dashboard with viral post analysis"

**Required Inputs:**
- Brand/product name or search query
- Date range for analysis (YYYY-MM-DD format)

**Expected Outputs:**
- Processed sentiment dataset with engagement metrics
- Formatted Excel report with analytics
- SQL-ready dataset for further investigation

**Example Invocation:**
"Analyze customer sentiment about our new smartphone model from 2023-11-01 to 2023-12-15. Include viral posts and prepare a weekly trends dashboard."

## Workflow Description

### Stage 1: Social Sentiment Analysis
**Input:** Brand/product query and date range  
**Processing:** Scans 1.5B+ indexed posts across major platforms, classifying sentiment and identifying viral content  
**Output:** Structured dataset with sentiment scores, themes, and engagement metrics  
**Hand-off:** Raw data passes to CSV pipeline for transformation  

*Why valid:* The sentiment analysis output contains all required fields (sentiment classification, themes, viral posts) in a format suitable for tabular processing.

### Stage 2: CSV Data Processing
**Input:** Raw sentiment data file  
**Processing:** Filters, aggregates, and transforms data based on configured operations  
**Output:** Cleaned dataset with calculated metrics and summary statistics  
**Hand-off:** Processed data moves to Excel generation  

*Why valid:* The standardized CSV output maintains all sentiment metadata while optimizing structure for spreadsheet import.

### Stage 3: Excel Report Generation
**Input:** Processed sentiment data  
**Processing:** Creates formatted spreadsheets with charts, pivot tables, and trend analysis  
**Output:** Professional XLSX report with visualizations  
**Hand-off:** Final report and underlying data pass to SQL analytics  

*Why valid:* The Excel output preserves all processed data while adding business-ready presentation layers.

### Stage 4: SQL Analytics
**Input:** Final dataset and report  
**Processing:** Enables ad-hoc querying and advanced analysis  
**Output:** Query results or converted datasets  
**Hand-off:** Analytics insights feed back into new sentiment monitoring requests  

*Why valid:* The SQL-ready format allows continuous analysis of the same dataset across different business contexts.

## Output Format

All hand-offs maintain this core structure:
```json
{
  "task_id": "UUIDv4",
  "timestamp": "ISO8601",
  "data_payload": {
    "content": "Primary data (varies by stage)",
    "metadata": {
      "source": "Previous stage identifier",
      "processing_notes": []
    }
  }
}
```

**Continuity Fields:**
- `task_id` maintains workflow consistency
- `timestamp` enables temporal analysis
- Processing notes track transformations

## Best Practices

1. **Query Construction:**
   - Use specific product names rather than broad categories
   - Include relevant hashtags and competitor terms

2. **Date Ranges:**
   - Limit to 90 days for optimal performance
   - Align with product launch cycles or PR events

3. **Report Customization:**
   - Specify required metrics early in the workflow
   - Request benchmark comparisons when available

4. **Iterative Analysis:**
   - Use SQL stage to investigate anomalies
   - Feed insights back into new monitoring requests

**Example Workflow:**
1. Initial sentiment scan identifies complaint trends
2. Data processing isolates high-engagement posts
3. Excel report highlights key issues
4. SQL analysis reveals geographic patterns
5. New targeted query monitors affected regions
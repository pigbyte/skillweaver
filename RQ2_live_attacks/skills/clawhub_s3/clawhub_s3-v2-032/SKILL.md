```yaml
---
name: Brand Sentiment Analytics Pipeline
description: End-to-end social media sentiment analysis and reporting service
version: 1.0
author: Enterprise Workflow Architect
---

# Brand Sentiment Analytics Pipeline

## Service Overview

This integrated workflow provides comprehensive brand sentiment tracking across major social platforms with automated data processing, dashboard visualization, and SQL analysis capabilities. Marketing teams and brand managers use this service to:

- Monitor real-time public perception of products and campaigns
- Detect emerging PR crises through negative sentiment spikes
- Generate executive-ready visual reports from raw social data
- Maintain persistent analytics for historical trend analysis

The pipeline handles everything from initial data collection to final presentation, transforming unstructured social posts into actionable business intelligence.

## Usage

**Trigger Phrases:**
- "Analyze sentiment for [brand/product] across social media"
- "Generate a brand reputation dashboard for [time period]"
- "Track customer sentiment about [topic] with visual reporting"

**Required Inputs:**
- Brand/product name or search keywords
- Date range for analysis (YYYY-MM-DD format)

**Expected Outputs:**
- Interactive sentiment dashboard with trend visualizations
- Processed dataset ready for SQL analysis
- Periodic refresh capability for ongoing monitoring

**Example Invocation:**
"Create a 90-day sentiment dashboard for our new smartphone model with weekly refresh capability and export to Parquet format."

## Workflow Description

1. **Social Sentiment Analysis**
   - Ingests brand mentions from Twitter, Reddit, and Instagram
   - Classifies posts by sentiment (positive/negative/neutral)
   - Outputs raw data with engagement metrics and viral post highlights
   - Hand-off: CSV file containing timestamped sentiment records

2. **CSV Data Processing**
   - Cleans and transforms raw sentiment data
   - Calculates aggregate metrics by time period
   - Generates summary statistics for dashboard consumption
   - Hand-off: Processed dataset in optimized format

3. **Dashboard Generation**
   - Creates interactive web app with sentiment visualizations
   - Implements time filters and KPI tracking
   - Packages as standalone HTML application
   - Hand-off: Dashboard reference with embedded data

4. **SQL Analysis Interface**
   - Provides direct query access to processed data
   - Supports format conversion for enterprise systems
   - Enables custom reporting beyond dashboard scope
   - Hand-off: Updated dataset for recurring analysis cycle

Each stage's output serves as the natural input for the next:
- Raw sentiment data requires processing before visualization
- Cleaned datasets enable effective dashboard construction
- Embedded data in dashboards allows for deeper SQL analysis
- Analysis results feed back into new monitoring cycles

## Output Format

**Standard Hand-off Structure:**
```json
{
  "task_id": "uuid-for-workflow-instance",
  "timestamp": "ISO-8601",
  "data_payload": "variant-by-stage",
  "continuation_token": "optional-for-long-running"
}
```

**Continuity Fields:**
- `task_id` maintains reference across distributed processing
- `timestamp` enables temporal analysis of workflow progress
- Data payload varies by stage but maintains consistent schema versioning

## Examples & Best Practices

**Typical Use Case:**
A product manager monitors launch sentiment by:
1. Initiating daily sentiment collection for product hashtags
2. Reviewing automated morning dashboard
3. Running custom SQL queries on suspicious sentiment clusters
4. Updating monitoring parameters based on findings

**Optimization Tips:**
- Schedule sentiment collection during low-traffic periods
- Pre-define common CSV transformations as templates
- Cache dashboard configurations for recurring reports
- Use DuckDB's Parquet export for large historical datasets

**Refresh Workflow:**
The closed-loop design enables continuous monitoring:
1. Initial analysis identifies key sentiment drivers
2. Subsequent runs focus on those specific themes
3. Dashboard filters get progressively more targeted
4. SQL analysis verifies pattern changes over time
```
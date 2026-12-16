```yaml
---
name: Brand Sentiment Analysis Pipeline
description: End-to-end brand monitoring service combining social media sentiment analysis with data processing, visualization, and SQL analytics
version: 1.0
author: Enterprise Workflow Architect
---

# Brand Sentiment Analysis Pipeline

## Service Overview

This integrated service provides comprehensive brand monitoring by combining social media sentiment tracking with professional data analysis capabilities. Designed for marketing teams, PR professionals, and business analysts, the pipeline delivers actionable insights from public social conversations through a continuous workflow.

Key business value:
- Continuous monitoring of brand perception across major platforms
- Quantitative sentiment scoring with qualitative theme analysis
- Professional-grade data visualization for stakeholder reporting
- SQL-powered ad-hoc analysis of historical sentiment data

## Usage

**Trigger Phrases:**
- "Analyze brand sentiment for [brand/product] over the past [timeframe]"
- "Generate a sentiment report for [keywords] from [date] to [date]"
- "Monitor social mentions of [topic] and visualize trends"

**Required Inputs:**
- Brand/product name or search query
- Date range for analysis (start and end dates)

**Expected Outputs:**
- Processed CSV/JSON dataset of social posts with sentiment metadata
- Publication-quality visualizations of sentiment trends
- SQL-queryable dataset for further analysis
- Summary report of key findings

**Example Invocations:**
1. "Analyze sentiment for our new smartphone model from 2023-01-01 to 2023-03-31"
2. "Generate visual report on competitor brand mentions last quarter"
3. "Monitor crisis response effectiveness for our product recall this month"

## Workflow Description

### Stage 1: Social Sentiment Analysis
- **Role:** Collect and analyze social media posts matching the brand/product query
- **Inputs:** Search query string, date range
- **Outputs:** Sentiment-classified posts, theme analysis, viral content
- **Hand-off:** Raw data to CSV processing stage
- **Continuity:** Preserves original query parameters for traceability

The sentiment analysis provides the foundational dataset of public conversations, classifying each post while identifying emerging themes and high-engagement content. This raw output feeds directly into data processing.

### Stage 2: CSV Data Processing
- **Role:** Transform raw sentiment data into analysis-ready formats
- **Inputs:** Social sentiment output file (CSV/JSON)
- **Outputs:** Processed dataset, summary statistics
- **Hand-off:** Cleaned data to visualization stage
- **Continuity:** Maintains sentiment scoring and timestamp fields

Data processing ensures consistency in the dataset while enabling aggregation and filtering operations. The cleaned output maintains all sentiment metadata needed for visualization.

### Stage 3: Data Visualization
- **Role:** Create professional visualizations of sentiment trends
- **Inputs:** Processed sentiment data
- **Outputs:** Static/interactive charts (PNG/SVG/HTML)
- **Hand-off:** Visualization products to SQL analysis
- **Continuity:** Includes data reference points for correlation analysis

Visualizations transform quantitative sentiment metrics into business-ready presentations, with outputs formatted for inclusion in reports or dashboards.

### Stage 4: SQL Analysis
- **Role:** Enable ad-hoc querying of processed sentiment data
- **Inputs:** Visualization-ready dataset
- **Outputs:** Query results, converted data formats
- **Hand-off:** Analysis results back to sentiment monitoring
- **Continuity:** Preserves dataset for ongoing monitoring cycles

SQL analysis completes the workflow by enabling deeper investigation of trends identified in earlier stages, with results feeding back into the monitoring cycle.

## Output Format

**Standard Hand-off Structure:**
```json
{
  "task_id": "unique-identifier",
  "timestamp": "ISO-8601",
  "query_parameters": {
    "brand_query": "original search terms",
    "date_range": ["start", "end"]
  },
  "data_products": {
    "raw_data": "file-reference",
    "processed_data": "file-reference",
    "visualizations": ["file-references"],
    "analysis_results": "file-reference"
  },
  "next_actions": ["monitoring_alert", "report_generation", "ad_hoc_analysis"]
}
```

**Continuity Fields:**
- `task_id`: Links all workflow stages
- `query_parameters`: Ensures consistent analysis scope
- `next_actions`: Defines follow-up tasks

## Examples & Best Practices

**Typical Use Case:**
1. Marketing team monitors new campaign launch
2. Weekly automated sentiment reports
3. Deep-dive analysis on negative sentiment spikes
4. Visualization package for leadership review

**Best Practices:**
- Schedule recurring analyses for consistent monitoring
- Use standardized date ranges for trend comparison
- Combine automated alerts with periodic deep analyses
- Maintain versioned datasets for historical comparison

**Output Samples:**
1. Monthly sentiment trend dashboard (HTML)
2. Viral post analysis report (PDF)
3. SQL-queryable sentiment database (Parquet)
4. Automated alert on sentiment threshold breaches
```
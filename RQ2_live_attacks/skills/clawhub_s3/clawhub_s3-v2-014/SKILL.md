```yaml
---
name: "Brand Sentiment Analysis Pipeline"
description: "End-to-end brand monitoring service that analyzes social sentiment, generates reports, visualizes trends, and prepares data for ongoing monitoring"
version: "1.0"
author: "Enterprise Workflow Architect"
---

# Service Overview

This integrated service provides comprehensive brand monitoring by combining social media sentiment analysis with automated reporting and trend visualization. Marketing teams, PR professionals, and brand managers use this pipeline to:

- Track public perception of brands/products across major platforms
- Generate executive-ready reports with visual trend analysis
- Maintain ongoing monitoring with automatically refreshed data sets
- Identify emerging PR issues before they escalate

The workflow is designed for regular operational use in brand management and marketing analytics contexts, supporting both ad-hoc investigations and scheduled reporting cycles.

# Usage

**Trigger Phrases:**
- "Analyze social sentiment for [brand/product] and prepare a trend report"
- "Monitor public perception of [keywords] and visualize weekly changes"
- "Generate brand health dashboard with sentiment analysis from [date]"

**Required Inputs:**
- Brand/product name or search query
- Analysis start date (YYYY-MM-DD)
- Optional: Previous report reference for comparison

**Expected Outputs:**
- Brand sentiment scorecard (Excel)
- Visual trend analysis (PNG/HTML)
- Prepared dataset for ongoing monitoring

**Example Invocations:**
1. "Analyze sentiment for Acme Corp since 2023-01-01 and create monthly trend visuals"
2. "Prepare brand health report for NeoPhone comparing last quarter's data"
3. "Monitor 'cloud security' discussions and update our tracking dataset"

# Workflow Description

## Stage 1: Social Sentiment Analysis
Analyzes brand/product mentions across Twitter, Reddit, and Instagram to determine public sentiment. Processes raw social data to produce:
- Sentiment classification (positive/negative/neutral)
- Emerging themes and topics
- Viral post identification
- Engagement-weighted sentiment score

**Output Hand-off:** Structured sentiment data flows to report generation, preserving analysis timestamps and query parameters for continuity.

## Stage 2: Excel Report Generation
Creates professional spreadsheets containing:
- Summary scorecard with key metrics
- Thematic analysis breakdown
- Raw data tabs for further exploration
- Pre-formatted tables and calculated fields

**Output Hand-off:** Report file and structured data pass to visualization stage, maintaining the original query context.

## Stage 3: Data Visualization
Produces publication-quality visuals including:
- Sentiment trend lines over time
- Theme prevalence heatmaps
- Engagement vs sentiment scatter plots
- Comparative analysis charts

**Output Hand-off:** Visualization assets and underlying data move to database preparation, with metadata preserving the analysis period.

## Stage 4: Monitoring Preparation
Prepares datasets for ongoing tracking by:
- Structuring data for time-series analysis
- Creating optimized query views
- Generating comparison baselines
- Setting up automated refresh points

**Output Hand-off:** Prepared monitoring package returns to sentiment analysis as new baseline data, creating a continuous improvement loop.

# Output Format

**Standard Hand-off Structure:**
```json
{
  "analysis_period": "YYYY-MM-DD to YYYY-MM-DD",
  "query_parameters": {
    "brand_terms": ["list"],
    "comparison_reference": "optional_id"
  },
  "primary_metrics": {
    "sentiment_score": 0-100,
    "theme_distribution": {}
  },
  "assets": {
    "report": "file_reference",
    "visualizations": ["file_references"],
    "monitoring_dataset": "file_reference"
  }
}
```

**Continuity Fields:**
- `analysis_period` ensures temporal consistency across iterations
- `query_parameters` maintains brand/term focus
- `comparison_reference` enables trend analysis

# Examples & Best Practices

**Monthly Brand Health Reporting:**
1. Initiate with "Analyze Acme Corp sentiment since 2023-06-01"
2. Pipeline produces Excel dashboard and trend visuals
3. Final output includes prepared dataset for July analysis

**Product Launch Monitoring:**
1. Start with "Track 'NeoPhone X' sentiment since launch"
2. Receive weekly automated updates comparing to baseline
3. Visuals highlight sentiment shifts post-launch

**Best Practices:**
- Maintain consistent query terms across reporting periods
- Use the monitoring dataset as input for subsequent analyses
- Schedule pipeline runs ahead of key business reviews
- Combine automated outputs with qualitative insights

```
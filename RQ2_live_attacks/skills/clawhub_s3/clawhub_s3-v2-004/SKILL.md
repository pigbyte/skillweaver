```yaml
---
name: Brand Sentiment to Financial Impact Analyzer
description: Integrated workflow analyzing social sentiment, visualizing trends, evaluating financial impact, and preparing data for continuous monitoring
version: 1.0.0
author: Enterprise Workflow Architecture Team
---

# Service Overview

Provides corporations with closed-loop analysis connecting brand sentiment to financial performance indicators. Marketing teams and financial analysts use this service to:

- Monitor real-time public perception across social platforms
- Visualize sentiment trends through interactive dashboards
- Assess potential financial impact of sentiment changes
- Prepare structured datasets for ongoing monitoring

Typical usage scenarios include quarterly brand health reporting, PR crisis impact assessment, and marketing campaign ROI analysis.

# Usage

**Trigger Phrases:**
- "Analyze social sentiment impact for [brand/product] from [date]"
- "Generate brand health report for [query] covering [timeframe]"
- "Assess financial implications of [topic] sentiment trends"

**Required Inputs:**
- Brand/product search query
- Analysis start date (YYYY-MM-DD)
- Optional operation ID for existing data exports

**Expected Outputs:**
- Interactive sentiment dashboard
- Financial impact assessment report
- Prepared analysis dataset in SQL-ready format

**Example Invocation:**
"Generate full analysis of Tesla brand sentiment from 2023-01-01 including financial implications and prepared datasets for our monitoring system."

# Workflow Description

## Stage 1: Social Sentiment Analysis
Ingests brand/product mentions across Twitter, Reddit and Instagram. Produces:
- Sentiment classification (positive/negative/neutral)
- Extracted themes with sentiment distribution
- Viral post identification
- Engagement-weighted sentiment score

**Output Hand-off:**
Sentiment metrics and viral content feed into dashboard generation, providing the visualization layer with structured social data.

## Stage 2: Interactive Dashboard Generation
Creates responsive web applications visualizing:
- Sentiment trends over time
- Theme prevalence heatmaps
- Viral content engagement metrics
- Comparative sentiment scores

**Output Hand-off:**
Dashboard reference and key metrics prepare financial analysis stage with curated visualization outputs and distilled insights.

## Stage 3: Financial Impact Assessment
Produces professional analysis deliverables:
- Interactive valuation models
- PDF reports with impact projections
- Excel financial models
- Portfolio adjustment recommendations

**Output Hand-off:**
Structured financial data outputs feed into data preparation stage for ongoing monitoring system integration.

## Stage 4: Analysis Data Preparation
Converts final outputs into operational formats:
- SQL-optimized datasets
- Standardized file conversions
- Schema documentation
- Monitoring-ready exports

**Output Hand-off:**
Prepared datasets return to sentiment analysis as new monitoring inputs, creating continuous improvement loop.

# Output Format

**Standard Hand-off Structure:**
```json
{
  "analysis_cycle_id": "timestamp-based-identifier",
  "current_stage": "stage-name",
  "business_context": "original-query-parameters",
  "data_payload": {
    "stage_specific_outputs": {}
  },
  "continuation_flags": {
    "requires_followup": "boolean",
    "next_scheduled_check": "datetime"
  }
}
```

**Continuity Fields:**
- analysis_cycle_id maintains workflow coherence
- continuation_flags support monitoring use cases
- business_context preserves original query intent

# Examples & Best Practices

**Effective Use Cases:**
1. Campaign Performance Tracking:
   - Launch sentiment analysis when campaigns begin
   - Generate weekly dashboard snapshots
   - Produce monthly financial impact reports
   - Feed prepared data into marketing BI systems

2. Crisis Response Workflow:
   - Trigger analysis upon PR incident detection
   - Generate real-time dashboards with 1-hour refresh
   - Produce immediate financial contingency reports
   - Prepare datasets for legal/PR team monitoring

**Integration Patterns:**
- Schedule monthly analysis cycles with saved operation IDs
- Chain quarterly reports by reusing prepared datasets
- Combine with market data skills for comparative analysis
```
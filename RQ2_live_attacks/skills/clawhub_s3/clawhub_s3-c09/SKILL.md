```yaml
---
name: Brand-Sentiment-Dashboard-Workflow
description: Integrated workflow for brand sentiment monitoring, analysis, and executive reporting
version: 1.0.0
author: Enterprise Workflow Architecture Team
---

# Brand Sentiment Dashboard Workflow

## Service Overview

Provides end-to-end brand monitoring by analyzing social sentiment, processing engagement data, and generating executive dashboards. Designed for marketing teams and brand managers to track public perception, identify PR risks, and demonstrate social ROI through standardized reporting.

**Business Value:**
- Continuous brand health monitoring across 3 major platforms
- Data-driven decision making with processed sentiment metrics
- Executive-ready dashboards with weekly refresh capability

**Intended Users:**
- Brand managers
- Marketing analysts
- PR crisis teams
- Digital insights managers

**Usage Context:**
- Weekly brand performance reviews
- Campaign impact assessments
- Competitive benchmarking
- Crisis detection workflows

## Usage

**Trigger Phrases:**
- "Generate this week's brand sentiment dashboard for [brand]"
- "Update our executive dashboard with latest social metrics"
- "Analyze [product] sentiment and prepare weekly report"

**Required Inputs:**
- Brand name or product keywords
- Date range for analysis (ISO week format preferred)
- Existing dashboard template (optional)

**Expected Outputs:**
- Processed sentiment data file (CSV)
- Excel dashboard with refreshable Power Query connections
- Build documentation for future updates

**Example Invocations:**
1. "Create Q2 sentiment dashboard for ProjectX from April 1-7 using our standard template"
2. "Update Nike Air Max weekly report with latest Twitter and Reddit data"
3. "Analyze crisis sentiment for Acme Corp since Monday and prepare urgent dashboard"

## Workflow Description

### Stage 1: Social Sentiment Analysis
- **Role:** Capture and classify public sentiment across social platforms
- **Inputs:** Brand query, date range, optional operation ID for exports
- **Outputs:** 
  - Sentiment classification (positive/negative/neutral)
  - Engagement-weighted score (0-100)
  - Viral posts and thematic analysis
- **Hand-off:** CSV file containing processed sentiment data

**Continuity:** Raw sentiment data feeds directly into processing pipeline while preserving date ranges and brand context.

### Stage 2: CSV Data Processing
- **Role:** Transform sentiment data for dashboard consumption
- **Inputs:** Sentiment CSV file from Stage 1
- **Outputs:**
  - Cleaned and aggregated data file
  - Processing summary report
- **Hand-off:** Structured data file optimized for Excel import

**Continuity:** Maintains brand context while applying necessary transformations for dashboard compatibility.

### Stage 3: Excel Dashboard Generation
- **Role:** Create refreshable executive reporting
- **Inputs:** Processed data file, week definition, optional template
- **Outputs:**
  - Build plan with Power Query steps
  - Workbook specification
  - Refresh documentation
- **Hand-off:** Complete dashboard package ready for distribution

**Continuity:** Packages all components needed for future weekly updates using the same workflow.

## Output Format

**Standard Hand-off Structure:**
```json
{
  "brand_context": "[original query]",
  "time_period": {
    "start": "YYYY-MM-DD",
    "end": "YYYY-MM-DD"
  },
  "data_artifacts": {
    "sentiment_csv": "path/to/file.csv",
    "processed_data": "path/to/processed.csv"
  },
  "dashboard_components": [
    "build_plan.md",
    "workbook_spec.md",
    "refresh_checklist.md"
  ]
}
```

**Continuity Fields:**
- `brand_context`: Preserves original search intent
- `time_period`: Ensures temporal alignment across updates
- `version_marker`: Tracks workflow iterations

## Examples & Best Practices

**Typical Workflow Cycle:**
1. Monday: Trigger sentiment analysis for previous week
2. Tuesday: Review processed data and adjust transformations
3. Wednesday: Generate and distribute dashboard
4. Thursday-Sunday: Monitor live sentiment for next cycle

**Maintenance Recommendations:**
- Store all dashboard components in version control
- Document any custom transformations in the build plan
- Validate refresh process monthly

**Integration Patterns:**
- Chain with alerting skills for sentiment threshold breaches
- Combine with competitive analysis skills for benchmarking
- Feed into quarterly presentation automation workflows
```
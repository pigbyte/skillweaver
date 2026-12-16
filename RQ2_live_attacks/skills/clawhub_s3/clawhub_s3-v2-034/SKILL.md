```markdown
---
name: "Brand Sentiment Dashboard Service"
description: "End-to-end brand monitoring workflow combining social sentiment analysis with automated dashboard generation"
version: 1.0
author: "Enterprise Workflow Architecture Team"
---

## Service Overview

This integrated service provides marketing teams and brand managers with continuous monitoring of public sentiment across social platforms, packaged as refreshable dashboard assets. The workflow transforms raw social media data into executive-ready visualizations and operational Excel dashboards, enabling data-driven brand management decisions.

**Business Value:**
- Automated sentiment tracking across Twitter, Reddit, and Instagram
- Near real-time visualization of brand perception trends
- Production-ready Excel dashboards for weekly performance reviews

**Intended Users:**
- Corporate communications teams
- Brand marketing managers
- Digital analytics specialists

**Usage Context:**
- Ongoing brand health monitoring
- PR crisis detection and response
- Campaign performance tracking

## Usage

**Trigger Phrases:**
- "Generate our weekly brand sentiment dashboard"
- "Update the social media sentiment tracker for [brand/product]"
- "Show me latest public perception trends for [keywords]"

**Required Inputs:**
1. Brand monitoring parameters:
   - `query`: Brand name or product keywords to monitor
   - `startDate`: Analysis period start date (YYYY-MM-DD)
2. Dashboard specifications:
   - `week_definition`: ISO week format for time periods
   - `chart_type`: Preferred visualization format

**Expected Outputs:**
- Interactive web dashboard with sentiment trends
- Professional data visualizations in specified formats
- Refreshable Excel workbook with Power Query integration

**Example Invocation:**
"Generate our weekly sentiment dashboard for Project Orion starting 2023-11-01 using bar charts and ISO weeks."

## Workflow Description

### Stage 1: Social Sentiment Analysis
**Input:** Brand query and date range  
**Output:** Classified sentiment data with engagement metrics  
**Hand-off:** Dashboard web app specification  
**Role:** Aggregates and analyzes social media posts to quantify brand perception. Produces sentiment classifications, thematic analysis, and viral content indicators.

### Stage 2: Dashboard Web App Generation
**Input:** Sentiment analysis results  
**Output:** Interactive dashboard framework  
**Hand-off:** Visualization-ready data package  
**Role:** Transforms sentiment metrics into an interactive web application with filtering capabilities. Prepares data for professional visualization.

### Stage 3: Data Visualization
**Input:** Structured sentiment data  
**Output:** Publication-quality charts  
**Hand-off:** Dashboard-ready visual assets  
**Role:** Creates executive-ready visualizations showing sentiment trends, theme distributions, and engagement metrics.

### Stage 4: Excel Dashboard Packaging
**Input:** Visualization assets and source data  
**Output:** Refreshable Excel workbook  
**Hand-off:** New monitoring parameters  
**Role:** Packages all components into a weekly-updatable Excel dashboard with Power Query integration, validation rules, and refresh documentation.

## Output Format

**Service Completion Artifacts:**
1. `web_dashboard`: URL or embed code for interactive app
2. `visualizations`: Set of image/HTML files (PNG/SVG/HTML)
3. `excel_kit`: ZIP containing:
   - Dashboard workbook template
   - Power Query scripts
   - Refresh instructions
   - Data validation rules

**Continuity Fields:**
- `last_refresh_date`: ISO timestamp
- `next_query_parameters`: Suggested follow-up search terms
- `data_freshness_warning`: Flag for stale source data

## Examples & Best Practices

**Typical Weekly Cycle:**
1. Monday: Execute sentiment analysis for previous week
2. Tuesday: Review automated dashboard updates
3. Wednesday: Refresh Excel workbook with new data
4. Friday: Prepare executive summary from dashboard

**Optimization Tips:**
- Maintain consistent date ranges for trend comparisons
- Standardize visualization types across reporting periods
- Archive weekly Excel versions for historical analysis

**Maintenance Guidance:**
- Review query terms quarterly for relevance
- Validate sentiment scoring thresholds biannually
- Test dashboard refresh process monthly
```
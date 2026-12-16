```yaml
---
name: BrandSentimentDashboard
description: "End-to-end brand sentiment analysis and dashboard generation service"
version: 1.0.0
author: Enterprise Workflow Architect
---

# Brand Sentiment Dashboard Service

## Service Overview

This integrated service provides marketing teams and brand managers with actionable sentiment analysis visualized through professional dashboards. The workflow:

1. Monitors social media for brand/product sentiment across Twitter, Reddit, and Instagram
2. Processes the raw sentiment data into analyzable formats
3. Creates professional visualizations
4. Generates interactive dashboards for ongoing monitoring

**Business Value:**
- Continuous brand health monitoring
- Early crisis detection through sentiment shifts
- Data-driven marketing strategy adjustments
- Executive-ready visual reporting

**Intended Users:**
- Brand managers
- Marketing analysts
- PR teams
- Customer experience leaders

**Usage Context:**
- Monthly brand health reporting
- Campaign performance tracking
- Crisis response monitoring
- Competitive benchmarking

## Usage

**Trigger Phrases:**
- "Generate a brand sentiment dashboard for [product]"
- "Show me social media sentiment trends for [brand]"
- "Create a dashboard tracking [keyword] mentions"

**Required Inputs:**
- Brand/product name or search query
- Date range for analysis
- Optional: Custom visualization preferences

**Expected Outputs:**
- Interactive brand sentiment dashboard
- Exportable visualization assets
- Processed sentiment data files

**Example Invocations:**
1. "Create a 90-day sentiment dashboard for our new product launch"
2. "Show me viral posts and sentiment trends for Acme Corp last quarter"
3. "Generate a crisis monitoring dashboard for our brand mentions"

## Workflow Description

### Stage 1: Social Sentiment Analysis
**Role:** Gathers and analyzes brand mentions across social platforms  
**Inputs:** 
- Search query (brand/product name)
- Date range (start date required)
- Optional operation ID for export tracking

**Outputs:**
- Sentiment classification (positive/negative/neutral)
- Viral posts list
- Engagement-weighted sentiment score
- Extracted themes with sentiment distribution

**Hand-off:** Processed data sent to CSV Pipeline stage  
**Rationale:** Raw sentiment data requires standardization and filtering before visualization

### Stage 2: CSV Data Processing
**Role:** Transforms raw sentiment data into analysis-ready format  
**Inputs:** 
- Social sentiment output file
- Optional processing instructions (filtering, aggregation)

**Outputs:**
- Standardized data file (CSV/JSON)
- Processing summary report

**Hand-off:** Cleaned data sent to Visualization stage  
**Rationale:** Structured data enables accurate chart generation

### Stage 3: Data Visualization
**Role:** Creates professional visualizations from processed data  
**Inputs:**
- Processed sentiment data
- Chart type specification
- Output format preferences
- Style customization options

**Outputs:**
- Static or interactive visualization files
- Visualization metadata

**Hand-off:** Visual assets sent to Dashboard generation  
**Rationale:** Visual components feed into the final dashboard assembly

### Stage 4: Dashboard Generation
**Role:** Produces interactive monitoring dashboard  
**Inputs:**
- Visualization assets
- Dashboard specification prompt
- Task tracking label

**Outputs:**
- Operational dashboard interface
- Dashboard reference message

**Hand-off:** Triggers new sentiment analysis cycle  
**Rationale:** Completed dashboards enable ongoing monitoring needs

## Output Format

**Workflow Continuity Fields:**
- `analysis_period`: Date range of the source data
- `brand_reference`: Normalized brand/product identifier
- `dashboard_version`: Iteration counter for updates

**Hand-off Structure:**
```json
{
  "metadata": {
    "timestamp": "ISO-8601",
    "workflow_stage": "current_stage_name",
    "next_action": "next_stage_identifier"
  },
  "payload": {
    "data": "stage-specific output",
    "continuity_fields": {
      "analysis_period": "YYYY-MM-DD/YYYY-MM-DD",
      "brand_reference": "normalized_string",
      "dashboard_version": "integer"
    }
  }
}
```

## Examples & Best Practices

**Effective Use Cases:**
- Monthly brand health reporting packages
- Campaign launch sentiment tracking
- Crisis response monitoring dashboards

**Optimization Tips:**
1. Schedule recurring analyses for trend comparison
2. Use consistent brand naming across requests
3. Standardize date ranges for comparable periods
4. Save processing configurations for repeat analyses

**Sample Workflow Output:**
```json
{
  "metadata": {
    "timestamp": "2023-11-15T14:30:00Z",
    "workflow_stage": "dashboard-web-app-cellcog",
    "next_action": "social-sentiment"
  },
  "payload": {
    "data": "Interactive dashboard available at /dashboards/acme-corp-2023-Q4",
    "continuity_fields": {
      "analysis_period": "2023-10-01/2023-12-31",
      "brand_reference": "acme-corp",
      "dashboard_version": 3
    }
  }
}
```
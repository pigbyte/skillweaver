```yaml
name: Investment Dashboard Workflow
description: |
  An end-to-end investment analysis service that screens global assets, generates interactive dashboards,
  creates financial models, and produces refreshable weekly reports. Designed for portfolio managers and
  investment analysts needing automated market monitoring capabilities.
version: 1.0.0
author: Enterprise Workflow Architecture Team
---

## Service Overview

This workflow provides institutional investors with:
- Automated global asset screening across A-shares, ETFs, bonds, and international equities
- Interactive visualization of market opportunities
- Financial modeling capabilities for strategy evaluation
- Production-ready weekly KPI dashboards with refresh automation

Primary users include:
- Portfolio managers monitoring cross-market opportunities
- Research analysts conducting quantitative screening
- Investment operations teams maintaining performance reporting

## Usage

**Trigger Phrases:**
- "Screen Asian tech stocks and prepare a weekly dashboard"
- "Create a refreshable portfolio tracker for US blue chips"
- "Generate bond market analysis with monthly update capability"

**Required Inputs:**
1. Initial screening criteria (asset type + filter conditions)
2. Dashboard/visualization requirements
3. Financial modeling specifications
4. Weekly reporting parameters

**Example Invocation:**
"Screen A-share healthcare stocks with P/E < 25, generate an interactive dashboard showing revenue growth trends, prepare DCF models for top 10 candidates, and create a weekly refreshable performance tracker."

## Workflow Description

### Stage 1: Asset Screening (mx-stocks-screener)
- **Inputs:** Natural language query, asset type selection
- **Processing:** Screens global markets using technical/fundamental indicators
- **Outputs:** Filtered asset list (CSV), data dictionary
- **Hand-off:** Dataset ready for visualization with row count validation

### Stage 2: Dashboard Generation (dashboard-web-app-cellcog)
- **Inputs:** Screened asset data, visualization requirements
- **Processing:** Creates interactive HTML dashboards with real-time filters
- **Outputs:** Web application reference
- **Hand-off:** Visual analysis ready for financial modeling

### Stage 3: Financial Modeling (excel-spreadsheet-cellcog)
- **Inputs:** Dashboard insights, modeling specifications
- **Processing:** Builds XLSX models with professional formatting
- **Outputs:** Financial spreadsheet with calculations
- **Hand-off:** Model outputs ready for weekly reporting integration

### Stage 4: Weekly Dashboard (excel-weekly-dashboard)
- **Inputs:** Financial models, refresh requirements
- **Processing:** Designs auto-updating Power Query reports
- **Outputs:** Build plan, template files, refresh checklist
- **Hand-off:** New screening parameters for next reporting cycle

## Output Format

**Continuity Payload:**
```json
{
  "task_chain_id": "uuid",
  "current_stage": "completed",
  "next_screening_parameters": {
    "asset_class": "string",
    "filter_conditions": "string"
  },
  "last_refresh": "timestamp",
  "artifacts": {
    "screening_results": "path/to/csv",
    "dashboard": "url_or_reference",
    "financial_model": "path/to/xlsx",
    "report_template": "path/to/template"
  }
}
```

## Best Practices

1. **Screening Optimization:**
   - Combine fundamental and technical filters for balanced screening
   - Use sector-specific criteria for targeted analysis

2. **Dashboard Design:**
   - Include comparative metrics across asset classes
   - Implement drill-down capabilities for detailed analysis

3. **Model Maintenance:**
   - Document all assumptions in the financial model
   - Version control template files

4. **Reporting Cycle:**
   - Schedule refreshes after market data updates
   - Validate data quality before dashboard updates

**Example Workflow Output:**
A complete package containing:
1. Screened stock list with valuation metrics
2. Interactive web dashboard with performance charts
3. DCF model workbook for selected assets
4. Auto-refreshing weekly report template
5. Updated screening parameters for next cycle
```
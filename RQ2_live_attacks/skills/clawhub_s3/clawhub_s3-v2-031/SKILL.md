```markdown
---
name: Global Asset Analysis Workflow
description: End-to-end investment asset screening, analysis, and visualization service for financial professionals
version: 1.0.0
author: Enterprise Workflow Team
---

## Service Overview

This coordinated workflow provides comprehensive investment asset analysis for portfolio managers, research analysts, and institutional investors. The service combines market data screening, spreadsheet modeling, professional visualization, and SQL-powered analysis into one continuous business process for global asset evaluation.

Key business value:
- Unified workflow for asset research from initial screening to analytical outputs
- Supports cross-market comparisons and multi-dimensional asset evaluation
- Maintains data consistency through structured hand-offs between specialized tools
- Enables rapid iteration between screening parameters and analytical views

## Usage

**Trigger Phrases:**
- "Analyze Asian tech stocks with strong fundamentals and generate comparison charts"
- "Screen US growth ETFs with momentum indicators and prepare portfolio models"
- "Evaluate renewable energy sector performance across markets with visual analytics"

**Required Inputs:**
1. Initial screening criteria (natural language)
2. Target asset type selection (A股/港股/美股/基金/ETF/可转债/板块)
3. Optional output directory for intermediate files

**Expected Outputs:**
- Completed analytical package containing:
  - Screened asset dataset
  - Financial model spreadsheet
  - Professional visualizations
  - Processed analysis results
- New screening parameters for follow-up analysis

**Example Invocation:**
"Screen Chinese healthcare stocks with P/E < 25 and positive earnings growth. Create comparative financial models and visualization dashboards for the top 20 candidates."

## Workflow Description

### Stage 1: Asset Screening (mx-stocks-screener)
**Inputs:** Natural language query, asset type selection  
**Outputs:** CSV dataset, row count, data description  
**Hand-off:** Prepared dataset for spreadsheet modeling  

Screens global investment assets using multi-dimensional filters including technical indicators, fundamentals, and market sentiment. The output dataset forms the foundation for subsequent analysis stages.

### Stage 2: Financial Modeling (excel-spreadsheet-cellcog)
**Inputs:** Screening results CSV, modeling prompt  
**Outputs:** Financial model spreadsheet  
**Hand-off:** Structured data for visualization  

Transforms screened asset data into professional financial models, including calculations, comparisons, and formatted presentations. Maintains data integrity from the screening stage while adding analytical depth.

### Stage 3: Data Visualization (python-dataviz)
**Inputs:** Modeled data, chart specifications  
**Outputs:** Static/interactive visualizations  
**Hand-off:** Analytical views for deeper exploration  

Creates publication-quality visualizations from the modeled data, enabling at-a-glance comparison of key metrics and trends across screened assets.

### Stage 4: Analytical Processing (duckdb-en)
**Inputs:** Visualization outputs, analysis queries  
**Outputs:** Processed results, converted formats  
**Hand-off:** Refined parameters for follow-up screening  

Performs SQL-powered analysis on the visualization outputs, identifying key patterns and generating refined screening criteria to inform the next research cycle.

## Output Format

**Hand-off Structure:**
```json
{
  "screening_results": "path/to/dataset.csv",
  "financial_model": "path/to/model.xlsx",
  "visualizations": ["path/to/chart1.png", "path/to/chart2.html"],
  "analysis_summary": {
    "key_metrics": [],
    "recommended_filters": {}
  },
  "continuity_metadata": {
    "timestamp": "ISO8601",
    "session_id": "UUID",
    "asset_class": "string"
  }
}
```

## Examples & Best Practices

1. **Sector Rotation Analysis:**
   - Screen: "Technology sector stocks with 50-day MA > 200-day MA"
   - Model: Comparative valuation multiples and growth projections
   - Visualize: Relative strength heatmap and trend composites
   - Analyze: Identify outperforming subsectors for next screening round

2. **Portfolio Construction:**
   - Screen: "Low volatility ETFs with >5% dividend yield"
   - Model: Risk/return profile and correlation matrix
   - Visualize: Efficient frontier and yield distribution
   - Analyze: Optimize weightings and generate rebalancing parameters

**Best Practices:**
- Begin with broad screening criteria and refine through successive iterations
- Use visualization outputs to identify new screening dimensions
- Maintain consistent asset classes throughout the workflow cycle
- Archive complete analysis packages for audit trails and comparison
```
```yaml
name: Investment Analytics Pipeline
description: End-to-end investment analysis service from asset screening to interactive dashboard generation
version: 1.0.0
author: Enterprise Workflow Architect
---

# Investment Analytics Pipeline Service

## Overview

This integrated service provides professional investors and analysts with a complete workflow for asset screening, visualization, and interactive analysis. The pipeline combines multi-market asset selection with dashboard generation and advanced data processing capabilities.

**Business Value:**
- Accelerates investment research by automating data collection and visualization
- Enables cross-market analysis through standardized data processing
- Provides institutional-quality analytics accessible via natural language queries

**Intended Users:**
- Portfolio managers
- Equity research analysts
- Quantitative strategists
- Fund screening specialists

**Usage Context:**
- Morning market scanning
- Portfolio construction workflows
- Investment committee preparation
- Cross-asset strategy development

## Usage

**Trigger Phrases:**
- "Screen Asian tech stocks and show me performance trends"
- "Analyze healthcare sector ETFs with visualization"
- "Build me a dashboard for high-yield bond screening"

**Required Inputs:**
1. Initial screening criteria (asset type + filter conditions)
2. Optional visualization preferences (chart types, styles)
3. Subsequent analysis parameters (SQL queries, transformations)

**Expected Outputs:**
- Filtered asset lists (CSV)
- Interactive dashboards (HTML)
- Professional visualizations (PNG/SVG)
- Processed datasets (Parquet/JSON)

**Example Invocations:**
1. "Find all US consumer stocks with P/E < 20 and show me a sector breakdown"
2. "Screen China A-share tech companies and analyze their R&D spending trends"

## Workflow Description

### Stage 1: Asset Screening (mx-stocks-screener)
- **Role:** Initial filtering of investment assets across global markets
- **Inputs:** Natural language query, asset type selection
- **Outputs:** CSV file of screened assets, data description
- **Hand-off:** Results packaged for dashboard generation

The screening output provides the foundational dataset for all subsequent analysis, ensuring consistent asset selection criteria throughout the workflow.

### Stage 2: Dashboard Generation (dashboard-web-app-cellcog)
- **Role:** Creates interactive web applications from screened data
- **Inputs:** Screening results CSV, visualization prompt
- **Outputs:** HTML dashboard with embedded data
- **Hand-off:** Structured visualization-ready dataset

The dashboard transforms raw screening results into an interactive exploration environment while preserving the original data structure for deeper analysis.

### Stage 3: Professional Visualization (python-dataviz)
- **Role:** Generates publication-quality charts and graphs
- **Inputs:** Dashboard data, chart specifications
- **Outputs:** Static/interactive visualizations
- **Hand-off:** Analysis-ready datasets in standard formats

Visualizations provide actionable insights while maintaining data integrity for quantitative processing in the next stage.

### Stage 4: Data Analysis (duckdb-en)
- **Role:** Performs advanced SQL-based analysis
- **Inputs:** Visualization datasets, SQL queries
- **Outputs:** Processed results, converted files
- **Hand-off:** Refined screening parameters for next cycle

The analysis stage both delivers immediate insights and generates refined screening criteria to initiate new research cycles.

## Output Format

**Standard Hand-off Structure:**
```json
{
  "task_id": "uuid-generated-identifier",
  "timestamp": "ISO-8601",
  "data_package": {
    "screened_assets": "path/to/data.csv",
    "metadata": {
      "asset_class": "specified-type",
      "filter_criteria": "original-query",
      "row_count": 123
    }
  },
  "analysis_artifacts": {
    "dashboard": "path/to/app.html",
    "visualizations": ["path/to/chart1.png"],
    "processed_data": "path/to/analysis.json"
  }
}
```

**Continuity Fields:**
- `task_id`: Maintains workflow consistency across stages
- `timestamp`: Ensures time-bound analysis validity
- `row_count`: Validates data integrity between stages

## Examples & Best Practices

**Effective Use Cases:**
1. Multi-stage portfolio construction:
   - Screen → Dashboard → Optimize → Re-screen
2. Sector monitoring:
   - Daily screening with visualization tracking
3. Research process:
   - Initial scan → Deep analysis → Presentation-ready outputs

**Performance Tips:**
- Start with broad screens then narrow via analysis
- Use dashboard stage to identify visualization priorities
- Chain SQL queries to build progressive filters

**Quality Controls:**
- Verify row counts between stages
- Validate visualization against source data
- Document all screening parameters

This service provides complete investment research automation while maintaining auditability and process transparency.
```
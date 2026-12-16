```yaml
---
name: Investment Research Workflow
description: |
  A comprehensive investment analysis service that screens assets, performs financial research,
  creates visualizations, and processes data - presenting a complete analytical pipeline
  as a single business service for investment professionals.
version: 1.0.0
author: Enterprise Workflow Team
---

# Investment Research Workflow Service

## Service Overview

This integrated service provides end-to-end investment research capabilities for financial analysts, portfolio managers, and research teams. The workflow combines asset screening, professional financial analysis, data visualization, and SQL-based data processing into a continuous analytical pipeline.

**Business Value:**
- Streamlines the investment research process from initial screening to final analysis
- Provides institutional-quality research outputs including dashboards, reports, and models
- Enables data-driven decision making with visual analytics and quantitative processing

**Intended Users:**
- Equity research analysts
- Portfolio managers
- Quantitative analysts
- Investment strategy teams

**Usage Context:**
- Morning market analysis
- Portfolio construction research
- Investment thesis development
- Performance attribution studies

## Usage

**Trigger Phrases:**
- "Analyze [asset class] matching [screening criteria]"
- "Research [sector/industry] stocks with [characteristics] and produce a full report"
- "Screen for [quantitative factors] and generate visual analysis"

**Required Inputs:**
1. Asset screening parameters:
   - Natural language query describing desired asset characteristics
   - Asset class specification (e.g., A-shares, ETFs, US stocks)
2. Analysis requirements:
   - Financial analysis focus (valuation, fundamentals, etc.)
   - Output format preferences (dashboard, report, model)

**Expected Outputs:**
- Screened asset list (CSV)
- Financial analysis report (PDF/Excel)
- Data visualizations (charts/dashboards)
- Processed datasets (formatted outputs)

**Example Invocation:**
"Screen for Chinese tech stocks with P/E under 20 and positive earnings growth, then perform DCF valuation analysis and create comparative visualizations of the top 10 candidates."

## Workflow Description

### Stage 1: Asset Screening (mx-stocks-screener)
- **Role:** Identify investment candidates matching specified criteria
- **Inputs:** Natural language query, asset class specification
- **Outputs:** CSV file of screened assets, data description
- **Hand-off:** Screened asset data to financial analysis

The screening stage filters global investment assets using multi-dimensional criteria. The output CSV provides the qualified asset list that feeds directly into financial analysis.

### Stage 2: Financial Analysis (stock-analysis-cellcog)
- **Role:** Perform professional-grade financial research
- **Inputs:** Screened asset data, analysis requirements
- **Outputs:** Research reports, valuation models, dashboards
- **Hand-off:** Analysis results to visualization

This stage transforms raw asset data into actionable financial insights. The outputs maintain continuity through consistent asset identifiers from the screening stage.

### Stage 3: Data Visualization (python-dataviz)
- **Role:** Create analytical visual representations
- **Inputs:** Financial analysis results, visualization preferences
- **Outputs:** Static/interactive charts, infographics
- **Hand-off:** Visual assets to data processing

Visualizations enhance the financial analysis by presenting key findings graphically. The input data structure matches the analysis output format.

### Stage 4: Data Processing (duckdb-en)
- **Role:** Refine and prepare final datasets
- **Inputs:** Visualization source data, processing requirements
- **Outputs:** Formatted datasets, query results
- **Hand-off:** Processed data to screening for new analysis cycle

The final stage optimizes data for downstream use or initiates new research cycles. Outputs can feed back into the screening stage for updated analysis.

## Output Format

**Hand-off Structure:**
```json
{
  "task_id": "unique_identifier",
  "timestamp": "ISO8601",
  "asset_data": {
    "source": "screening",
    "format": "CSV/Parquet",
    "row_count": 0
  },
  "analysis_artifacts": [
    {
      "type": "report/dashboard/model",
      "format": "PDF/HTML/XLSX",
      "url": "resource_location"
    }
  ],
  "visualizations": [
    {
      "type": "chart/infographic",
      "format": "PNG/SVG/HTML",
      "dimensions": "WxH"
    }
  ],
  "processed_data": {
    "format": "CSV/JSON/Parquet",
    "schema": "field_definitions"
  }
}
```

**Continuity Fields:**
- `task_id`: Maintains workflow consistency across stages
- `timestamp`: Ensures temporal alignment of all artifacts
- Asset identifiers: Preserve referential integrity throughout analysis

## Examples and Best Practices

**Typical Use Case:**
1. Screen for undervalued mid-cap stocks in emerging markets
2. Perform comparative valuation analysis
3. Generate peer comparison visualizations
4. Prepare cleaned datasets for portfolio modeling

**Best Practices:**
- Clearly define screening criteria before initiating workflow
- Specify required analysis depth and output formats upfront
- Use consistent asset identifiers throughout the workflow
- Validate data continuity at each stage hand-off

**Output Utilization:**
- Screening results for portfolio construction
- Analysis reports for investment committee review
- Visualizations for client presentations
- Processed data for subsequent quantitative analysis

This service delivers a complete investment research pipeline while maintaining data integrity and analytical rigor across all stages.
```
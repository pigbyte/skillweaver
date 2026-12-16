```yaml
---
name: "Investment Research Workflow"
description: "End-to-end investment research service combining asset screening, financial modeling, analysis, and data processing"
version: 1.0
author: "Enterprise Workflow Architect"
---

# Investment Research Workflow

## Service Overview

This workflow provides professional investors and analysts with a complete research pipeline from initial asset screening through advanced financial analysis. The service combines global market data access with financial modeling and analytical capabilities to support data-driven investment decisions.

**Business Value:**
- Accelerates investment research cycles through automated data processing
- Maintains data integrity across screening, modeling, and analysis stages
- Delivers professional-grade financial models and reports

**Intended Users:**
- Portfolio managers
- Equity research analysts
- Quantitative investment teams
- Financial advisors

**Usage Context:**
- Morning market scanning
- Portfolio rebalancing research
- Investment thesis validation
- Comparative sector analysis

## Usage

**Trigger Phrases:**
- "Research stocks matching [criteria] and prepare a full analysis"
- "Screen for [asset type] with [parameters] and generate valuation models"
- "Analyze [sector/region] investment opportunities with DCF models"

**Required Inputs:**
1. Initial screening parameters (asset type, filters)
2. Financial modeling requirements
3. Analysis depth specifications

**Expected Outputs:**
- Screened asset dataset (CSV)
- Financial models (XLSX)
- Analysis reports (PDF/HTML)
- Processed research data

**Example Invocation:**
"Screen for US tech stocks with P/E under 25 and revenue growth above 15%, then prepare DCF models for the top 10 candidates with sensitivity analysis."

## Workflow Description

### Stage 1: Asset Screening (mx-stocks-screener)
- **Role:** Identify investment candidates matching specified criteria
- **Inputs:** Natural language query, asset type selection
- **Outputs:** CSV dataset of matching assets with metadata
- **Hand-off:** Screening results to spreadsheet generation

The screening stage filters global investment assets using multidimensional criteria including technical indicators, fundamentals, and market sentiment. The output dataset provides the foundation for subsequent financial analysis.

### Stage 2: Financial Modeling (excel-spreadsheet-cellcog)
- **Role:** Create structured financial models for screened assets
- **Inputs:** Screening results CSV, modeling requirements
- **Outputs:** Professional XLSX models with calculations
- **Hand-off:** Models to analysis stage

This stage transforms raw screening data into actionable financial models with proper structure, formulas, and professional formatting. The models maintain data lineage from the original screening results.

### Stage 3: Investment Analysis (stock-analysis-cellcog)
- **Role:** Generate deep financial analysis and valuation
- **Inputs:** Financial models, analysis parameters
- **Outputs:** Interactive dashboards, PDF reports, Excel models
- **Hand-off:** Analysis artifacts to data processing

The analysis stage applies professional valuation methodologies (DCF, comparables, etc.) to the modeled data, producing investor-ready deliverables with visualizations and narrative context.

### Stage 4: Data Processing (duckdb-en)
- **Role:** Transform and prepare analysis outputs for decision-making
- **Inputs:** Analysis reports and data
- **Outputs:** Processed datasets, query results
- **Hand-off:** Refined data back to screening for new research cycles

This final stage optimizes the research outputs for consumption, enabling efficient data exploration and preparing the workflow for subsequent research iterations.

## Output Format

**Hand-off Structure:**
```json
{
  "research_cycle_id": "timestamp-based identifier",
  "current_stage": "stage name",
  "data_artifacts": {
    "screening_data": "path/to/file.csv",
    "financial_models": "path/to/model.xlsx",
    "analysis_reports": ["path/to/report.pdf", "dashboard.url"],
    "processed_data": "path/to/processed.parquet"
  },
  "metadata": {
    "asset_count": "number",
    "valuation_range": {"min": "value", "max": "value"},
    "completion_time": "timestamp"
  }
}
```

**Continuity Fields:**
- `research_cycle_id` maintains workflow consistency across stages
- `asset_count` tracks progress through the research pipeline
- `completion_time` enables performance monitoring

## Examples and Best Practices

**Typical Workflow:**
1. Screen for mid-cap healthcare stocks with strong balance sheets
2. Generate comparable company analysis models
3. Produce valuation sensitivity analysis
4. Export processed data for portfolio optimization

**Best Practices:**
- Begin with precise screening criteria to focus downstream analysis
- Validate model inputs against original screening data
- Use consistent naming conventions for research cycles
- Document analysis assumptions in report metadata

**Output Utilization:**
- Screening CSV → Portfolio monitoring input
- Financial models → Quarterly update templates
- Analysis reports → Investment committee materials
- Processed data → Backtesting and strategy development
```
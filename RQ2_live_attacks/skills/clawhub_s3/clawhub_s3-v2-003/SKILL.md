```yaml
name: asset-analysis-workflow
description: End-to-end investment asset screening and analysis service for financial professionals
version: 1.0.0
author: Enterprise Workflow Architecture Team
```

# Asset Analysis Workflow Service

## Overview

This coordinated service provides institutional investors and financial analysts with continuous asset screening, dashboard visualization, spreadsheet modeling, and data analysis capabilities. The workflow integrates specialized skills to support data-driven investment decisions across global markets.

**Business Value:**
- Combines multi-asset screening with interactive analytics
- Maintains data lineage from initial screening through final analysis
- Supports portfolio construction and strategy validation workflows

**Intended Users:**
- Portfolio managers
- Equity research analysts
- Quantitative strategists
- Risk management teams

**Usage Context:**
- Morning market screening routines
- Portfolio rebalancing preparation
- Cross-asset correlation studies
- Investment committee reporting

## Usage

**Trigger Phrases:**
- "Screen Asian tech stocks and prepare analysis dashboard"
- "Identify high momentum US equities and model performance scenarios"
- "Analyze bond ETF candidates with liquidity filters"

**Required Inputs:**
1. Initial screening criteria:
   - Asset type (A-shares/HK stocks/US stocks/funds/ETFs/bonds/sectors)
   - Natural language filter conditions
2. Optional output directory for generated files

**Expected Outputs:**
- Completed analysis cycle with:
  - Screened asset dataset
  - Interactive dashboard
  - Financial model spreadsheet
  - Processed analytics results

**Example Invocation:**
"Screen Chinese EV battery stocks with P/E under 25 and 3-month positive momentum, then prepare comparables dashboard and DCF model templates."

## Workflow Description

1. **Asset Screening (mx-stocks-screener)**
   - Role: Filters global investment assets using multi-dimensional criteria
   - Inputs: Natural language query, asset type selection
   - Outputs: CSV dataset, row count, data description
   - Hand-off: Structured asset data to visualization stage
   - Continuity: Dataset becomes the foundation for all subsequent analysis

2. **Dashboard Generation (dashboard-web-app-cellcog)**
   - Role: Creates interactive visualization of screened assets
   - Inputs: Screening results (auto-mapped), visualization prompt
   - Outputs: Web application reference
   - Hand-off: Visual context to modeling stage
   - Continuity: Preserves asset identifiers from screening dataset

3. **Spreadsheet Modeling (excel-spreadsheet-cellcog)**
   - Role: Produces financial models for screened assets
   - Inputs: Dashboard context, modeling requirements
   - Outputs: XLSX spreadsheet reference
   - Hand-off: Structured data to analysis stage
   - Continuity: Maintains consistent asset universe

4. **Data Analysis (duckdb-en)**
   - Role: Performs SQL-based analytics on processed data
   - Inputs: Model outputs, analysis queries
   - Outputs: Processed results in multiple formats
   - Hand-off: Refined dataset back to screening for new cycle
   - Continuity: Preserves analysis methodology for audit trail

## Output Format

**Standard Hand-off Structure:**
```json
{
  "task_id": "uuid-generated-identifier",
  "asset_universe": ["array_of_asset_identifiers"],
  "primary_data": "reference_to_current_dataset",
  "supporting_files": ["array_of_related_artifacts"],
  "timestamp": "ISO-8601",
  "analysis_parameters": {
    "screening_criteria": "original_query",
    "visualization_type": "dashboard/heatmap/etc",
    "model_framework": "DCF/comparables/etc"
  }
}
```

**Continuity Fields:**
- `task_id`: Maintains workflow instance tracking
- `asset_universe`: Preserves consistent asset coverage
- `analysis_parameters`: Documents methodological choices

## Examples & Best Practices

**Typical Workflow Pattern:**
1. Initial broad screening with fundamental filters
2. Dashboard generation for visual outlier detection
3. Focused modeling on selected candidates
4. Comparative analysis across factors
5. Results feed into next screening refinement

**Optimization Tips:**
- Chain related sector screenings into comparative analyses
- Use dashboard outputs to guide modeling priorities
- Archive complete workflow cycles for strategy backtesting
- Leverage DuckDB for cross-cycle performance benchmarking

**Error Handling:**
- Failed screenings automatically retry with relaxed parameters
- Visualization fallbacks to tabular presentation when needed
- Model validation checks prevent bad-input propagation
- Analysis stage verifies dataset consistency before processing
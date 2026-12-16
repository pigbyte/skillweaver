```yaml
---
name: Global Asset Research Workflow
description: |
  Integrated service for cross-market asset screening, macroeconomic analysis,
  and data processing. Combines asset screening with macro indicators to support
  investment research and portfolio strategy development.
version: 1.0.0
author: Enterprise Workflow Architecture Team
---

# Global Asset Research Service

## Service Overview

Provides institutional investors and research analysts with:
- Unified workflow for asset screening across A-shares, ETFs, bonds, and global markets
- Macroeconomic context integration for fundamental analysis
- Automated data processing pipeline from raw screening to analytical outputs

Primary users: Portfolio managers, research analysts, quantitative strategists  
Usage context: Investment research, portfolio construction, strategy backtesting

## Usage

**Trigger Phrases:**
- "Screen Asian tech stocks with positive momentum and compare to US GDP growth"
- "Find Chinese consumer sector ETFs with low P/E ratios and overlay inflation data"
- "Identify high-yield bonds in emerging markets with currency stability indicators"

**Required Inputs:**
1. Asset screening criteria (natural language)
2. Asset class selection (A股/港股/美股/基金 etc.)
3. Macroeconomic query parameters

**Outputs:**
- Processed asset screening results
- Integrated macro datasets
- Analytical outputs in multiple formats

**Example Invocation:**
"Screen for Hong Kong financial stocks with dividend yield >4% and ROE >15%, then cross-reference with China M2 money supply growth rates over the past 5 years"

## Workflow Description

### Stage 1: Asset Screening (mx-stocks-screener)
- **Inputs**: Natural language screening query, asset class selection
- **Processing**: Multi-dimensional filtering using technical, fundamental, and sentiment indicators
- **Outputs**: CSV of qualified assets with metadata
- **Hand-off**: Raw screening results to data processing pipeline

*Outputs contain the foundational asset universe for subsequent analysis*

### Stage 2: Data Processing (csv-pipeline)
- **Inputs**: Screening results CSV from Stage 1
- **Processing**: Data cleaning, transformation, and preliminary aggregation
- **Outputs**: Standardized dataset ready for macro integration
- **Hand-off**: Processed asset data to macro analysis

*Normalized data structure enables reliable correlation with macroeconomic indicators*

### Stage 3: Macro Context (mx-macro-data)
- **Inputs**: Processed asset data, macroeconomic query parameters
- **Processing**: Retrieval of relevant macroeconomic series
- **Outputs**: Time-series macro data with documentation
- **Hand-off**: Combined datasets to analytical engine

*Macro indicators provide fundamental context for screened assets*

### Stage 4: Analytical Processing (duckdb-en)
- **Inputs**: Combined asset and macro datasets
- **Processing**: SQL-based correlation analysis and derived metrics
- **Outputs**: Analytical views in multiple formats
- **Hand-off**: Final results back to screening interface

*Completed analysis informs next screening iteration or portfolio decision*

## Output Format

**Workflow Payload Structure:**
```json
{
  "screening_results": "path/to/processed_assets.csv",
  "macro_context": "path/to/macro_series.csv",
  "analytical_outputs": {
    "correlation_analysis": "path/to/results.json",
    "derived_metrics": "path/to/metrics.csv"
  },
  "metadata": {
    "timestamp": "ISO-8601",
    "analysis_id": "UUID",
    "data_sources": ["EastMoney", "EM Macro"]
  }
}
```

## Best Practices

1. **Screening Optimization**:
   - Combine technical and fundamental criteria for balanced screening
   - Use sector-specific macro indicators (e.g., tech stocks with IP growth)

2. **Macro Integration**:
   - Align asset time horizons with macro data frequency
   - Focus on causally-related indicators rather than coincidental correlations

3. **Iterative Analysis**:
   - Use initial results to refine screening parameters
   - Layer additional macro factors in subsequent runs

4. **Output Utilization**:
   - Import final JSON/CSV outputs directly into research platforms
   - Maintain analysis IDs for longitudinal tracking
```
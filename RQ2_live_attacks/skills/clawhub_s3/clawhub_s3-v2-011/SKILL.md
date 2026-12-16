```yaml
---
name: global-asset-research-pipeline
description: Integrated workflow for comprehensive investment research combining asset screening, financial analysis, macroeconomic context, and data processing
version: 1.0.0
author: MX Research Team
---

# Global Asset Research Pipeline

## Service Overview

This coordinated service provides institutional investors and research analysts with an end-to-end workflow for investment decision support. The pipeline combines:

1. Cross-asset screening across global markets
2. Professional-grade financial analysis and modeling
3. Macroeconomic context integration
4. Data processing and transformation

**Business Value:**
- Eliminates manual data hand-offs between research tools
- Maintains analytical consistency across screening criteria and valuation models
- Provides audit-ready documentation of research methodology
- Supports both routine portfolio monitoring and ad-hoc opportunity analysis

**Intended Users:**
- Portfolio managers conducting regular investment reviews
- Research analysts building thematic investment cases
- Risk managers evaluating cross-market exposures
- Strategists assessing macro-to-micro linkages

## Usage

**Trigger Phrases:**
- "Run comprehensive analysis on [asset class/sector] meeting [criteria]"
- "Generate investment research package for [market] with [screening parameters]"
- "Update portfolio analysis with latest macro data for [region/indicator]"

**Required Inputs:**
- Initial screening criteria (natural language)
- Target asset class selection
- Analysis depth specification (basic screening/full valuation)
- Macroeconomic indicators of interest

**Example Invocations:**
1. "Screen US tech stocks with P/E < 25 and positive earnings growth, then perform DCF analysis on top 5 candidates with latest CPI data"
2. "Analyze Chinese healthcare ETFs showing momentum breakout, include provincial healthcare expenditure trends"

## Workflow Description

### Stage 1: Asset Screening (mx-stocks-screener)
- **Inputs:** Natural language screening criteria, asset class selection
- **Processing:** Applies multi-dimensional filters across technical, fundamental and sentiment indicators
- **Outputs:** CSV of qualified assets with metadata descriptions
- **Hand-off Rationale:** The screened universe provides the analytical foundation for detailed financial modeling

### Stage 2: Financial Analysis (stock-analysis-cellcog)
- **Inputs:** Screening results, analysis type specification
- **Processing:** Performs valuation modeling, financial statement analysis and scenario testing
- **Outputs:** Interactive dashboards, PDF reports, Excel models
- **Hand-off Rationale:** Analysis outputs require macroeconomic context for proper interpretation

### Stage 3: Macro Context (mx-macro-data)
- **Inputs:** Relevant macroeconomic indicators identified during analysis
- **Processing:** Retrieves official statistics and historical trends
- **Outputs:** Time-series data files with documentation
- **Hand-off Rationale:** Macro data needs integration with asset-level analysis

### Stage 4: Data Synthesis (duckdb-en)
- **Inputs:** Combined financial analysis and macro datasets
- **Processing:** Performs join operations, time alignment and derived metric calculation
- **Outputs:** Unified research dataset in analysis-ready format
- **Hand-off Rationale:** Final dataset enables new screening iterations with enriched criteria

## Output Format

**Standard Hand-off Structure:**
```json
{
  "research_cycle_id": "timestamp-based identifier",
  "screening_results": {
    "csv_ref": "path/to/screened_assets.csv",
    "criteria": "original screening parameters"
  },
  "analysis_outputs": {
    "report_ref": "path/to/analysis_report.pdf",
    "model_ref": "path/to/valuation_model.xlsx"
  },
  "macro_context": {
    "data_files": ["path/to/macro_data1.csv"],
    "time_alignment": "quarterly/annual"
  },
  "synthesis_output": {
    "combined_dataset": "path/to/research_package.parquet",
    "derived_metrics": ["metric1", "metric2"]
  }
}
```

## Best Practices

1. **Screening Criteria Development**
   - Start broad then refine based on initial results
   - Combine quantitative and qualitative filters progressively

2. **Analysis Depth Selection**
   - Use quick screening for monitoring existing positions
   - Apply full valuation modeling for new investment cases

3. **Macro-Micro Integration**
   - Select 2-3 key macroeconomic drivers most relevant to asset class
   - Focus on indicators with established causal relationships

4. **Research Cycle Management**
   - Maintain consistent timestamps across analysis versions
   - Archive intermediate outputs for audit trails
```
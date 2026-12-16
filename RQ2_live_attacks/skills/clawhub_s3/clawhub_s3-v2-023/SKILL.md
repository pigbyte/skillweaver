```yaml
name: Investment Research Workflow
description: End-to-end financial asset screening, analysis, and reporting pipeline
version: 1.0.0
author: Enterprise Workflow Architect
```

## Service Overview

This integrated workflow service provides professional investors and analysts with a complete solution for global asset research, from initial screening through advanced data processing and visualization. The service combines multi-market asset screening with data transformation, visualization, and SQL analysis capabilities to support investment decision-making.

**Business Value:**
- Enables comprehensive asset evaluation across A-shares, ETFs, bonds, HK/US stocks, and funds
- Provides a continuous workflow from raw screening to actionable insights
- Supports both technical and fundamental investment approaches

**Intended Users:**
- Portfolio managers
- Equity research analysts
- Quantitative strategists
- Risk management professionals

**Usage Context:**
- Morning market scans
- Portfolio rebalancing research
- Cross-asset strategy development
- Investment committee presentations

## Usage

**Trigger Phrases:**
- "Analyze the Chinese tech sector for potential investments"
- "Find undervalued US stocks with strong fundamentals and create a visual report"
- "Screen for high-growth ETFs and analyze their historical performance"

**Required Inputs:**
1. Asset screening criteria (natural language)
2. Target asset class/region (A股, 港股, 美股, etc.)
3. Optional output directory path

**Expected Outputs:**
- Processed asset data (CSV/JSON)
- Professional-grade visualizations
- SQL analysis results
- Complete workflow report

**Example Invocations:**
```
"Find all US tech stocks with P/E below 20 and market cap over $10B, then analyze their 3-year revenue growth trends"

"Screen for Chinese healthcare sector ETFs with low expense ratios and generate comparative performance charts"
```

## Workflow Description

1. **Asset Screening (mx-stocks-screener)**
   - Input: Natural language screening criteria and asset type
   - Process: Queries East Money database using multi-dimensional filters
   - Output: CSV file of matching assets with metadata
   - Hand-off: Raw screened data to transformation pipeline

2. **Data Processing (csv-pipeline)**
   - Input: Screener output CSV
   - Process: Filters, transforms, and analyzes tabular data
   - Output: Processed dataset and summary statistics
   - Hand-off: Cleaned data to visualization stage

3. **Visualization (python-dataviz)**
   - Input: Processed tabular data
   - Process: Creates publication-quality charts and graphs
   - Output: Static/interactive visualizations
   - Hand-off: Visual assets and metadata to analysis stage

4. **SQL Analysis (duckdb-en)**
   - Input: Visualization outputs and processed data
   - Process: Performs advanced SQL queries and conversions
   - Output: Analysis results in multiple formats
   - Hand-off: Actionable insights back to screening for follow-up

## Output Format

**Continuity Payload Structure:**
```json
{
  "session_id": "uuid-generated-identifier",
  "timestamp": "ISO-8601",
  "workflow_stage": "current-stage-name",
  "data_assets": {
    "screened_data": "path/to/file.csv",
    "processed_data": "path/to/processed.json",
    "visualizations": ["path/to/chart.png"],
    "analysis_results": "path/to/results.json"
  },
  "metadata": {
    "screening_criteria": "original-query-text",
    "asset_class": "specified-asset-type",
    "processing_operations": ["filter", "aggregate"],
    "visualization_types": ["bar", "scatter"]
  }
}
```

## Examples & Best Practices

**Typical Workflow Pattern:**
1. Initial broad screening with fundamental filters
2. Data refinement focusing on key metrics
3. Comparative visualization of filtered assets
4. SQL analysis of historical patterns
5. Follow-up screening with refined criteria

**Recommended Practices:**
- Start with broader screens and progressively refine
- Use visualization stage to identify outliers and patterns
- Leverage SQL analysis for cohort comparisons
- Maintain consistent metadata for audit trails

**Output Utilization:**
- Use visualization outputs for investment committee materials
- Apply SQL analysis results to strategy backtesting
- Feed final insights into portfolio management systems
- Archive complete workflow payloads for compliance
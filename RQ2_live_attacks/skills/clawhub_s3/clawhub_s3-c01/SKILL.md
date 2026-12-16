```yaml
---
name: global-asset-analysis-pipeline
description: Integrated workflow for screening, processing, visualizing, and analyzing global investment assets
version: 1.0.0
author: Enterprise Workflow Architecture Team
---

# Global Asset Analysis Pipeline

## Service Overview

This unified service provides institutional investors and research analysts with an end-to-end solution for identifying, evaluating, and monitoring investment opportunities across global markets. The pipeline combines asset screening, data processing, visualization, and SQL analysis into a continuous analytical workflow.

**Business Value:**
- Enables rapid identification of investment opportunities across A-shares, ETFs, bonds, HK and US stocks
- Provides professional-grade data processing and visualization for research reports
- Supports both ad-hoc analysis and systematic investment monitoring

**Intended Users:**
- Portfolio managers conducting asset allocation
- Research analysts performing market scans
- Quantitative teams developing investment strategies

**Usage Context:**
- Morning market scans and watchlist generation
- Portfolio construction and rebalancing research
- Cross-market opportunity identification
- Investment committee preparation materials

## Usage

**Trigger Phrases:**
- "Screen for Asian tech stocks with strong momentum and visualize the results"
- "Identify undervalued small-cap US stocks and analyze their financial ratios"
- "Find high-yield corporate bonds and prepare an analysis report"

**Required Inputs:**
1. Initial screening criteria (natural language)
2. Target asset class (A股, 港股, 美股, etc.)
3. Optional: Output directory for generated files

**Expected Outputs:**
- Processed asset data in multiple formats (CSV, JSON)
- Professional visualizations (PNG/SVG/HTML)
- SQL-queryable analysis results
- Continuous workflow ready for next screening iteration

**Example Invocations:**
1. "Screen for Chinese EV stocks with P/E under 20 and revenue growth over 30%, then create comparative bar charts"
2. "Find US healthcare ETFs with low expense ratios and high liquidity, output as Parquet for further analysis"

## Workflow Description

### Stage 1: Asset Screening (mx-stocks-screener)
**Role:** Identifies investment assets matching specified criteria across global markets  
**Inputs:** Natural language query, asset type selection  
**Outputs:** CSV file of screened assets, data description  
**Hand-off:** Processed CSV to data pipeline  

The screening stage filters thousands of assets using technical, fundamental, and sentiment indicators. The output CSV contains all qualifying assets with relevant metrics, providing the raw material for downstream analysis.

### Stage 2: Data Processing (csv-pipeline)
**Role:** Transforms and prepares the screened asset data for analysis  
**Inputs:** Screening output CSV, processing operations  
**Outputs:** Cleaned/transformed data file, processing summary  
**Hand-off:** Prepared data to visualization  

This stage ensures data quality and formats the information for effective visualization. Typical operations include deduplication, column filtering, and metric calculations that enhance the analytical value.

### Stage 3: Visualization (python-dataviz)
**Role:** Creates professional investment analysis visuals  
**Inputs:** Processed data, chart specifications  
**Outputs:** Static or interactive visualizations  
**Hand-off:** Visualization metadata to SQL analysis  

Visualizations transform numerical screening results into actionable insights. The system generates publication-quality charts suitable for investment memos and presentations.

### Stage 4: SQL Analysis (duckdb-en)
**Role:** Enables deep analytical queries on the screened assets  
**Inputs:** Visualization metadata, SQL queries  
**Outputs:** Query results, converted data formats  
**Hand-off:** Analysis insights back to screening  

The final stage allows custom SQL analysis of the processed data, supporting complex portfolio construction queries and strategy testing. Results feed back into the screening parameters for iterative refinement.

## Output Format

**Hand-off Structure:**
```json
{
  "screening_parameters": {
    "original_query": "string",
    "asset_type": "string",
    "screening_date": "timestamp"
  },
  "data_products": {
    "raw_csv": "filepath",
    "processed_data": "filepath",
    "visualizations": ["filepaths"],
    "analysis_results": "filepath/json"
  },
  "continuity_fields": {
    "analysis_id": "uuid",
    "iteration_count": "number"
  }
}
```

**Continuity Metadata:**
- `analysis_id`: Unique identifier for each complete workflow run
- `iteration_count`: Tracks refinement cycles for the same screening focus
- Timestamps maintain temporal context across stages

## Examples & Best Practices

**Typical Workflow:**
1. Initial broad screening (e.g., "Asian tech stocks")
2. Data processing to focus on key metrics
3. Visualization of comparative performance
4. SQL analysis to identify portfolio candidates
5. Refined screening based on analysis insights

**Best Practices:**
- Begin with broader screens and narrow iteratively
- Use visualization stage to identify outlier opportunities
- Leverage SQL analysis for portfolio construction queries
- Maintain output directory structure for audit trails

**Output Utilization:**
- Screened CSV for quantitative models
- Visualizations for investment committee materials
- SQL results for portfolio optimization inputs
- Complete workflow output for strategy documentation
```
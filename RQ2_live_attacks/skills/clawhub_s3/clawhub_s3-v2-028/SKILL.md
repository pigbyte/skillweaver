```yaml
name: Investment Research Workflow
description: End-to-end asset screening and analysis pipeline combining market data, visualization, SQL processing, and social sentiment analysis
version: 1.0.0
author: Enterprise Workflow Architect
---

# Investment Research Workflow

## Service Overview

This integrated workflow enables financial analysts and portfolio managers to:
- Screen global assets using multidimensional criteria
- Visualize screening results in interactive dashboards
- Perform advanced SQL analysis on filtered datasets
- Correlate market data with social sentiment signals

Primary users include quantitative researchers, hedge fund analysts, and investment strategists who need to combine fundamental, technical, and sentiment indicators in their decision-making process.

## Usage

**Trigger Phrases:**
- "Analyze [asset class] meeting [criteria] with sentiment correlation"
- "Build dashboard for [screening parameters] including social media trends"
- "Screen [market] stocks with [indicators] and show sentiment analysis"

**Required Inputs:**
1. Initial screening parameters:
   - Asset type (A-shares, HK stocks, US stocks, ETFs, etc.)
   - Natural language filter criteria
   - Optional output directory

**Expected Outputs:**
- Completed analysis cycle with:
  - Screened asset dataset
  - Interactive dashboard
  - SQL-processed insights
  - Correlated sentiment signals

**Example Invocation:**
"Analyze A-shares with P/E < 15 and 50-day moving average crossover, including Weibo sentiment from last quarter"

## Workflow Description

### Stage 1: Asset Screening (mx-stocks-screener)
- **Role**: Initial asset filtration across global markets
- **Inputs**: 
  - `query`: Natural language screening criteria
  - `select-type`: Target asset class
- **Outputs**: 
  - `csv_path`: Filtered asset dataset
  - `row_count`: Validation metric
- **Hand-off**: CSV dataset to dashboard generator

The screening output provides a qualified asset universe for visualization, maintaining data consistency through the workflow.

### Stage 2: Dashboard Generation (dashboard-web-app-cellcog)
- **Role**: Interactive data visualization
- **Inputs**: 
  - `prompt`: Dashboard specification using screening results
  - `task_label`: Analysis session identifier
- **Outputs**: 
  - `message`: Dashboard reference or embed code
- **Hand-off**: Processed data to SQL engine

The dashboard preserves screening context while enabling deeper exploration of the filtered dataset.

### Stage 3: SQL Analysis (duckdb-en)
- **Role**: Advanced data processing
- **Inputs**: 
  - `input_file`: Screened dataset
  - `sql_command`: Analytical queries
- **Outputs**: 
  - `query_results`: Enhanced dataset
- **Hand-off**: Refined data to sentiment analysis

SQL processing adds derived metrics and transformations to the screened assets.

### Stage 4: Sentiment Correlation (social-sentiment)
- **Role**: Social media signal integration
- **Inputs**: 
  - `query`: Asset names/tickers from screening
  - `startDate`: Analysis timeframe
- **Outputs**: 
  - `sentiment`: Brand perception metrics
  - `score`: Quantitative sentiment indicator
- **Hand-off**: Completed analysis with recommendations

Sentiment analysis provides market context for the screened assets, closing the analytical loop.

## Output Format

**Continuity Fields:**
- `analysis_id`: UUID tracking the full workflow cycle
- `timestamp`: Process completion marker
- `asset_class`: Preserved from initial screening

**Task Hand-off Structure:**
```json
{
  "screening_results": "path/to/filtered_assets.csv",
  "dashboard_reference": "url_or_embed_code",
  "sql_enhancements": {
    "derived_metrics": ["list"],
    "filtered_rows": integer
  },
  "sentiment_correlation": {
    "average_score": float,
    "top_themes": ["list"]
  }
}
```

## Examples and Best Practices

1. **Multi-phase Analysis:**
   - First screen by fundamental metrics
   - Refine with technical indicators
   - Correlate with sentiment trends

2. **Iterative Refinement:**
   - Use dashboard to identify outliers
   - Apply SQL filters to narrow dataset
   - Update sentiment parameters

3. **Comparative Studies:**
   - Screen competing sectors
   - Visualize performance differences
   - Contrast social sentiment

**Performance Tips:**
- Limit initial screens to <10,000 assets
- Pre-filter dates in screening phase
- Cache intermediate results for complex analyses
```
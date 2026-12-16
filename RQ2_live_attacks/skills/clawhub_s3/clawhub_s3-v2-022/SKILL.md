```yaml
---
name: Asset Intelligence Workflow
description: Integrated financial analysis pipeline combining asset screening, visualization, SQL processing, and social sentiment analysis
version: 1.0.0
author: Enterprise Workflow Architect
---

# Asset Intelligence Workflow

## Service Overview

This workflow provides institutional investors and research analysts with a complete asset evaluation pipeline, combining quantitative screening with qualitative sentiment analysis. The service transforms raw asset screening requests into actionable investment insights through four coordinated processing stages.

**Business Value:**
- Combines technical asset metrics with market sentiment indicators
- Delivers visual analysis-ready outputs for investment committees
- Closes the loop between fundamental analysis and social perception

**Intended Users:**
- Portfolio managers conducting due diligence
- Equity research analysts screening investment opportunities
- Quantitative strategy teams backtesting investment factors

**Usage Context:**
- Morning investment committee preparation
- Weekly portfolio rebalancing analysis
- Ad-hoc thematic investment research

## Usage

**Trigger Phrases:**
- "Analyze high-growth tech stocks with positive social sentiment"
- "Screen low-PE healthcare stocks and visualize with sentiment overlay"
- "Generate investment report for renewable energy sector"

**Required Inputs:**
- Asset screening query (natural language)
- Asset class selection (A股/港股/美股/基金/ETF)
- Date range for sentiment analysis

**Expected Outputs:**
- Visualized asset screening results (PNG/SVG/HTML)
- Processed quantitative dataset (CSV/Parquet)
- Sentiment analysis report (JSON)

**Example Invocation:**
"Screen Chinese EV stocks with P/E < 30 and >50% revenue growth, visualize as interactive scatter plot with Weibo sentiment overlay for Q3 2023."

## Workflow Description

### Stage 1: Asset Screening (mx-stocks-screener)
Processes natural language screening requests to identify qualifying assets across global markets. Outputs machine-readable dataset for quantitative analysis.

**Inputs:**
- Natural language screening criteria
- Target asset class specification

**Outputs:**
- CSV file of qualifying assets
- Data dictionary explaining screening logic

**Hand-off:**
Screened dataset passes to visualization stage for graphical representation.

### Stage 2: Data Visualization (python-dataviz)
Transforms screened asset data into professional investment-grade visualizations. Supports both static reports and interactive analysis.

**Inputs:**
- Asset screening results (CSV)
- Chart type specification
- Style preferences

**Outputs:**
- Publication-quality visualization
- Chart metadata including data source

**Hand-off:**
Visualized assets pass to SQL processing stage for dimensional analysis.

### Stage 3: Quantitative Processing (duckdb-en)
Performs dimensional analysis and data transformation on screened assets. Enables factor calculations and dataset preparation.

**Inputs:**
- Visualization source data
- SQL transformation logic
- Output format requirements

**Outputs:**
- Processed quantitative dataset
- Factor calculation results

**Hand-off:**
Processed asset data passes to sentiment analysis for qualitative evaluation.

### Stage 4: Sentiment Analysis (social-sentiment)
Evaluates social media perception of screened assets. Provides engagement-weighted sentiment scoring.

**Inputs:**
- Asset names/tickers from screening
- Analysis date range

**Outputs:**
- Sentiment classification
- Viral post highlights
- Thematic analysis

**Hand-off:**
Sentiment results feed back into screening stage for refined analysis.

## Output Format

**Workflow Payload:**
```json
{
  "screening_id": "UUIDv4",
  "timestamp": "ISO8601",
  "asset_data": "path/to/processed.parquet",
  "visualization": "path/to/chart.html",
  "sentiment_report": {
    "score": 0-100,
    "themes": ["key topic", "frequency"]
  }
}
```

**Continuity Fields:**
- `screening_id` tracks analysis batches
- `timestamp` maintains temporal context

## Examples & Best Practices

**Typical Use Case:**
1. Screen for undervalued consumer stocks
2. Visualize valuation metrics
3. Process into factor quintiles
4. Layer social sentiment analysis
5. Refine screening based on sentiment

**Optimization Tips:**
- Chain visualization directly to SQL processing for live dashboards
- Cache sentiment results for frequent asset re-screening
- Use output formats matching downstream systems (Parquet for data lakes)

**Quality Controls:**
- Validate screening criteria completeness
- Verify visualization data correspondence
- Audit sentiment date range coverage
```
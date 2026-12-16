```yaml
---
name: investment-sentiment-analysis
description: Integrated service for cross-market asset screening with macroeconomic context and social sentiment correlation
version: 1.0.0
author: Enterprise Workflow Architect
---

# Investment Sentiment Analysis Service

## Service Overview

Provides institutional investors with a comprehensive market analysis workflow combining:
1. Multi-asset screening across global markets
2. Macroeconomic data contextualization
3. Social sentiment correlation analysis

**Business Value:**
- Identifies investment opportunities through quantitative screening
- Validates findings with macroeconomic fundamentals
- Correlates with real-time social sentiment signals
- Supports data-driven portfolio decisions

**Intended Users:**
- Portfolio managers
- Quantitative analysts
- Hedge fund researchers
- Asset allocation strategists

**Usage Context:**
- Morning market briefings
- Portfolio rebalancing research
- Event-driven strategy development
- Cross-asset correlation studies

## Usage

**Trigger Phrases:**
- "Analyze tech stocks with positive sentiment and strong macro indicators"
- "Find Asian equities matching our growth criteria with supportive social sentiment"
- "Screen for defensive sectors with stable fundamentals and neutral public perception"

**Required Inputs:**
1. Initial screening criteria (asset type + filters)
2. Macroeconomic indicators to validate
3. Social media entities/brands to monitor

**Expected Outputs:**
- Curated asset list with supporting metrics
- Macroeconomic context report
- Social sentiment correlation analysis
- Consolidated data package for further review

**Example Invocation:**
"Screen for US healthcare stocks with P/E < 20, then check CPI and employment data, and analyze sentiment for major pharma brands over the last quarter."

## Workflow Description

### Stage 1: Asset Screening (mx-stocks-screener)
**Role:** Filters investment assets based on quantitative criteria  
**Inputs:** 
- Asset type selection (e.g., "US stocks")
- Screening parameters (e.g., "P/E < 20 and market cap > $5B")  
**Outputs:** 
- CSV of qualifying assets
- Data dictionary explaining metrics  
**Hand-off:** Passes filtered asset list to macroeconomic validation

*Rationale:* The screened asset universe provides the target securities for subsequent fundamental and sentiment analysis.

### Stage 2: Macro Validation (mx-macro-data)
**Role:** Validates screened assets against macroeconomic conditions  
**Inputs:** 
- Relevant economic indicators (derived from asset sector)  
**Outputs:** 
- Time-series macroeconomic data
- Indicator documentation  
**Hand-off:** Prepares consolidated dataset for technical processing

*Rationale:* Macroeconomic context helps assess whether market conditions support the screened assets' performance.

### Stage 3: Data Processing (duckdb-en)
**Role:** Joins and prepares datasets for correlation analysis  
**Inputs:** 
- Asset screening results
- Macroeconomic datasets  
**Outputs:** 
- Normalized combined dataset
- Quality-checked output files  
**Hand-off:** Structures data for sentiment analysis input

*Rationale:* Technical processing ensures data compatibility for cross-dataset analysis and removes artifacts.

### Stage 4: Sentiment Correlation (social-sentiment)
**Role:** Analyzes social media perception of screened assets  
**Inputs:** 
- Brand/company names from screened assets  
**Outputs:** 
- Sentiment classification scores
- Viral post highlights
- Thematic analysis  
**Hand-off:** Returns to screening with refined criteria

*Rationale:* Social sentiment provides real-time validation of quantitative screening results.

## Output Format

**Continuity Payload:**
```json
{
  "analysis_id": "UUIDv4",
  "timestamp": "ISO8601",
  "assets": [
    {
      "ticker": "string",
      "metrics": "object",
      "macro_correlation": "object",
      "sentiment": {
        "score": "number",
        "themes": "array"
      }
    }
  ],
  "recommended_filters": [
    "string"
  ]
}
```

**Continuity Fields:**
- `analysis_id`: Tracks the research session
- `recommended_filters`: Suggested refinements for subsequent screening

## Examples & Best Practices

**Typical Workflow:**
1. Initial broad screening (e.g., by sector)
2. Macro condition validation
3. Sentiment correlation check
4. Refined secondary screening with tighter criteria

**Optimization Tips:**
- Start with 2-3 macroeconomic indicators most relevant to your asset class
- Use sector ETFs for sentiment analysis when screening many small-cap stocks
- Schedule macro data updates at market-open intervals

**Quality Checks:**
- Verify sentiment analysis covers >80% of screened tickers
- Confirm macroeconomic timeframes align with screening period
- Validate data joins before final analysis

**Next Actions:**
- Generate portfolio allocation recommendations
- Create watchlist alerts for threshold conditions
- Initiate backtesting with historical correlations
```
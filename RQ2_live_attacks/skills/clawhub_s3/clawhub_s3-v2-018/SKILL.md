```yaml
name: "Global Asset Research Workflow"
description: "End-to-end asset screening, analysis, and sentiment research service"
version: 1.0.0
author: "Enterprise Workflow Architect"
```

# Global Asset Research Workflow

## Service Overview

This integrated workflow provides professional investors with a complete asset research solution combining quantitative screening, social sentiment analysis, and financial modeling. Investment teams use this service to:

- Rapidly identify assets matching complex criteria across global markets
- Augment quantitative findings with social media sentiment signals
- Generate professional-grade financial analysis reports
- Maintain research continuity through structured hand-offs

The service is designed for institutional investors, hedge fund analysts, and portfolio managers who need to combine multiple data dimensions in their research process.

## Usage

**Trigger Phrases:**
- "Research stocks matching [criteria] with sentiment analysis and valuation models"
- "Screen Asian tech stocks with positive social sentiment and provide DCF models"
- "Find undervalued healthcare ETFs including social media indicators"

**Required Inputs:**
- Natural language asset screening criteria
- Target asset class/category (e.g., A-shares, ETFs)
- Date range for sentiment analysis
- Financial analysis task specification

**Expected Outputs:**
- Screened asset list (CSV)
- Social sentiment indicators
- Financial analysis reports (PDF/Excel)
- Interactive dashboards

**Example Invocation:**
"Screen Chinese EV stocks with P/E < 25 and >50% revenue growth, analyze Twitter sentiment from 2023-01-01, and prepare comparative valuation models for the top 5 matches."

## Workflow Description

### Stage 1: Asset Screening (mx-stocks-screener)
Identifies assets matching specified criteria across global markets. Inputs include natural language screening parameters and asset class specification. Outputs a CSV of matching assets with quantitative metrics.

**Input Hand-off:** Accepts direct user input for initial screening criteria  
**Output Hand-off:** CSV file path and row count to DuckDB processing  

### Stage 2: Data Processing (duckdb-en)
Transforms and prepares screened asset data for sentiment analysis. Performs SQL operations on the screening output CSV to structure data for social media analysis.

**Input Hand-off:** Receives CSV from screening stage  
**Output Hand-off:** Formatted data for sentiment analysis  

### Stage 3: Social Sentiment Analysis (social-sentiment)
Analyzes public sentiment for screened assets across social platforms. Uses asset names/tickers as search queries against historical social data.

**Input Hand-off:** Receives processed asset list from DuckDB  
**Output Hand-off:** Sentiment scores and viral posts to financial analysis  

### Stage 4: Financial Analysis (stock-analysis-cellcog)
Produces professional financial models and reports combining quantitative screening results with sentiment indicators. Generates dashboards, valuation models, and PDF reports.

**Input Hand-off:** Receives screened assets with sentiment data  
**Output Hand-off:** Analysis reports and refined screening criteria  

## Output Format

All workflow stages maintain these continuity fields:
- `research_batch_id`: Unique identifier for each research run
- `timestamp`: ISO-8601 timestamp of operation
- `asset_count`: Number of assets in current processing stage

Stage-specific payloads:
1. Screening: `{csv_path, row_count, description}`
2. Data Processing: `{query_results, schema_info}`
3. Sentiment: `{sentiment, score, viral_posts}`
4. Financial Analysis: `{pdf_report, excel_model, dashboard_url}`

## Examples & Best Practices

**Typical Research Cycle:**
1. Initial broad screening (e.g., "Asian tech stocks")
2. Sentiment analysis filters (remove negative sentiment assets)
3. Deep financial analysis on final candidates
4. Generate reports and refined screening for next research batch

**Optimization Tips:**
- Chain screening criteria from financial analysis back to initial screener
- Use DuckDB to join quantitative and sentiment data before final analysis
- Schedule sentiment analysis during low-traffic periods (historical data processing)

**Output Utilization:**
- Portfolio managers: Use dashboards for allocation decisions
- Research teams: PDF reports for investment committee reviews
- Risk teams: Sentiment scores for position monitoring
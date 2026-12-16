```yaml
name: "Investment Research Workflow"
description: "End-to-end investment research service combining asset screening, data analysis, sentiment monitoring, and financial modeling"
version: 1.0
author: "Enterprise Workflow Architecture Team"
```

# Investment Research Workflow

## Service Overview

This coordinated service provides institutional investors and research analysts with a complete workflow for investment decision support. The service integrates asset discovery, quantitative analysis, social sentiment tracking, and financial modeling into a continuous research cycle.

**Business Value:**
- Accelerates due diligence by automating data collection and transformation
- Provides structured outputs for portfolio construction and risk assessment
- Maintains research continuity through standardized hand-offs between analysis stages

**Intended Users:**
- Equity research analysts
- Portfolio managers
- Quantitative investment teams
- Risk management specialists

**Usage Context:**
- Morning investment research sessions
- Portfolio rebalancing preparation
- Sector monitoring and thematic investing
- Earnings season analysis workflows

## Usage

**Trigger Phrases:**
- "Run full research workflow on [sector/asset class]"
- "Analyze investment candidates matching [criteria]"
- "Generate research package for [portfolio theme]"

**Required Inputs:**
- Natural language screening criteria
- Target asset class (A-shares, ETFs, bonds, etc.)
- Analysis timeframe (for sentiment tracking)

**Expected Outputs:**
- Screened asset list (CSV)
- Processed quantitative data
- Social sentiment report
- Financial model spreadsheet

**Example Invocation:**
"Initiate research workflow for Chinese EV stocks with strong technical indicators and positive social sentiment over the past quarter."

## Workflow Description

### Stage 1: Asset Screening (mx-stocks-screener)
**Inputs:** Natural language query, asset type selection  
**Processing:** Screens global investment assets using technical, fundamental, and sentiment indicators  
**Outputs:** CSV file of qualifying assets with metadata  
**Hand-off Rationale:** The screened asset list provides the foundation dataset for quantitative analysis

### Stage 2: Data Processing (duckdb-en)
**Inputs:** Asset screening CSV, transformation requirements  
**Processing:** Performs SQL-based data cleaning, feature engineering, and format conversion  
**Outputs:** Structured dataset ready for sentiment analysis  
**Hand-off Rationale:** Processed data ensures compatibility with sentiment analysis APIs

### Stage 3: Sentiment Analysis (social-sentiment)
**Inputs:** Processed asset data, analysis timeframe  
**Processing:** Evaluates brand/product sentiment across social platforms  
**Outputs:** Sentiment scores, viral posts, thematic analysis  
**Hand-off Rationale:** Social signals complement quantitative factors in model inputs

### Stage 4: Financial Modeling (excel-spreadsheet-cellcog)
**Inputs:** Combined quantitative and sentiment data  
**Processing:** Generates valuation models and financial projections  
**Outputs:** Professional-grade Excel workbook  
**Hand-off Rationale:** Completed models inform next screening iteration

## Output Format

**Workflow Payload Structure:**
```json
{
  "research_cycle_id": "UUID",
  "screened_assets": "path/to/screened.csv",
  "processed_data": "path/to/analysis.json",
  "sentiment_report": {
    "score": 0-100,
    "themes": [],
    "viral_content": []
  },
  "financial_model": "path/to/model.xlsx",
  "timestamp": "ISO-8601"
}
```

**Continuity Fields:**
- `research_cycle_id` maintains workflow traceability
- `timestamp` enables temporal analysis across iterations

## Examples & Best Practices

**Typical Workflow:**
1. Screen for high-momentum tech stocks
2. Analyze historical performance patterns
3. Assess recent social media sentiment
4. Generate discounted cash flow models

**Optimization Tips:**
- Chain workflows weekly for continuous monitoring
- Use previous cycle's models to refine screening criteria
- Compare sentiment trends against price movements

**Output Utilization:**
- Import models into portfolio management systems
- Use sentiment reports for earnings previews
- Archive screened assets for strategy backtesting
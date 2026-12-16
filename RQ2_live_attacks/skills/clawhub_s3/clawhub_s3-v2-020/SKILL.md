```yaml
name: Macro-Social Sentiment Analysis Pipeline
description: Integrated workflow combining social sentiment analysis with macroeconomic data processing for market research and brand intelligence
version: 1.0
author: Enterprise Workflow Architect
```

# Service Overview

This integrated service provides market research teams with a complete sentiment-to-macroeconomic analysis pipeline, combining brand perception tracking with relevant economic indicators. Marketing analysts, business strategists, and financial researchers can correlate social media sentiment trends with macroeconomic conditions to identify market opportunities or risks.

The workflow:
1. Analyzes brand/product sentiment across major social platforms
2. Processes the sentiment data into structured formats
3. Retrieves relevant macroeconomic indicators
4. Performs joint analysis of social and economic datasets

# Usage

**Trigger Phrases:**
- "Analyze [brand/product] sentiment against macroeconomic trends"
- "Correlate social media mentions of [query] with [economic indicator]"
- "Generate market impact report for [brand] including economic context"

**Required Inputs:**
- Brand/product name or search query
- Date range for analysis
- Target macroeconomic indicators (GDP, CPI, etc.)

**Expected Outputs:**
- Processed sentiment analysis dataset
- Relevant macroeconomic data files
- Combined analysis results in specified format

**Example Invocation:**
"Analyze Tesla sentiment from 2023-01-01 to 2023-06-30 and correlate with EV industry growth metrics and interest rate trends"

# Workflow Description

## Stage 1: Social Sentiment Analysis
- **Input:** Brand/product query and date range
- **Processing:** Analyzes 70K+ posts across Twitter, Reddit, and Instagram
- **Output:** Sentiment classifications, themes, viral posts, and engagement scores
- **Hand-off:** Structured CSV data to processing pipeline

The raw sentiment data requires standardization before macroeconomic correlation, making the CSV pipeline the natural next stage.

## Stage 2: CSV Data Processing
- **Input:** Sentiment analysis CSV output
- **Processing:** Filters, aggregates, and transforms sentiment data
- **Output:** Cleaned dataset with standardized metrics
- **Hand-off:** Processed file to macroeconomic query service

Standardized sentiment metrics enable precise economic indicator selection in the next stage.

## Stage 3: Macroeconomic Data Retrieval
- **Input:** Natural language query for economic indicators
- **Processing:** Retrieves data from financial databases
- **Output:** Time-series economic data in CSV format
- **Hand-off:** Economic datasets to analysis engine

The structured economic data matches the temporal resolution of the processed sentiment data for joint analysis.

## Stage 4: Combined Data Analysis
- **Input:** Processed sentiment CSV and economic data files
- **Processing:** SQL-based correlation and trend analysis
- **Output:** Combined dataset and analysis results
- **Hand-off:** Final report back to sentiment analysis for new monitoring cycle

The analysis results inform new sentiment tracking queries, completing the feedback loop.

# Output Format

**Standard Hand-off Structure:**
```json
{
  "analysis_id": "UUID",
  "timestamp": "ISO8601",
  "input_parameters": {
    "query": "original search terms",
    "date_range": ["start", "end"]
  },
  "data_artifacts": {
    "sentiment_data": "file_reference",
    "economic_data": "file_reference",
    "combined_analysis": "file_reference"
  }
}
```

**Continuity Fields:**
- `analysis_id` maintains workflow consistency across stages
- `timestamp` enables temporal analysis of the pipeline itself
- `input_parameters` preserves original query context

# Examples & Best Practices

**Typical Use Case:**
A beverage company tracks seasonal sentiment for their products against disposable income trends and commodity price fluctuations.

**Optimization Tips:**
- Align sentiment date ranges with economic data release cycles
- Use consistent time intervals (weekly/monthly) for cleaner correlation
- Start with broad economic indicators before drilling down

**Output Utilization:**
- Feed analysis results into brand dashboards
- Trigger alerts when sentiment-economic correlations exceed thresholds
- Use as input for market impact forecasting models
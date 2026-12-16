```yaml
name: Market Intelligence Workflow
description: Integrated sentiment, macroeconomic, and data analysis service for market research professionals
version: 1.0.0
author: Enterprise Workflow Architecture Team
---

# Market Intelligence Workflow

## Service Overview

This coordinated workflow provides comprehensive market intelligence for brand managers, market researchers, and financial analysts by combining social sentiment analysis, macroeconomic data, and interactive analytics capabilities. The service delivers:

- Brand perception tracking across major social platforms
- Interactive dashboards for sentiment visualization
- Macroeconomic context from financial databases
- SQL-powered data correlation analysis

Intended for corporate strategy teams and market research departments, this workflow supports competitive analysis, market trend identification, and brand health monitoring through a continuous analysis loop.

## Usage

**Trigger Phrases:**
- "Analyze market sentiment for [brand/product] with economic context"
- "Generate brand health dashboard including macroeconomic factors"
- "Track social perception trends for [query] with supporting market data"

**Required Inputs:**
- Brand/product name or search query
- Date range for social media analysis
- Optional: Specific macroeconomic indicators to correlate

**Expected Outputs:**
- Interactive dashboard with sentiment metrics
- Processed dataset combining social and economic indicators
- Analysis-ready data files for further investigation

**Example Invocations:**
1. "Monitor sentiment for Acme Corp products from 2023-01-01 with GDP correlation"
2. "Create dashboard tracking Nike brand perception with inflation data"
3. "Analyze Tesla social sentiment Q2 2023 with auto industry production metrics"

## Workflow Description

### Stage 1: Social Sentiment Analysis
**Input:** Brand/product query and date range  
**Processing:** Analyzes 70K+ posts across Twitter, Reddit, and Instagram  
**Outputs:** 
- Sentiment classification (positive/negative/neutral)
- Emerging themes and viral posts
- Engagement-weighted sentiment score

**Hand-off:** Sentiment metrics and identified themes prepare the visualization stage with structured inputs for dashboard generation.

### Stage 2: Interactive Dashboard Generation
**Input:** Sentiment analysis results with visualization prompt  
**Processing:** Creates responsive HTML dashboard with filters and charts  
**Outputs:** 
- Interactive web application
- Visual representation of sentiment trends

**Hand-off:** The dashboard provides context for selecting relevant macroeconomic indicators to correlate with social metrics.

### Stage 3: Macroeconomic Data Retrieval
**Input:** Natural language query for economic indicators  
**Processing:** Queries East Money database for official statistics  
**Outputs:** 
- CSV files with time-series economic data
- Metadata descriptions of indicators

**Hand-off:** Structured economic data files enable quantitative correlation analysis with social sentiment metrics.

### Stage 4: Data Correlation Analysis
**Input:** Combined social and economic data files  
**Processing:** SQL-based analysis and transformation  
**Outputs:** 
- Joined datasets in analysis-ready format
- Statistical correlations between metrics
- Processed files for ongoing monitoring

**Hand-off:** Analysis results feed back into the social listening stage to refine tracking queries and identify new monitoring needs.

## Output Format

The workflow maintains consistency through structured hand-offs:

```json
{
  "task_id": "UUID",
  "timestamp": "ISO-8601",
  "current_stage": "string",
  "payload": {
    "sentiment_metrics": {...},
    "dashboard_reference": "URL",
    "economic_data": [...],
    "analysis_results": {...}
  }
}
```

Continuity fields:
- `task_id` maintains workflow instance tracking
- `timestamp` ensures temporal alignment of datasets
- `current_stage` directs next processing step

## Best Practices

1. **Query Construction**
   - Use specific product names rather than broad categories
   - Align social media date ranges with economic reporting periods

2. **Dashboard Utilization**
   - Bookmark generated dashboards for longitudinal tracking
   - Use dashboard filters to identify correlation opportunities

3. **Economic Indicator Selection**
   - Start with broad indicators (GDP, CPI) then narrow
   - Include both leading and lagging indicators

4. **Analysis Cycle**
   - Schedule monthly workflow executions for trend tracking
   - Compare results against previous periods' outputs

**Example Workflow Execution:**
1. Initiate with "Analyze sentiment for Starbucks Q2 2023 with consumer spending data"
2. Review dashboard showing sentiment by product line
3. Refine with "Correlate Frappuccino mentions with disposable income metrics"
4. Export joined dataset for regional performance analysis
```
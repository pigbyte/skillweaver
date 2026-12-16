```yaml
name: Market-Impact-Analysis-Suite
description: Integrated workflow for analyzing market sentiment, financial impacts, and data visualization
version: 1.0
author: Enterprise Workflow Architect
```

# Market Impact Analysis Suite

## Service Overview

This coordinated service provides comprehensive market impact analysis by combining social sentiment tracking, financial research, data visualization, and structured data processing. Designed for financial analysts, market researchers, and corporate strategy teams, it transforms raw social media data into actionable investment insights through a continuous analysis pipeline.

Key business value:
- Correlates public sentiment with financial performance
- Automates the transformation of social data into executive-ready visual reports
- Maintains analysis continuity through structured data handoffs
- Supports both exploratory research and scheduled reporting workflows

## Usage

**Trigger Phrases:**
- "Analyze market impact for [brand/product] from [date] to present"
- "Generate financial impact report for [company] based on social sentiment"
- "Track [industry] sentiment trends and visualize financial correlations"

**Required Inputs:**
- Brand/product query terms
- Analysis start date (YYYY-MM-DD)
- Financial analysis task specification

**Expected Outputs:**
- Executive report package (PDF/Excel)
- Interactive dashboard with sentiment-financial correlation
- Processed datasets for further analysis

**Example Invocation:**
"Analyze market impact for our new smartphone model from 2023-10-01 through present. Focus on correlation between social sentiment and stock performance, with visualizations comparing sentiment trends to key financial indicators."

## Workflow Description

### Stage 1: Social Sentiment Analysis
- **Role**: Captures brand/product perception across major social platforms
- **Inputs**: Search query, date range
- **Outputs**: Sentiment classification, viral posts, engagement metrics
- **Hand-off**: Sentiment data packaged for financial analysis
- **Continuity**: The sentiment score and themes provide the foundation for correlating social perception with financial metrics in the next stage.

### Stage 2: Financial Impact Analysis
- **Role**: Translates sentiment data into financial insights
- **Inputs**: Sentiment data, financial analysis prompt
- **Outputs**: Valuation models, financial reports, interactive dashboards
- **Hand-off**: Analysis results formatted for visualization
- **Continuity**: The financial models and reports contain structured data ready for visualization, maintaining the connection to original sentiment metrics.

### Stage 3: Data Visualization
- **Role**: Creates executive-ready visual representations
- **Inputs**: Financial analysis results, visualization specifications
- **Outputs**: Static/infographic charts, interactive visualizations
- **Hand-off**: Visual assets packaged with underlying data
- **Continuity**: Visualization metadata preserves the data lineage back to source sentiment and financial analysis.

### Stage 4: Structured Data Processing
- **Role**: Prepares datasets for ongoing analysis or reporting
- **Inputs**: Visualization source data
- **Outputs**: Processed datasets, converted file formats
- **Hand-off**: Standardized data ready for new analysis cycle
- **Continuity**: The processed datasets can trigger new sentiment analysis requests, completing the workflow loop.

## Output Format

**Standard Hand-off Structure:**
```json
{
  "analysis_id": "uuid-generated-identifier",
  "timestamp": "ISO-8601",
  "data_payload": {
    "sentiment_metrics": {...},
    "financial_analysis": {...},
    "visual_assets": [...],
    "processed_datasets": [...]
  },
  "continuation_token": "optional-for-multi-phase-analysis"
}
```

## Examples & Best Practices

**Typical Use Cases:**
1. Monthly brand health reporting
2. Product launch impact tracking
3. Crisis response effectiveness measurement

**Best Practices:**
- Schedule recurring analyses with consistent date ranges
- Maintain query consistency for trend analysis
- Use the processed datasets from Stage 4 as baseline for subsequent reports
- Combine automated reporting with ad-hoc analysis for emerging issues

**Output Utilization:**
- PDF reports for executive review
- Interactive dashboards for research teams
- Excel models for financial planning
- Processed datasets for regulatory reporting
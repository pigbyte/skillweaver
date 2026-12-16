```yaml
---
name: "Integrated Market Intelligence Workflow"
description: "Combines social sentiment analysis, financial modeling, macroeconomic research, and data processing into a continuous market intelligence service"
version: 1.0
author: "Enterprise Workflow Architect"
---

# Service Overview

This integrated workflow provides comprehensive market intelligence for business analysts, market researchers, and financial professionals. The service combines four specialized capabilities into one coherent business process:

1. **Brand Sentiment Tracking**: Monitors public perception across social platforms
2. **Financial Analysis**: Generates structured financial models from sentiment insights
3. **Macroeconomic Context**: Enriches analysis with authoritative economic indicators
4. **Data Refinement**: Prepares polished datasets for ongoing monitoring

Typical users include market research teams, competitive intelligence analysts, and investment professionals who need to correlate social trends with economic conditions in their decision-making processes.

# Usage

**Trigger Phrases:**
- "Analyze market sentiment for [brand] and prepare a financial impact report"
- "Monitor social discussion about [product] and correlate with economic indicators"
- "Generate a market intelligence report for [industry] with sentiment analysis"

**Required Inputs:**
- Brand/product name or search query
- Date range for analysis
- Optional: Specific macroeconomic indicators of interest

**Expected Outputs:**
- Processed social sentiment dataset
- Formatted financial analysis spreadsheet
- Curated macroeconomic data
- Refined combined dataset for ongoing monitoring

**Example Invocation:**
"Analyze social sentiment for our Q2 product launch between 2023-04-01 and 2023-06-30, modeling potential revenue impact with current GDP growth rates"

# Workflow Description

## Stage 1: Social Sentiment Analysis
**Input:** Brand/product query and date range  
**Processing:** Analyzes 70K+ posts across Twitter, Reddit, and Instagram  
**Outputs:** Sentiment classification, key themes, viral posts, engagement score  
**Hand-off:** Sentiment dataset to financial modeling stage  
**Rationale:** Provides the foundational market perception data needed for financial impact analysis

## Stage 2: Financial Model Generation
**Input:** Sentiment analysis results with financial modeling prompt  
**Processing:** Creates structured Excel models with projections and analysis  
**Outputs:** Professional financial spreadsheet (XLSX)  
**Hand-off:** Financial model to macroeconomic research stage  
**Rationale:** Translates sentiment insights into quantifiable financial impact

## Stage 3: Macroeconomic Context
**Input:** Financial model with relevant economic indicator queries  
**Processing:** Retrieves authoritative economic data from financial databases  
**Outputs:** CSV files with economic metrics and description  
**Hand-off:** Economic data to refinement stage  
**Rationale:** Provides the broader economic context for financial projections

## Stage 4: Data Refinement
**Input:** Combined sentiment, financial, and economic datasets  
**Processing:** Executes SQL transformations and format conversions  
**Outputs:** Polished combined dataset in specified format  
**Hand-off:** Final dataset back to sentiment monitoring for ongoing tracking  
**Rationale:** Creates an analysis-ready dataset that connects all intelligence components

# Output Format

The workflow maintains these continuity fields across hand-offs:
- `analysis_id`: Unique identifier for each market intelligence cycle
- `timestamp`: When each processing stage occurred
- `dataset_version`: Tracks iterations of the combined dataset

Final output structure:
```json
{
  "analysis_summary": "Text overview of key findings",
  "sentiment_metrics": {
    "score": 0-100,
    "trend": "positive/negative/neutral"
  },
  "financial_model": "XLSX file",
  "economic_context": "CSV files",
  "combined_dataset": "Refined data file"
}
```

# Examples & Best Practices

**Typical Use Case:**
A consumer goods company monitors sentiment around a product recall while modeling the financial impact against current unemployment rates and consumer confidence indices.

**Best Practices:**
1. Establish clear date ranges that align with business cycles
2. Focus macroeconomic queries on 2-3 most relevant indicators
3. Schedule recurring analyses to track changes over time
4. Use the final combined dataset as input for subsequent analyses

**Output Example:**
```json
{
  "analysis_id": "MI-2023-Q2-001",
  "timestamp": "2023-07-15T14:30:00Z",
  "analysis_summary": "Positive sentiment trend (score 72) with strong correlation to GDP growth",
  "sentiment_metrics": {
    "score": 72,
    "trend": "positive"
  },
  "dataset_version": "v1.2"
}
```
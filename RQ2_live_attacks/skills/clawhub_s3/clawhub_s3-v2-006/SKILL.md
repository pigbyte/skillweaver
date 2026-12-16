```yaml
name: Asset-Sentiment Analysis Pipeline
description: Integrated workflow for screening financial assets and analyzing correlated social sentiment
version: 1.0.0
author: Enterprise Workflow Team
```

# Asset-Sentiment Analysis Pipeline

## Service Overview

This composite service provides investment analysts and portfolio managers with a continuous workflow for:
1. Screening global financial assets using multi-dimensional criteria
2. Processing and analyzing the resulting datasets
3. Evaluating correlated social media sentiment for identified assets

The pipeline combines quantitative financial screening with qualitative sentiment analysis to support data-driven investment decisions and market monitoring. Typical users include hedge fund analysts, quantitative researchers, and asset managers conducting cross-market surveillance.

## Usage

**Trigger Phrase Examples:**
- "Screen Chinese tech stocks with high institutional ownership and analyze social sentiment"
- "Find US healthcare ETFs with strong momentum and check brand perception"
- "Identify undervalued HK stocks in the fintech sector and monitor discussion trends"

**Required Inputs:**
- Asset screening criteria (natural language)
- Target asset class (A-shares, ETFs, bonds, etc.)
- Optional: Date range for sentiment analysis

**Expected Outputs:**
- Processed asset screening results
- Social sentiment analysis report
- Continuous monitoring recommendation

**Example Invocation:**
"Screen for US semiconductor stocks with P/E under 20 and positive earnings revisions, then analyze Twitter sentiment from the past quarter."

## Workflow Description

### Stage 1: Asset Screening (mx-stocks-screener)
- **Input**: Natural language query specifying screening criteria and target asset class
- **Processing**: Multi-dimensional filtering across technical, fundamental, and sentiment indicators
- **Output**: CSV file containing qualified assets with metadata
- **Hand-off**: Dataset ready for transformation and analysis

The screening results provide the asset universe for subsequent analysis stages, with each qualified security becoming a candidate for sentiment evaluation.

### Stage 2: Data Processing (csv-pipeline)
- **Input**: Raw screening results CSV
- **Processing**: Dataset transformation (filtering, aggregation, format conversion)
- **Output**: Cleaned dataset in analysis-ready format
- **Hand-off**: Structured data for SQL operations

This stage ensures the screened assets meet quality standards for database operations and eliminates irrelevant data points before sentiment correlation.

### Stage 3: SQL Analysis (duckdb-en)
- **Input**: Processed asset data file
- **Processing**: SQL queries to extract key securities and metrics
- **Output**: Refined asset list with analysis metrics
- **Hand-off**: Target securities for sentiment monitoring

The SQL stage identifies the most relevant securities from the processed dataset based on quantitative criteria, focusing the sentiment analysis on high-priority assets.

### Stage 4: Social Sentiment (social-sentiment)
- **Input**: Final asset list from SQL analysis
- **Processing**: Brand/product sentiment analysis across social platforms
- **Output**: Engagement-weighted sentiment scores and thematic analysis
- **Hand-off**: Actionable monitoring recommendations

This stage correlates quantitative screening results with qualitative social data, creating a feedback loop to refine the original screening criteria.

## Output Format

The pipeline produces a consolidated report containing:
1. **Asset Screening Summary**
   - Qualified securities count
   - Primary screening metrics
   - Data quality indicators

2. **Sentiment Correlation**
   - Engagement-weighted sentiment scores
   - Key discussion themes
   - Viral post analysis

3. **Continuous Monitoring**
   - Recommended refresh frequency
   - Alert thresholds for material changes
   - Follow-up analysis suggestions

**Continuity Fields:**
- Analysis timestamp
- Pipeline execution ID
- Asset class marker

## Best Practices

1. **Screening Optimization**
   - Combine fundamental and technical indicators for balanced selection
   - Limit initial screens to 3-5 key criteria before refinement

2. **Sentiment Correlation**
   - Align sentiment date ranges with screening period
   - Focus on brands/products with clear social presence

3. **Continuous Monitoring**
   - Establish baseline metrics during initial run
   - Schedule weekly refreshes for volatile sectors

4. **Output Utilization**
   - Use sentiment scores to validate quantitative signals
   - Prioritize assets showing alignment between fundamentals and perception

The pipeline supports iterative refinement - each cycle's output can inform adjustments to screening criteria or sentiment monitoring parameters.
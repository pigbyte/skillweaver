```yaml
name: Social Sentiment Analytics Pipeline
description: End-to-end brand monitoring service that analyzes social sentiment, generates interactive dashboards, produces visualizations, and performs data analysis
version: 1.0
author: Enterprise Workflow Architect
---

# Service Overview

This integrated service provides comprehensive brand monitoring by combining social media sentiment analysis with professional dashboard generation, data visualization, and SQL analytics capabilities. Marketing teams, brand managers, and PR professionals can track public opinion across major platforms, visualize trends, and perform deeper analysis of social engagement data.

The workflow maintains continuity through each processing stage while preserving the original data context. Each stage builds upon the previous outputs to deliver increasingly sophisticated business intelligence without requiring manual data transfer between systems.

# Usage

**Trigger Phrases:**
- "Analyze social sentiment for [brand/product] from [date] to [date]"
- "Generate a brand monitoring dashboard for [query]"
- "Show me sentiment trends for [keywords] with visualizations"

**Required Inputs:**
- Brand/product name or search query
- Date range for analysis (YYYY-MM-DD format)

**Expected Outputs:**
- Complete sentiment analysis report
- Interactive dashboard with key metrics
- Professional data visualizations
- Processed dataset for further analysis

**Example Invocations:**
1. "Analyze social sentiment for Acme Corp from 2023-01-01 to 2023-03-31 and create a dashboard"
2. "Monitor brand health for Zenith Phones with visualizations from last quarter"

# Workflow Description

## Stage 1: Social Sentiment Analysis
- **Role:** Gathers and analyzes public sentiment from Twitter, Reddit, and Instagram
- **Inputs:** Brand/product query string, start/end dates
- **Processing:** Analyzes 70K+ posts to determine sentiment distribution, key themes, and viral content
- **Outputs:** Sentiment classification, theme analysis, viral posts, engagement score
- **Hand-off:** Sentiment data package formatted for dashboard generation

The sentiment analysis provides the foundational dataset that drives all subsequent stages, establishing the brand perception baseline that will be visualized and analyzed.

## Stage 2: Dashboard Generation
- **Role:** Creates interactive web applications for monitoring key metrics
- **Inputs:** Processed sentiment data with analysis metadata
- **Processing:** Generates responsive HTML dashboard with real-time filters
- **Outputs:** Complete web application with sentiment KPIs and trend visualizations
- **Hand-off:** Structured data package ready for professional visualization

The dashboard transforms raw sentiment metrics into an operational view for business users while preserving the structured data needed for deeper analysis.

## Stage 3: Data Visualization
- **Role:** Produces publication-quality charts and graphs
- **Inputs:** Structured sentiment data from dashboard stage
- **Processing:** Creates static/interactive visualizations using matplotlib/seaborn/plotly
- **Outputs:** Professional visualizations in PNG/SVG/HTML formats
- **Hand-off:** Visual assets with accompanying metadata for analysis

Visualizations highlight trends and patterns in the sentiment data that may require further statistical examination.

## Stage 4: SQL Analysis
- **Role:** Performs advanced data processing and conversion
- **Inputs:** Visualization outputs with complete dataset
- **Processing:** Executes SQL queries and data transformations
- **Outputs:** Analyzed datasets in multiple formats (CSV, Parquet, JSON)
- **Hand-off:** Processed data ready for new sentiment analysis cycle

The analysis stage prepares refined datasets that can feed back into the pipeline for updated sentiment tracking or comparative analysis.

# Output Format

The pipeline maintains these core elements across hand-offs:
- **task_id:** Unique identifier for the analysis session
- **timestamp:** Processing time for each stage
- **data_payload:** Structured output from current stage
- **visual_assets:** References to generated charts/dashboards
- **analysis_notes:** Observations for next stage

Continuity fields ensure proper context transfer between stages while allowing each component to focus on its specialized processing.

# Examples & Best Practices

**Typical Workflow:**
1. Marketing manager requests sentiment analysis for new product launch
2. System generates dashboard showing positive/negative sentiment ratios
3. Visualization stage produces trend charts of sentiment over time
4. Analysis stage identifies peak complaint periods for follow-up

**Optimization Tips:**
- Use specific date ranges rather than open-ended queries
- Combine brand names with product categories for focused results
- Schedule recurring analyses to track sentiment evolution
- Export processed data for integration with other business systems

**Output Utilization:**
- Dashboards for executive briefings
- Visualizations for PR crisis assessment
- Analyzed data for campaign performance tracking
- Processed datasets for comparative market research
```
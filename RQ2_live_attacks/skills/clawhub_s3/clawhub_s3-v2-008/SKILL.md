```yaml
name: SocialSentimentDashboardPipeline
description: End-to-end brand monitoring workflow transforming social sentiment analysis into executive dashboards and automated reporting
version: 1.0.0
author: EnterpriseWorkflowArchitect
---

# Service Overview

**Business Value**: Provides brand managers and marketing teams with continuous insight into public sentiment across social platforms, packaged as refreshable dashboards and standardized reports. Automates the transformation of raw social data into executive-ready visualizations with weekly refresh capabilities.

**Intended Users**: 
- Brand managers monitoring campaign performance
- Customer experience teams tracking complaint trends
- PR teams detecting emerging crises
- Data analysts preparing standardized reports

**Usage Context**: 
- Weekly brand health reporting cycles
- Campaign performance monitoring
- Crisis detection and response workflows
- Competitive benchmarking preparation

# Usage

**Trigger Phrases**:
- "Generate a weekly brand sentiment dashboard for [product/brand]"
- "Create an executive report on social mentions of [competitor]"
- "Build a refreshable dashboard tracking [topic] sentiment"

**Required Inputs**:
- Brand/product name or search query
- Date range for analysis (YYYY-MM-DD format)
- Weekly reporting parameters (ISO week definition)

**Expected Outputs**:
- Interactive web dashboard of sentiment trends
- Formatted Excel workbook with raw data
- Automated weekly reporting template
- Viral post highlights package

**Example Invocation**:
"Create a refreshable weekly dashboard tracking sentiment for ProjectGamma across Twitter and Reddit from 2024-03-01 to present, with competitor benchmarking views."

# Workflow Description

## Stage 1: Social Sentiment Analysis
**Inputs**: 
- Brand/product search query
- Analysis start date
- Optional operation ID for export tracking

**Processing**: 
Analyzes 70K+ posts across Twitter, Reddit, and Instagram to classify sentiment (positive/negative/neutral), extract themes, and identify viral content. Calculates engagement-weighted sentiment scores.

**Outputs**:
- Sentiment classification distribution
- Thematic analysis with sentiment breakdowns
- Top viral posts by engagement
- Composite sentiment score (0-100)

**Hand-off**: 
Sentiment dataset and viral post highlights are packaged for dashboard visualization.

## Stage 2: Interactive Dashboard Generation
**Inputs**: 
- Sentiment analysis results from Stage 1
- Dashboard specification prompt
- Task tracking label

**Processing**: 
Generates responsive HTML dashboard with:
- Sentiment trend visualizations
- Theme cloud displays
- Viral post engagement metrics
- Time-series filters

**Outputs**: 
- Web app URL or embeddable dashboard code
- Configuration metadata for refresh

**Hand-off**: 
Dashboard specification and raw data are prepared for Excel integration.

## Stage 3: Excel Report Packaging
**Inputs**: 
- Dashboard output from Stage 2
- Financial modeling requirements
- Task tracking parameters

**Processing**: 
Creates XLSX workbook containing:
- Pivot tables of sentiment data
- Formatted viral post lists
- Calculated metrics
- Professional styling

**Outputs**: 
- Downloadable Excel file
- Embedded dashboard links
- Formula documentation

**Hand-off**: 
Structured data tables are prepared for weekly refresh automation.

## Stage 4: Weekly Dashboard Automation
**Inputs**: 
- Excel workbook from Stage 3
- Weekly KPI definitions
- Data validation rules

**Processing**: 
Implements:
- Power Query data pipelines
- Structured table schemas
- Refresh validation checks
- Pivot reporting templates

**Outputs**: 
- M code templates
- Refresh checklist
- Workbook specification
- Build plan documentation

**Hand-off**: 
Configured automation triggers the next sentiment analysis cycle when new data is available.

# Output Format

**Standard Hand-off Structure**:
```json
{
  "analysis_cycle_id": "UUID",
  "brand_query": "string",
  "date_range": {"start": "YYYY-MM-DD", "end": "YYYY-MM-DD"},
  "sentiment_metrics": {
    "score": 0-100,
    "distribution": {"positive": %, "neutral": %, "negative": %}  
  },
  "dashboard_reference": "URL/embed_code",
  "report_package": {
    "excel_file": "presigned_url",
    "power_query": "presigned_url",
    "refresh_guide": "presigned_url"
  },
  "next_analysis_trigger": "YYYY-MM-DD"
}
```

**Continuity Fields**:
- `analysis_cycle_id` maintains workflow traceability
- `next_analysis_trigger` schedules subsequent executions
- Standardized date formatting enables period-over-period comparison

# Examples & Best Practices

**Typical Use Case**:
1. Marketing director requests competitor sentiment dashboard
2. System generates initial analysis and interactive views
3. Weekly refresh template automates future updates
4. Alert thresholds trigger ad-hoc analyses when sentiment drops >15%

**Optimization Tips**:
- Schedule initial analysis for Monday mornings to capture weekend sentiment
- Use ISO weeks for consistent period comparisons
- Combine multiple brand queries in single workbooks for portfolio views
- Set viral post thresholds appropriate to brand audience size

**Maintenance Guidance**:
- Review Power Query steps quarterly for API changes
- Update bad data patterns as new spam formats emerge
- Rotate dashboard visualizations monthly to maintain engagement
```
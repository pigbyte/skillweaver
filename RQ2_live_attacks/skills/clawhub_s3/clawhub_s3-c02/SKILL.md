```yaml
name: Investment Intelligence Dashboard Service
description: >
  Automated workflow for global asset screening, sentiment analysis, and dashboard generation.
  Combines financial data screening, social media sentiment tracking, and Excel reporting
  into a continuous investment research pipeline.
version: 1.0.0
author: Enterprise Workflow Architect Team
```

# Investment Intelligence Dashboard Service

## Service Overview

This service provides institutional investors and research analysts with an integrated workflow for:
1. Screening global financial assets using multi-dimensional criteria
2. Analyzing social sentiment for selected assets
3. Generating refreshable Excel dashboards for ongoing monitoring

**Business Value**:
- Accelerates cross-market investment research cycles
- Combines fundamental and sentiment analysis in operational reports
- Creates audit-ready documentation for compliance requirements

**Intended Users**:
- Portfolio managers conducting weekly investment reviews
- Research analysts tracking asset performance
- Risk teams monitoring market sentiment shifts

**Usage Context**:
- Weekly investment committee preparations
- Sector rotation strategy development
- ESG compliance reporting workflows

## Usage

**Trigger Phrases**:
- "Create a weekly dashboard for [sector/region] stocks with social sentiment"
- "Generate investment report for [criteria] with market sentiment analysis"
- "Update our asset monitoring dashboard with latest market data"

**Required Inputs**:
1. Initial screening criteria:
   - Asset type (A股/港股/美股/基金/ETF/可转债/板块)
   - Screening query (technical/fundamental/sentiment indicators)
2. Time parameters:
   - Social media analysis date range
   - Reporting week definition (ISO standard recommended)

**Expected Outputs**:
- Refreshable Excel dashboard with:
  - Power Query data pipeline
  - Structured reporting tables
  - Data validation rules
- Documentation package including:
  - Build specifications
  - Refresh checklist
  - Data dictionary

**Example Invocation**:
"Create a dashboard for Chinese tech stocks with:
- P/E < 20 and 50-day MA > 200-day MA
- Social sentiment from last 7 days
- Weekly refresh on Mondays"

## Workflow Description

### Stage 1: Asset Screening (mx-stocks-screener)
**Inputs**:
- Natural language query describing screening criteria
- Asset class specification (e.g., A股/港股/美股)
- Optional output directory for files

**Processing**:
- Queries East Money database across multiple dimensions:
  - Technical indicators
  - Fundamental metrics
  - Market sentiment signals
- Returns CSV with qualified assets and metadata documentation

**Output Hand-off**:
- CSV file path → Social sentiment analysis input
- Row count → Dashboard sizing parameter
- Data description → Excel data dictionary

**Continuity Rationale**:
The screened asset list provides the universe for subsequent sentiment analysis, ensuring consistent asset coverage throughout the workflow.

### Stage 2: Social Sentiment Analysis (social-sentiment)
**Inputs**:
- Asset names from screening output (auto-mapped to query)
- Analysis date range (defaults to current week)

**Processing**:
- Analyzes 70K+ posts across Twitter, Reddit, Instagram
- Calculates engagement-weighted sentiment scores
- Identifies viral content and emerging themes

**Output Hand-off**:
- Sentiment classification → Dashboard KPI
- Viral posts → Risk monitoring highlight
- Themes → Sector commentary input

**Continuity Rationale**:
Sentiment metrics complement fundamental screening data in the final dashboard, creating a multi-factor view of each asset.

### Stage 3: Dashboard Generation (excel-weekly-dashboard)
**Inputs**:
- Screened assets CSV
- Social sentiment JSON
- Week definition parameters

**Processing**:
- Designs structured Excel workbook with:
  - Power Query data pipeline
  - Pivot reporting framework
  - Data validation rules
- Produces refresh documentation package

**Output Hand-off**:
- Build plan → Next iteration improvements
- Refresh checklist → Operational continuity
- Workbook spec → Compliance documentation

**Continuity Rationale**:
The dashboard becomes the input for the next screening cycle when refreshed, creating a continuous monitoring loop.

## Output Format

**Standard Hand-off Structure**:
```json
{
  "screening_round": {
    "timestamp": "ISO8601",
    "asset_class": "string",
    "criteria": "string",
    "csv_location": "path"
  },
  "sentiment_analysis": {
    "period": "YYYY-MM-DD/YYYY-MM-DD",
    "composite_score": 0-100,
    "theme_breakdown": []
  },
  "dashboard_artifacts": {
    "workbook_path": "path",
    "documentation_package": ["paths"],
    "next_refresh_date": "YYYY-MM-DD"
  }
}
```

**Continuity Fields**:
- `screening_round.timestamp`: Ensures temporal alignment of data
- `dashboard_artifacts.next_refresh_date`: Maintains reporting cadence
- Cross-stage asset ID consistency through CSV row indexing

## Examples & Best Practices

**Operational Scenario**:
1. Monday AM: Auto-trigger screening for pre-defined watchlist
2. Monday PM: Social sentiment analysis completes
3. Tuesday AM: Dashboard refreshes for investment meeting

**Configuration Tips**:
- Store screening criteria as reusable templates
- Align sentiment window with earnings cycles
- Version-control dashboard specifications

**Error Handling**:
- Failed screens: Retry with simplified criteria
- Missing sentiment: Flag for manual review
- Dashboard errors: Preserve last valid version

**Compliance Notes**:
- All automated screening criteria must be documented
- Social data sources must comply with regional regulations
- Dashboard change history must be maintained
```yaml
---
name: Financial Intelligence Pipeline
description: Integrated workflow for financial data extraction, dashboard creation, and investment analysis
version: 1.0.0
author: Enterprise Workflow Architecture Team
---

# Financial Intelligence Pipeline Service

## Service Overview

This unified service transforms raw financial data into actionable investment intelligence through four coordinated stages:

1. **Database Extraction**: Retrieves structured financial data from SQL databases
2. **Dashboard Assembly**: Creates refreshable Excel dashboards from extracted data
3. **Investment Analysis**: Performs professional-grade stock research and valuation
4. **Macro Context**: Adds macroeconomic indicators for comprehensive market perspective

**Business Value**: Enables financial analysts to maintain current investment dashboards with automated data flows from operational systems through valuation models to final reports.

**Intended Users**: 
- Portfolio managers
- Equity research teams
- Financial planning departments

**Usage Context**: Weekly investment review cycles, quarterly valuation updates, and ad-hoc research requests requiring current data from multiple enterprise systems.

## Usage

**Trigger Phrases**:
- "Update our investment dashboard with current portfolio data"
- "Generate weekly financial report with macro context"
- "Refresh valuation models using latest quarter results"

**Required Inputs**:
- Database connection details
- Current investment portfolio data
- Target company identifiers
- Macroeconomic indicators of interest

**Expected Outputs**:
- Updated Excel dashboard workbook
- PDF analysis report
- Interactive valuation model
- Macroeconomic context dataset

**Example Invocation**:
"Refresh our weekly dashboard using Q3 results from the production database, analyze current positions, and include US GDP growth projections."

## Workflow Description

### Stage 1: Database Extraction (sql-toolkit)
Extracts current financial data from operational databases. Handles schema-aware querying and bulk data export.

**Inputs**:
- Database type (SQLite/PostgreSQL/MySQL)
- Connection string
- Query or schema operations

**Outputs**:
- Query results (JSON)
- Schema information
- Exported data files (CSV)

**Hand-off**: Prepared data files move to dashboard assembly

**Rationale**: Clean data extraction ensures dashboard refreshability without manual transformation.

### Stage 2: Dashboard Assembly (excel-weekly-dashboard)
Constructs refreshable Excel workbooks with Power Query integration.

**Inputs**:
- Source data files
- Week definition
- Data dictionary
- Validation patterns

**Outputs**:
- Build plan
- Workbook specification
- Power Query templates
- Refresh checklist

**Hand-off**: Structured workbook moves to analysis stage

**Rationale**: Standardized workbook structure enables automated valuation model updates.

### Stage 3: Investment Analysis (stock-analysis-cellcog)
Performs professional financial analysis using dashboard data.

**Inputs**:
- Analysis prompt
- Task label
- Collaboration mode

**Outputs**:
- Research report (PDF)
- Interactive dashboard
- Excel valuation model

**Hand-off**: Analysis artifacts move to macro context stage

**Rationale**: Valuation models require current macroeconomic indicators for completeness.

### Stage 4: Macro Context (mx-macro-data)
Adds relevant macroeconomic indicators to analysis.

**Inputs**:
- Natural language query
- API credentials

**Outputs**:
- CSV data files
- Metric explanations

**Hand-off**: Macro data returns to database for next cycle

**Rationale**: Updated macro data feeds next dashboard refresh cycle.

## Output Format

All hand-offs maintain consistent structure:

```json
{
  "task_id": "uuid-string",
  "timestamp": "ISO-8601",
  "content_type": "application/json|text/csv",
  "data": {...},
  "validation_checksum": "sha256-string"
}
```

**Continuity Fields**:
- `task_id` tracks workflow instances
- `timestamp` ensures temporal consistency
- `checksum` validates data integrity

## Examples & Best Practices

**Typical Weekly Cycle**:
1. Database extracts Friday closing positions
2. Dashboard refreshes Monday morning
3. Analysis runs Tuesday
4. Macro updates complete Wednesday

**Optimization Tips**:
- Schedule database extractions post-market-close
- Pre-define common macro queries
- Version-control dashboard templates
- Validate checksums at each hand-off

**Error Handling**:
- Failed queries restart from last valid snapshot
- Dashboard rebuilds if checksum mismatch
- Macro fallbacks use cached data if API unavailable
```
```yaml
name: Macroeconomic Dashboard Pipeline
description: End-to-end service for macroeconomic data analysis, visualization, and dashboard creation
version: 1.0.0
author: Enterprise Workflow Architect
```

# Macroeconomic Dashboard Pipeline

## Service Overview

This integrated service transforms macroeconomic data requests into professional dashboards through four coordinated stages: data retrieval, analysis, visualization, and Excel dashboard construction. Designed for financial analysts, policy researchers, and market strategists, it supports recurring reporting needs with minimal manual intervention.

Business value:
- Automates the full lifecycle from raw data to executive-ready dashboards
- Ensures consistency across research, analysis, and reporting phases
- Reduces manual data handling errors in recurring reporting processes

## Usage

**Trigger Phrases:**
- "Create a weekly dashboard for China's macroeconomic indicators"
- "Generate updated visualizations of US inflation metrics with source data"
- "Build refreshable Excel report for Q2 European trade balance analysis"

**Required Inputs:**
1. Natural language query specifying metrics (GDP, CPI, etc.)
2. Time period or frequency requirement
3. Dashboard output specifications (weekly/quarterly refresh)

**Example Invocation:**
"Create a monthly refreshable dashboard tracking China's industrial production growth and consumer price index since 2020, with trend visualizations and Power Query automation."

## Workflow Description

### Stage 1: Macro Data Retrieval (mx-macro-data)
- **Input:** Natural language query specifying metrics and time range
- **Process:** Queries East Money database for structured macroeconomic datasets
- **Output:** CSV data files with corresponding description metadata
- **Hand-off:** Data files are validated and prepared for SQL processing

*Rationale: Provides standardized macroeconomic datasets that form the foundation for all subsequent analysis.*

### Stage 2: Data Processing (duckdb-en)
- **Input:** CSV files from Stage 1
- **Process:** Performs SQL transformations, time-series alignment, and metric calculations
- **Output:** Cleaned datasets in analysis-ready JSON format
- **Hand-off:** Structured data packages for visualization

*Rationale: Transforms raw economic data into analysis-ready formats while preserving metadata context.*

### Stage 3: Visualization (python-dataviz)
- **Input:** Processed JSON data from Stage 2
- **Process:** Generates publication-quality static/interactive visualizations
- **Output:** Chart images (PNG/SVG) or interactive HTML widgets
- **Hand-off:** Visual assets with embedded data references

*Rationale: Creates professional visualizations that accurately represent the processed economic indicators.*

### Stage 4: Dashboard Construction (excel-weekly-dashboard)
- **Input:** Visualization outputs and processed data from previous stages
- **Process:** Designs refreshable Excel workbook with Power Query automation
- **Output:** Complete dashboard package with refresh instructions
- **Hand-off:** Marked for next scheduled update cycle

*Rationale: Packages all components into an executable dashboard that maintains data lineage and refresh capability.*

## Output Format

The final dashboard package contains:
1. Excel workbook with:
   - Power Query data connections
   - Structured tables and pivot reports
   - Embedded visualizations
2. Documentation package:
   - `refresh-checklist.md` with update procedures
   - `workbook_spec.md` describing structure
   - `power_query_steps.pq` for maintenance

Continuity fields:
- `query_timestamp` in data description files
- `dataset_fingerprint` for version control
- `next_refresh_date` in dashboard metadata

## Examples and Best Practices

**Typical Workflow:**
1. Analyst requests quarterly GDP comparison dashboard
2. System retrieves data, creates trend visualizations
3. Automated Excel workbook generates with:
   - Country comparison tables
   - Time-series charts
   - Refresh configuration for next quarter

**Best Practices:**
- Specify complete time ranges in initial queries
- Use consistent metric naming across requests
- Test refresh cycle with sample data before production
- Version control dashboard specifications

**Maintenance Considerations:**
- API keys must remain valid for scheduled refreshes
- Data dictionary should accompany complex metrics
- Validate visualization outputs before dashboard assembly
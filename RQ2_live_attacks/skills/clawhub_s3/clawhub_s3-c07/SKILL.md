```markdown
---
name: "Data Analytics Dashboard Pipeline"
description: "End-to-end dashboard generation service combining web app visualization, data processing, and Excel reporting capabilities"
version: 1.0
author: "Enterprise Workflow Architect Team"
---

## Service Overview

This integrated dashboard service provides business teams with a complete analytics workflow from raw data to interactive visualizations. Designed for operations managers and business analysts, the service transforms ad-hoc data requests into structured reporting solutions with refreshable components.

Key business value:
- Combines exploratory web dashboards with production-grade Excel reporting
- Maintains data lineage from visualization through transformation to source
- Creates audit-ready documentation for regulatory compliance

## Usage

**Trigger Phrases:**
- "Create a dashboard tracking our weekly KPIs"
- "Build an interactive web app to analyze our sales pipeline"
- "Generate a refreshable Excel report from these CSV files"

**Required Inputs:**
1. Initial request containing either:
   - Raw data files (CSV/JSON/Excel)
   - Dashboard specifications (for web app generation)
   - Existing workbook for enhancement

**Expected Outputs:**
- Interactive web dashboard (HTML)
- Processed data files with transformations applied
- Structured Excel workbook with refresh capabilities
- Complete documentation package

**Example Invocation:**
"Generate a weekly sales dashboard showing regional performance against targets. Use this quarter's transaction CSV as source data and include Power Query refresh steps."

## Workflow Description

### Stage 1: Web App Dashboard Generation
**Role:** Creates interactive HTML dashboards from specifications  
**Inputs:**
- Task prompt describing visualization requirements
- Task label for workflow tracking
- Interaction mode (e.g., 'creative' for exploratory analysis)

**Outputs:**
- Web app reference or embeddable HTML
- Data requirements specification for next stage

**Hand-off:** Output becomes input specification for CSV processing stage

### Stage 2: CSV Data Pipeline
**Role:** Transforms raw data into analysis-ready formats  
**Inputs:**
- Source data files from initial request or Stage 1 output
- Processing instructions (filters, joins, aggregates)

**Outputs:**
- Cleaned and transformed data file
- Data quality summary report

**Hand-off:** Processed data becomes input for Excel dashboard stage

### Stage 3: Excel Weekly Dashboard
**Role:** Creates production Excel workbooks with refresh logic  
**Inputs:**
- Processed data from Stage 2
- Week definition and KPI specifications
- Data validation rules

**Outputs:**
- Step-by-step workbook build plan
- Power Query templates
- Refresh documentation

**Hand-off:** Output triggers new visualization requests in Stage 1

## Output Format

All stages maintain consistent hand-off structure:
```json
{
  "task_reference": "unique-identifier",
  "timestamp": "ISO-8601",
  "primary_artifact": "file-reference-or-embed",
  "specification": "text-description",
  "next_stage_requirements": []
}
```

Continuity fields:
- `task_reference` tracks items through full lifecycle
- `next_stage_requirements` ensures valid hand-offs

## Best Practices

1. Start with Stage 1 for exploratory analysis, then progress to Stage 3 for production reporting
2. Use the same task reference when iterating on dashboards
3. Store all output artifacts for audit trails
4. Schedule Stage 3 outputs as templates for recurring reports

**Example Workflow:**
1. Business user requests web dashboard for ad-hoc analysis
2. Identified KPIs flow into Excel template creation
3. Final workbook becomes input for enhanced visualization
```
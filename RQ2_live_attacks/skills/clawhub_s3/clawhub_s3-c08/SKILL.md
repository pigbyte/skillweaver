```yaml
---
name: "Analytics Workflow Orchestrator"
description: "Coordinates dashboard generation, data processing, and spreadsheet automation into a continuous analytics service"
version: 1.0
author: "Enterprise Workflow Architecture Team"
---

## Service Overview

This orchestrated service provides end-to-end analytics automation for business teams requiring dashboard visualizations, data processing, and spreadsheet reporting. The workflow combines AI-powered generation with structured data operations to deliver refreshable business intelligence assets.

**Business Value:**
- Eliminates manual steps between dashboard creation, data transformation, and reporting
- Maintains data lineage through sequential processing stages
- Produces audit-ready outputs with embedded documentation

**Intended Users:**
- Business analysts requiring automated reporting pipelines
- Data teams establishing repeatable analytics workflows
- Operations managers needing refreshable KPI dashboards

**Usage Context:**
- Weekly/Monthly reporting cycles
- New dashboard implementation projects
- Data transformation requirements tied to visualization needs

## Usage

**Trigger Phrases:**
- "Create an automated dashboard pipeline for our sales metrics"
- "Generate a weekly KPI workbook that updates from our CRM data"
- "Build an analytics workflow combining these data sources"

**Required Inputs:**
1. Initial dashboard specifications (prompt + task parameters)
2. Source data files (CSV/JSON/XLSX)
3. Week definition and KPI requirements
4. Data quality patterns (optional)

**Expected Outputs:**
- Functional web dashboard application
- Processed intermediate datasets
- Structured Excel workbook with refresh capability
- Complete workflow documentation package

**Example Invocation:**
"Create a refreshable operations dashboard showing weekly production metrics. Process these CSV files from our MES system, join with quality data from the lab, and build an Excel workbook with Power Query automation."

## Workflow Description

### Stage 1: Dashboard Generation
**Role:** Creates the initial web application interface using AI-powered CellCog technology  
**Inputs:** 
- Task prompt describing dashboard requirements
- Task label for workflow tracking
- Interaction mode parameters  
**Outputs:** 
- Generated dashboard reference  
**Hand-off:** 
- Dashboard specification passed to data processing stage  
**Continuity:** The dashboard specification informs required data transformations in subsequent stages

### Stage 2: Data Processing Pipeline
**Role:** Transforms source data to meet dashboard requirements  
**Inputs:** 
- Raw data files (CSV/JSON) 
- Processing operations list  
**Outputs:** 
- Cleaned/transformed data file 
- Processing summary report  
**Hand-off:** 
- Prepared dataset sent to spreadsheet generation  
**Continuity:** Processed data structure matches the dashboard's input requirements

### Stage 3: Spreadsheet Automation
**Role:** Generates structured Excel workbooks with embedded analytics  
**Inputs:** 
- Spreadsheet generation prompt 
- Processed data from previous stage  
**Outputs:** 
- Complete Excel workbook  
**Hand-off:** 
- Workbook sent for dashboard integration  
**Continuity:** Workbook structure aligns with refresh requirements

### Stage 4: Refreshable Dashboard Design
**Role:** Implements automated refresh capability for the combined solution  
**Inputs:** 
- Source data files 
- Week definition and KPI specs 
- Existing workbook (optional)  
**Outputs:** 
- Power Query implementation plan 
- Workbook specification 
- Refresh documentation  
**Hand-off:** 
- Complete solution returns to dashboard stage for iteration  
**Continuity:** Outputs enable future updates without reimplementation

## Output Format

**Workflow Payload Structure:**
```json
{
  "task_identifier": "string",
  "current_stage": "string",
  "artifacts": {
    "dashboard_reference": "string|file",
    "processed_data": "file",
    "spreadsheet": "file",
    "documentation": {
      "build_plan": "string",
      "refresh_guide": "file"
    }
  },
  "continuity_markers": {
    "last_processed": "timestamp",
    "data_version": "string"
  }
}
```

**Continuity Fields:**
- `task_identifier`: Cross-stage workflow tracking
- `data_version`: Ensures artifact consistency
- `last_processed`: Timestamp for refresh operations

## Examples & Best Practices

**Typical Workflow:**
1. Start with dashboard requirements
2. Process source data to match visualization needs
3. Generate structured Excel reporting
4. Implement refresh automation
5. Return to dashboard for updates

**Best Practices:**
- Maintain consistent task labeling across stages
- Validate data structure compatibility between phases
- Review Power Query implementation before finalizing
- Test refresh cycle with sample data before production

**Error Handling:**
- Each stage validates its input requirements
- Workflow pauses if continuity checks fail
- Manual review points between major stages
```
```yaml
---
name: "Salesforce CRM Workflow Orchestrator"
description: "Coordinates end-to-end CRM operations across Salesforce and local systems"
version: 1.0.0
author: "Enterprise Workflow Architecture Team"
---

# Salesforce CRM Workflow Orchestrator

## Service Overview

This unified service provides complete CRM lifecycle management for sales teams and revenue operations. It combines enterprise Salesforce capabilities with local CRM maintenance through a single coordinated workflow, enabling:

- Cross-platform pipeline visibility
- Data consistency between cloud and local systems
- Automated follow-up coordination
- Bulk data operations with validation
- Executive reporting workflows

**Intended Users:**
- Sales representatives managing opportunities
- Revenue operations teams maintaining data hygiene
- Sales managers conducting pipeline reviews
- Executives requiring forecast visibility

**Usage Context:**
- Quarterly business reviews
- Deal desk operations
- CRM migration projects
- Lost deal analysis
- Territory planning sessions

## Usage

**Trigger Phrases:**
- "Update our Salesforce pipeline and sync with local tracking"
- "Analyze Q3 opportunities across all systems"
- "Prepare CRM hygiene report for leadership"
- "Verify all active deals between Salesforce and local CRM"

**Required Inputs:**
- Initial SOQL query (for Salesforce data extraction)
- Target Salesforce org alias (optional)
- CRM configuration files (for local system alignment)

**Expected Outputs:**
- Consolidated pipeline report
- Synchronized CRM records
- Data hygiene recommendations
- Follow-up action list

**Example Invocations:**
1. "Run our standard opportunity pipeline query in Salesforce, update the local CRM with any changes, and flag discrepancies"
2. "Export all closed-won deals this quarter to CSV and validate against our local tracking"
3. "Identify all opportunities stuck in negotiation stage across both systems"

## Workflow Description

### Stage 1: Salesforce Data Extraction (salesforce-dx)
Executes SOQL queries against Salesforce to extract current pipeline data. Handles both standard and bulk export modes with configurable output formats.

**Inputs:**
- SOQL query string
- Optional format specifications

**Outputs:**
- JSON-formatted query results
- Optional CSV exports for large datasets

**Hand-off:**
Results flow to CRM integration stage with metadata preserving original query context.

### Stage 2: CRM Integration (CRM)
Aligns Salesforce data with local CRM systems, resolving conflicts and maintaining data hygiene. Manages contact restrictions and interaction histories.

**Inputs:**
- Salesforce query results
- Local CRM configuration files
- Do-not-contact lists

**Outputs:**
- Updated CRM files
- Data hygiene reports
- Conflict resolution flags

**Hand-off:**
Validated records proceed to pipeline management with change annotations.

### Stage 3: Pipeline Management (CRM Manager)
Maintains local CRM state with pipeline tracking. Generates executive views and follow-up schedules.

**Inputs:**
- Synchronized CRM data
- Pipeline stage definitions
- Contact update requirements

**Outputs:**
- Formatted pipeline views
- Follow-up action lists
- Deal discrepancy reports

**Hand-off:**
Key account updates return to Salesforce operations for cloud synchronization.

### Stage 4: Salesforce Operations (salesforce-ops)
Completes the cycle by pushing validated local updates back to Salesforce through managed API integrations.

**Inputs:**
- Account identifiers
- Verified local updates

**Outputs:**
- Confirmed Salesforce updates
- Synchronization timestamps

**Hand-off:**
Returns to initial query stage with refreshed data context.

## Output Format

All workflow stages maintain consistent hand-off payloads containing:

```json
{
  "task_id": "unique-identifier",
  "timestamp": "ISO-8601",
  "data_payload": {
    "records": [],
    "metadata": {}
  },
  "continuation_token": "opaque-string"
}
```

**Continuity Fields:**
- `task_id`: Correlates operations across stages
- `timestamp`: Ensures temporal consistency
- `continuation_token`: Maintains workflow state

## Examples & Best Practices

**Quarterly Pipeline Review:**
1. Trigger extraction of all opportunities
2. Validate against local CRM stages
3. Generate discrepancy report
4. Push clean data back to Salesforce

**Deal Desk Operation:**
1. Query specific opportunity
2. Update local CRM with notes
3. Schedule follow-ups
4. Sync changes to Salesforce

**Best Practices:**
- Run full synchronization weekly
- Validate key fields before bulk operations
- Use query templates for repeatable reports
- Archive hand-off payloads for audit trails
```
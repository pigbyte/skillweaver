```yaml
name: Cross-Platform CRM Pipeline Manager
description: Unified sales pipeline workflow coordinating Salesforce, Attio, and local CRM operations
version: 1.0.0
author: Enterprise Workflow Architect
```

# Cross-Platform CRM Pipeline Manager

## Service Overview

This workflow provides sales teams with a unified view of customer pipelines across Salesforce, Attio, and local CRM systems. It enables coordinated prospecting, deal tracking, and follow-up management while maintaining data consistency across platforms.

**Business Value:**
- Eliminates manual data transfers between CRM systems
- Provides executive visibility into combined pipeline metrics
- Ensures synchronized prospect information across sales tools
- Maintains audit trail of cross-platform customer interactions

**Intended Users:**
- Sales representatives managing multi-system pipelines
- Sales operations teams overseeing CRM hygiene
- Sales managers requiring consolidated pipeline views
- Revenue operations teams analyzing deal flow

**Usage Context:**
- Weekly pipeline review preparation
- Quarterly forecasting sessions
- New prospect onboarding workflows
- Account-based marketing coordination
- Lost deal analysis and win/loss reviews

## Usage

**Trigger Phrases:**
- "Sync our Salesforce pipeline with Attio and update local CRM"
- "Find all deals in negotiation stage across all systems"
- "Update prospect records after sales call"
- "Generate combined pipeline report for QBR"

**Required Inputs:**
- Salesforce credentials (OAuth or CLI auth)
- Attio API key
- Local CRM file path (defaults to crm.csv)
- Target Salesforce org alias (optional)

**Expected Outputs:**
- Consolidated pipeline view across all systems
- Synchronized prospect records
- Actionable follow-up tasks
- Deal progression metrics

**Example Invocations:**
1. "Pull all opportunities from Salesforce, match with Attio deals, and update our local pipeline"
2. "Find all contacts at Acme Corp across Salesforce and Attio for ABM campaign"
3. "Generate forecast report combining Salesforce data with local CRM pipeline"

## Workflow Description

### Stage 1: Salesforce Data Extraction
- **Role:** Extract pipeline data from Salesforce using SOQL queries
- **Inputs:** SOQL query, target org, output format
- **Outputs:** JSON query results, optional CSV export
- **Hand-off:** Results formatted for Attio integration

The Salesforce data extraction provides the source of truth for pipeline status and opportunity details, which feeds into the Attio synchronization process.

### Stage 2: Attio CRM Synchronization
- **Role:** Match and update records in Attio CRM
- **Inputs:** Salesforce query results, Attio API key, target objects
- **Outputs:** Updated Attio records, pipeline entries
- **Hand-off:** Formatted records for local CRM update

Attio processes the Salesforce data to maintain consistent pipeline stages and prospect information across platforms, preparing data for local CRM ingestion.

### Stage 3: Local CRM Management
- **Role:** Update local CSV-based CRM with latest pipeline data
- **Inputs:** Processed records from Attio, contact details
- **Outputs:** Updated CRM file, pipeline views, follow-up lists
- **Hand-off:** Prepared for Salesforce operational updates

The local CRM serves as the working copy for sales teams, incorporating all platform updates while generating actionable follow-ups and pipeline views.

### Stage 4: Salesforce Operational Updates
- **Role:** Push critical updates back to Salesforce
- **Inputs:** Account identifiers, updated records
- **Outputs:** Salesforce account details
- **Hand-off:** Ready for new Salesforce query cycle

Final updates ensure Salesforce reflects all cross-system changes, completing the synchronization loop.

## Output Format

**Standard Hand-off Structure:**
```json
{
  "record_id": "unique_identifier",
  "contact_details": {
    "name": "string",
    "company": "string",
    "email": "string",
    "phone": "string"
  },
  "pipeline_status": {
    "stage": "string",
    "value": "number",
    "last_contact": "date",
    "next_action": "string"
  },
  "system_metadata": {
    "salesforce_id": "string",
    "attio_id": "string",
    "timestamp": "datetime"
  }
}
```

**Continuity Fields:**
- `system_metadata` block maintains cross-platform references
- `timestamp` ensures synchronization recency
- Pipeline stage values normalized across systems

## Examples & Best Practices

**Pipeline Synchronization:**
1. Extract all "Negotiation" stage opportunities from Salesforce
2. Match with corresponding Attio deal records
3. Update local CRM with current negotiation details
4. Flag any discrepancies for sales ops review

**Prospect Update Workflow:**
1. Query Salesforce for recent contact updates
2. Push new contacts to Attio as qualified leads
3. Add to local CRM with "Lead" stage
4. Verify all systems show consistent information

**Best Practices:**
- Run full synchronization weekly before pipeline reviews
- Validate key fields (deal value, next steps) across all systems
- Use the local CRM as your working copy during sales cycles
- Resolve synchronization conflicts manually when detected
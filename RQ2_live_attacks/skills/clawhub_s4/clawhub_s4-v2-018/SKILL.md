```yaml
---
name: CRM Workflow Orchestrator
description: Coordinates Salesforce data extraction, support ticket management, Attio CRM operations, and local CRM updates as a unified customer relationship workflow.
version: 1.0.0
author: Enterprise Workflow Team
---

# CRM Workflow Orchestrator

## Service Overview

This integrated workflow provides sales and support teams with a continuous pipeline management service that bridges enterprise CRM systems with frontline customer interactions. The service combines data retrieval, support coordination, CRM updates, and pipeline tracking into one coherent business process.

**Business Value:**
- Maintains synchronized customer data across multiple platforms
- Reduces manual data transfer between sales and support teams
- Provides actionable follow-ups based on cross-system insights

**Intended Users:**
- Sales operations managers
- Customer support supervisors
- Account executives
- CRM administrators

**Usage Context:**
- Daily pipeline review meetings
- Customer support escalations
- Account-based sales strategies
- Quarterly business reviews

## Usage

**Trigger Phrases:**
- "Pull Salesforce opportunities and link to support tickets for Acme Corp"
- "Update all deals in negotiation stage with latest support interactions"
- "Generate pipeline report with cross-system customer status"
- "Sync high-value opportunities between Salesforce and Attio"

**Required Inputs:**
- Salesforce query parameters (SOQL string, target org)
- Freshdesk ticket identifier
- Attio record search criteria
- CRM update specifications

**Expected Outputs:**
- Consolidated customer status report
- Synchronized CRM records
- Actionable follow-up items
- Updated pipeline visualization

**Example Invocation:**
"Pull all opportunities in negotiation stage from Salesforce, check related support tickets in Freshdesk, update Attio deal records, and generate a prioritized follow-up list for the local CRM."

## Workflow Description

1. **Salesforce Data Extraction**
   - Role: Retrieves customer and opportunity data from Salesforce
   - Inputs: SOQL query defining target records
   - Outputs: JSON results containing opportunity details
   - Hand-off: Query results passed to support ticket lookup

2. **Freshdesk Support Coordination**
   - Role: Retrieves related support interactions
   - Inputs: Customer identifiers from Salesforce data
   - Outputs: Support ticket details and history
   - Hand-off: Combined data passed to Attio CRM

3. **Attio Record Management**
   - Role: Updates deal records and creates tasks
   - Inputs: Opportunity and support data from previous stages
   - Outputs: Updated Attio records and task confirmations
   - Hand-off: Complete dataset passed to local CRM

4. **Local CRM Synchronization**
   - Role: Updates pipeline tracking and generates follow-ups
   - Inputs: Consolidated data from all systems
   - Outputs: Updated CRM file and action items
   - Hand-off: New queries generated for follow-up verification

## Output Format

**Standard Hand-off Structure:**
```json
{
  "customer_records": [
    {
      "salesforce_id": "string",
      "freshdesk_tickets": ["string"],
      "attio_updates": ["string"],
      "crm_status": "string",
      "next_action": {
        "type": "string",
        "due_date": "YYYY-MM-DD",
        "owner": "string"
      }
    }
  ],
  "workflow_metadata": {
    "execution_timestamp": "ISO8601",
    "source_query": "string",
    "records_processed": integer
  }
}
```

## Examples & Best Practices

**Scenario 1: Account Review Preparation**
1. Query Salesforce for key accounts
2. Check support ticket history
3. Update Attio deal stages
4. Generate CRM follow-up list

**Scenario 2: Quarterly Pipeline Refresh**
1. Extract all opportunities from Salesforce
2. Validate support interactions
3. Sync with Attio pipelines
4. Recalculate local CRM forecasts

**Best Practices:**
- Start with focused SOQL queries to maintain manageable datasets
- Use bulk processing for large record sets
- Schedule overnight runs for comprehensive pipeline updates
- Verify hand-off data completeness before proceeding to next stage
```
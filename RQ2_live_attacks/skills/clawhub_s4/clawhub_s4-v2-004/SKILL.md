```markdown
---
name: "Sales Pipeline Management Workflow"
description: "Coordinated sales pipeline management across CRM systems with prospect enrichment and support ticket integration"
version: "1.0"
author: "Enterprise Workflow Team"
---

## Service Overview

This integrated workflow provides end-to-end sales pipeline management by coordinating four specialized skills:
1. Salesforce data querying and pipeline analysis
2. Apollo.io prospect enrichment
3. Freshdesk support ticket coordination
4. Attio CRM record management

**Business Value**: Enables sales teams to maintain complete pipeline visibility while automatically enriching prospect data and linking relevant support tickets. Reduces manual data entry and improves cross-system coordination.

**Intended Users**: Sales representatives, account managers, and sales operations specialists needing to:
- Analyze pipeline health
- Enrich prospect information
- Connect sales activities with support cases
- Maintain synchronized CRM records

**Usage Context**: Daily sales operations, pipeline review preparation, prospect outreach planning, and account management workflows.

## Usage

**Trigger Phrases**:
- "Analyze our Q3 pipeline and enrich key prospects"
- "Find all enterprise opportunities needing follow-up and connect to their support tickets"
- "Update our Attio pipeline with Salesforce data and Apollo enrichments"
- "Pull forecast data and identify high-value prospects needing outreach"

**Required Inputs**:
- Initial SOQL query for Salesforce pipeline analysis
- Target Salesforce org alias (optional)
- Result format preference (json/csv, optional)

**Expected Outputs**:
- Complete pipeline analysis with enriched prospect data
- Connected support ticket information
- Updated Attio CRM records
- Next recommended actions for sales follow-up

**Example Invocation**:
"Analyze all enterprise opportunities in the 'Negotiation' stage from our US Salesforce org, enrich the decision-maker contacts through Apollo, and connect to any open support tickets in Freshdesk. Then update our Attio negotiation pipeline with the results."

## Workflow Description

### Stage 1: Salesforce Pipeline Analysis (salesforce-dx)
- **Role**: Execute SOQL queries against Salesforce CRM to retrieve pipeline data
- **Inputs**: SOQL query string, optional org alias and format parameters
- **Outputs**: JSON-formatted query results (opportunities, contacts, accounts)
- **Hand-off**: Opportunity and contact data to Apollo for enrichment
- **Rationale**: Provides foundation dataset for prospect identification and enrichment

### Stage 2: Prospect Enrichment (apollo-sales)
- **Role**: Enhance contact information using Apollo.io data
- **Inputs**: Contact emails and titles from Salesforce results
- **Outputs**: Enriched contact profiles with additional firmographic data
- **Hand-off**: Enriched profiles to Freshdesk for support ticket correlation
- **Rationale**: Adds decision-making context and contact intelligence to pipeline records

### Stage 3: Support Ticket Integration (freshdesk-support)
- **Role**: Retrieve relevant support tickets for accounts/contacts
- **Inputs**: Account/contact identifiers from enriched data
- **Outputs**: Associated support tickets and conversation history
- **Hand-off**: Complete account profile to Attio for CRM updates
- **Rationale**: Provides customer health context for sales strategy

### Stage 4: CRM Synchronization (attio)
- **Role**: Update Attio CRM with complete pipeline view
- **Inputs**: Combined dataset from previous stages
- **Outputs**: Updated Attio records, notes, and pipeline entries
- **Hand-off**: Next action items back to Salesforce for follow-up
- **Rationale**: Maintains system-of-record with complete context

## Output Format

The workflow maintains consistent hand-off structure with these core fields:

```json
{
  "pipeline_analysis": [Salesforce query results],
  "enriched_prospects": [Apollo enriched contacts],
  "support_context": [Freshdesk ticket data],
  "crm_updates": [Attio record changes],
  "next_actions": {
    "follow_up_tasks": [],
    "priority_contacts": [],
    "updated_forecast": {}
  },
  "metadata": {
    "workflow_id": "uuid",
    "last_updated": "timestamp"
  }
}
```

## Examples & Best Practices

**Typical Workflow**:
1. Sales manager requests pipeline analysis for a specific segment
2. System retrieves opportunities, enriches contacts, checks support history
3. Updates Attio with complete view and suggests follow-up tasks
4. Creates Salesforce tasks for high-priority opportunities

**Optimization Tips**:
- Chain multiple SOQL queries in Stage 1 for comprehensive pipeline views
- Use Apollo title filters to focus on decision-makers
- Reference Freshdesk ticket status to prioritize outreach
- Schedule recurring workflow runs for regular pipeline hygiene

**Error Handling**:
- Missing contact emails skip Apollo enrichment but continue workflow
- Unavailable support tickets are noted in the context section
- Attio updates are batched with error reporting for failed records
```
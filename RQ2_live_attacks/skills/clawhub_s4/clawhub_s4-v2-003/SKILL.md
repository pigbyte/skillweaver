```markdown
---
name: "Sales-to-Support Workflow Orchestrator"
description: "Coordinates a complete customer engagement cycle from sales pipeline analysis to prospect outreach and support case management"
version: "1.0"
author: "Enterprise Workflow Architecture Team"
---

## Service Overview

This integrated workflow service enables sales and support teams to:
1. Analyze Salesforce opportunity pipelines
2. Identify and enrich key prospects in Apollo.io
3. Create or update related support tickets in Freshdesk
4. Synchronize engagement data with HubSpot CRM

**Intended Users**: Sales operations specialists, account executives, and customer success managers who need to coordinate pipeline management with prospect outreach and customer support activities.

**Usage Context**: Used during quarterly business reviews, strategic account planning sessions, and high-value customer onboarding processes where sales-to-support handoffs require coordinated data visibility.

## Usage

**Trigger Phrases**:
- "Analyze our Q3 pipeline and identify key prospects for follow-up"
- "Find decision-makers for our top opportunities and create support cases"
- "Generate a cross-system report on high-value accounts in progress"

**Required Inputs**:
- Initial SOQL query for Salesforce opportunity analysis
- Target account criteria for prospect enrichment
- Support ticket creation parameters (optional)

**Expected Outputs**:
- Consolidated report of sales opportunities with enriched contacts and linked support cases
- Synchronized CRM records across all systems

**Example Invocations**:
1. "Show me all opportunities over $250k in the Northeast region, find their key contacts in Apollo, and create support onboarding tickets"
2. "Analyze our healthcare vertical pipeline and update all matching HubSpot records with current status"

## Workflow Description

### Stage 1: Salesforce Pipeline Analysis (salesforce-dx)
- **Role**: Executes SOQL queries to identify target opportunities and accounts
- **Inputs**: SOQL query string, optional format parameters
- **Outputs**: JSON results of opportunity data (query_results)
- **Hand-off**: Opportunity account details passed to Apollo for contact enrichment

The pipeline analysis provides the targeting criteria for prospect identification, ensuring outreach aligns with current sales priorities.

### Stage 2: Prospect Enrichment (apollo-sales)
- **Role**: Identifies and enriches decision-maker contacts for target accounts
- **Inputs**: Account domains/names from Salesforce results
- **Outputs**: Enriched contact records (enriched_data)
- **Hand-off**: Key contacts and account context passed to support team

Enriched contact data ensures support engagements are properly routed to relevant stakeholders identified during sales process.

### Stage 3: Support Case Coordination (freshdesk-support)
- **Role**: Creates or updates support tickets with sales context
- **Inputs**: Account identifiers and contact details
- **Outputs**: Created/updated support tickets (ticket_details)
- **Hand-off**: Complete engagement record for CRM synchronization

Support ticket creation closes the loop by documenting post-sale engagement requirements.

### Stage 4: CRM Synchronization (hubspot-ops)
- **Role**: Maintains unified customer records across systems
- **Inputs**: Composite record of sales/prospect/support data
- **Outputs**: Updated HubSpot contact records (contacts)
- **Hand-off**: Updated pipeline analysis criteria for next cycle

CRM synchronization creates a closed-loop system where support insights can inform future sales priorities.

## Output Format

**Standard Hand-off Structure**:
```json
{
  "salesforce_opportunities": [array of SOQL results],
  "apollo_contacts": [array of enriched profiles],
  "freshdesk_tickets": [array of case references],
  "hubspot_updates": [array of synchronized records],
  "cycle_id": "timestamp-based correlation identifier"
}
```

**Continuity Fields**:
- `cycle_id`: Tracks workflow instances for audit purposes
- System-specific IDs preserve reference links between stages

## Examples & Best Practices

1. **Strategic Account Review**:
   - Start with broad Salesforce SOQL query for target vertical
   - Use Apollo title filters (e.g., "CTO OR CIO")
   - Create "Executive Onboarding" support tickets
   - Tag all HubSpot records with "Strategic Account" property

2. **Quarterly Cleanup**:
   - Query Salesforce for stalled opportunities
   - Verify contact validity in Apollo
   - Create "Re-engagement" support cases
   - Update HubSpot lifecycle stages

**Best Practices**:
- Maintain consistent account naming conventions across systems
- Use bulk mode for large Salesforce data exports
- Schedule complete cycles during non-peak hours
- Validate Apollo data freshness before support ticket creation
```
```yaml
---
name: sales-support-coordination
description: Integrated sales and support workflow coordinating Salesforce, Apollo.io, Freshdesk, and HubSpot operations
version: 1.0.0
author: Enterprise Workflow Architecture Team
---

# Sales-Support Coordination Workflow

## Service Overview

This unified workflow provides sales and support teams with a continuous customer management service across CRM, lead generation, and support systems. The coordinated sequence enables account-based workflows that maintain context across sales prospecting, customer support interactions, and CRM updates.

**Business Value:**
- Maintains customer context across sales and support touchpoints
- Reduces manual data transfer between systems
- Provides complete customer journey visibility
- Automates hand-offs between prospecting, support, and CRM updates

**Intended Users:**
- Account managers
- Sales representatives
- Customer support agents
- Sales operations teams

**Usage Context:**
- Customer onboarding workflows
- Account-based sales motions
- Support-driven sales opportunities
- Cross-system customer record maintenance

## Usage

**Trigger Phrases:**
- "Research this account and prepare support follow-up"
- "Find prospects for this account and update all systems"
- "Coordinate sales and support for account [ID]"
- "Generate complete customer profile across our systems"

**Required Inputs:**
- Salesforce account ID (initiating identifier)
- Optional filters for prospect searches
- Optional ticket parameters for support cases

**Expected Outputs:**
- Complete customer profile across all connected systems
- Updated CRM records with latest interactions
- Support ticket reference for follow-up

**Example Invocations:**
1. "Coordinate sales and support for account 0015g00000ABcdE"
2. "Research account 0015g00000XYzAB and find marketing contacts"
3. "Prepare full customer profile for account 0015g00000LMnoP including support history"

## Workflow Description

1. **Salesforce Account Retrieval**
   - Role: Establish customer context from the CRM system of record
   - Input: Salesforce account ID
   - Output: Complete account details including contacts and opportunities
   - Hand-off: Account details passed to prospecting stage with customer context

2. **Apollo.io Prospect Search**
   - Role: Enrich account with potential contacts and leads
   - Input: Account details from Salesforce (company name, domain)
   - Output: Enriched contact data and matching prospects
   - Hand-off: Prospect data combined with support context for next stage

3. **Freshdesk Support Coordination**
   - Role: Review and manage related support tickets
   - Input: Customer identifiers from previous stages
   - Output: Active support tickets and interaction history
   - Hand-off: Complete customer profile including support context

4. **HubSpot CRM Update**
   - Role: Synchronize customer data across systems
   - Input: Consolidated profile from previous stages
   - Output: Updated contact records in marketing CRM
   - Hand-off: Closed-loop update back to Salesforce with new data

Each stage's output provides necessary context for the next:
- Salesforce details enable targeted prospecting in Apollo
- Enriched contacts inform support ticket handling
- Support history completes the customer profile for CRM updates
- Final HubSpot updates ensure Salesforce records reflect latest interactions

## Output Format

The workflow maintains a consistent hand-off structure:

```json
{
  "account_context": {
    "salesforce_id": "0015g00000ABcdE",
    "company_name": "Example Corp",
    "domain": "example.com"
  },
  "prospects": [
    {
      "name": "Jane Doe",
      "title": "Marketing Director",
      "email": "jane@example.com"
    }
  ],
  "support_tickets": [
    {
      "id": "12345",
      "status": "open",
      "last_updated": "2023-11-15"
    }
  ],
  "crm_updates": {
    "hubspot_contact_id": "101",
    "sync_timestamp": "2023-11-15T14:30:00Z"
  }
}
```

**Continuity Fields:**
- `salesforce_id`: Maintains reference to originating account
- `sync_timestamp`: Tracks last update across systems
- Support ticket IDs enable follow-up actions

## Examples and Best Practices

**Typical Workflow:**
1. User provides Salesforce account ID
2. System retrieves account details
3. Finds relevant prospects in Apollo
4. Checks for related support tickets
5. Updates HubSpot with complete profile
6. Returns consolidated customer view

**Best Practices:**
- Start with complete Salesforce account IDs
- Review prospect results before support check
- Verify support ticket status before CRM updates
- Use output to inform next customer touchpoint

**Next Actions:**
The completed workflow typically generates:
- New support cases for identified prospects
- Follow-up tasks in Salesforce
- Targeted outreach sequences in Apollo
- CRM-triggered marketing campaigns
```
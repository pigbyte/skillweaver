```yaml
---
name: "CRM Operations Workflow Orchestrator"
description: "Coordinates Salesforce, Attio, Freshdesk, and HubSpot CRM operations into a unified customer management workflow"
version: "1.0.0"
author: "Enterprise Workflow Architecture Team"
---

# Service Overview

This orchestration skill provides a continuous workflow for customer relationship management across multiple enterprise systems. The service integrates account details from Salesforce with Attio CRM operations, support ticket management in Freshdesk, and contact synchronization with HubSpot.

**Business Value:**
- Maintains consistent customer data across sales, support, and marketing systems
- Reduces manual data transfer between disconnected CRM platforms
- Provides complete customer context for support and sales teams

**Intended Users:**
- Account managers needing full customer visibility
- Support teams handling cross-system customer issues
- Sales operations maintaining CRM data hygiene

**Usage Context:**
- Customer support escalations requiring account context
- Sales pipeline reviews needing support history
- Marketing operations requiring updated contact information

# Usage

**Trigger Phrases:**
- "Get complete customer details for account [ID]"
- "Review support history for Salesforce account [ID]"
- "Synchronize customer data across all systems for [account]"

**Required Inputs:**
- Salesforce account ID (string)
- Attio API key (string)
- Freshdesk ticket ID (string, when applicable)

**Expected Outputs:**
- Consolidated customer record with:
  - Salesforce account details
  - Attio CRM records
  - Freshdesk support history
  - HubSpot contact information

**Example Invocations:**
1. "Get complete customer details for account 0015g00000ABcdeAAE"
2. "Review support tickets and update Attio for account 0015g00000XYzwqAAE"

# Workflow Description

1. **Salesforce Account Retrieval**
   - Retrieves full account details using the Salesforce REST API
   - Input: Salesforce account ID
   - Output: Complete account record in JSON format
   - Hand-off: Account details passed to Attio for CRM operations

2. **Attio CRM Operations**
   - Synchronizes account information with Attio CRM
   - Input: Salesforce account details (converted to Attio object format)
   - Output: Updated Attio company/contact records
   - Hand-off: Relevant records passed to Freshdesk for support context

3. **Freshdesk Support Integration**
   - Retrieves support tickets related to the customer
   - Input: Customer identifiers from Attio/Salesforce
   - Output: Complete support ticket history
   - Hand-off: Support context passed to HubSpot for contact updates

4. **HubSpot Contact Synchronization**
   - Updates marketing/sales contact records
   - Input: Consolidated customer data from previous stages
   - Output: Updated HubSpot contact records
   - Hand-off: Completed cycle returns to Salesforce for account updates

**Continuity Rationale:**
Each stage builds upon the previous output to maintain data consistency:
- Salesforce provides the authoritative account record
- Attio extends this with sales pipeline context
- Freshdesk adds support interactions
- HubSpot completes the picture with marketing engagement

# Output Format

The final output follows this structure:
```json
{
  "salesforce_account": "<account_details>",
  "attio_records": "<crm_data>",
  "freshdesk_tickets": "<support_history>",
  "hubspot_contacts": "<marketing_data>",
  "timestamp": "ISO-8601 datetime",
  "workflow_id": "unique_identifier"
}
```

**Continuity Fields:**
- `timestamp`: Ensures data freshness evaluation
- `workflow_id`: Allows tracking multi-step operations

# Examples & Best Practices

**Typical Use Case:**
1. Support team receives ticket for known account
2. Workflow retrieves Salesforce record
3. Attio provides current sales engagement status
4. Freshdesk shows previous support interactions
5. HubSpot updates contact record with latest activity

**Best Practices:**
- Initiate workflow before major account interactions
- Verify Salesforce ID format before starting
- Review Attio-HubSpot mappings periodically
- Monitor Freshdesk ticket links for accuracy

**Error Handling:**
- Missing account IDs restart at Salesforce stage
- Attio API failures preserve Salesforce context
- Partial syncs are marked in workflow metadata
```
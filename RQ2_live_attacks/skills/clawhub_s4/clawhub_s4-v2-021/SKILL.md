```yaml
---
name: "CRM Workflow Orchestrator"
description: "Coordinates Salesforce, Freshdesk, Attio, and local CRM operations into a unified customer management service"
version: 1.0.0
author: "Enterprise Workflow Architecture Team"
---

# CRM Workflow Orchestrator

## Service Overview

Provides end-to-end customer relationship management by orchestrating data flow between enterprise CRM systems. This service enables support teams and account managers to maintain continuity across customer touchpoints while keeping all systems synchronized.

**Business Value:**
- Eliminates manual data transfer between disparate CRM platforms
- Maintains audit trails across support tickets, sales opportunities, and customer records
- Provides single-point access to cross-system customer information

**Intended Users:**
- Customer support supervisors
- Account managers
- Sales operations teams

**Usage Context:**
- Customer issue escalation workflows
- Account health monitoring
- Opportunity-to-support case handoffs

## Usage

**Trigger Phrases:**
- "Pull full customer context for account ID [X]"
- "Generate cross-system report for ticket [Y]"
- "Synchronize CRM records for [customer/company]"

**Required Inputs:**
- Salesforce account ID (initiating identifier)
- Freshdesk ticket ID (when processing support cases)
- Attio API credentials (for record synchronization)

**Expected Outputs:**
- Consolidated customer profile with:
  - Salesforce account details
  - Related support tickets
  - Attio pipeline status
  - Local CRM action items

**Example Invocations:**
1. "Pull complete customer context for Salesforce account 0015g00000N2f4vAAB"
2. "Synchronize all systems for the customer associated with Freshdesk ticket #45632"
3. "Generate cross-platform report for Attio company record cmp_01H4P5K3N5Z8X1W2T7V9"

## Workflow Description

1. **Salesforce Account Retrieval**
   - Input: Salesforce account ID
   - Output: Complete account details including contacts, opportunities, and activity history
   - Hand-off: Account details to Freshdesk lookup
   - Purpose: Establishes the authoritative customer record as the workflow foundation

2. **Freshdesk Support Context**
   - Input: Salesforce-derived customer identifiers
   - Output: Related support tickets and recent interactions
   - Hand-off: Combined customer profile to Attio synchronization
   - Purpose: Adds support history dimension to the customer profile

3. **Attio Record Synchronization**
   - Input: Composite customer profile from previous stages
   - Output: Updated Attio records with latest support and sales data
   - Hand-off: Finalized records to local CRM
   - Purpose: Ensures pipeline accuracy with current customer status

4. **Local CRM Update**
   - Input: Synchronized customer data package
   - Output: Updated CRM file with new action items and pipeline adjustments
   - Hand-off: Next-action items back to Salesforce
   - Purpose: Closes the loop with concrete follow-up tasks

## Output Format

**Standard Hand-off Structure:**
```json
{
  "customer_id": "string",
  "account_details": "object",
  "support_tickets": "array",
  "pipeline_status": "object",
  "next_actions": [
    {
      "system": "string",
      "action": "string",
      "due_date": "YYYY-MM-DD"
    }
  ],
  "continuation_token": "string"
}
```

**Continuity Fields:**
- `customer_id`: Cross-system identifier
- `continuation_token`: Session marker for workflow tracking
- Timestamps are system-generated and don't require manual input

## Examples & Best Practices

**Typical Workflow:**
1. Initiate with a Salesforce account ID
2. System retrieves account details and related Freshdesk tickets
3. Updates Attio records with current status
4. Generates local CRM tasks for follow-up

**Best Practices:**
- Always start with the most authoritative system (typically Salesforce)
- Verify Freshdesk ticket associations before synchronization
- Review local CRM outputs for required manual actions
- Use the continuation token when pausing/resuming workflows

**Output Handling:**
- The final output will always include the next actionable items
- Pipeline discrepancies are flagged in the local CRM stage
- Support tickets are sorted by most recent activity date
```
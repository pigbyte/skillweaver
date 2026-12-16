```yaml
---
name: "Enterprise Customer Journey Orchestrator"
description: "Coordinates customer support and sales workflows across Salesforce, Freshdesk, and Attio CRM systems"
version: "1.0.0"
author: "Enterprise Workflow Architecture Team"
---

# Enterprise Customer Journey Orchestrator

## Service Overview

This unified workflow skill manages end-to-end customer interactions by coordinating three enterprise systems:
1. Salesforce CRM for account management
2. Freshdesk for support ticket tracking
3. Attio CRM for sales pipeline management

**Business Value:**  
Provides customer-facing teams with a continuous workflow from initial support request through sales qualification, eliminating manual data transfer between systems while maintaining each platform's specialized capabilities.

**Intended Users:**  
- Customer support supervisors
- Sales operations teams
- Account managers
- Customer success specialists

**Usage Context:**  
Used when handling customer issues that require both technical support resolution and commercial follow-up, typically for enterprise accounts with active service contracts or sales opportunities.

## Usage

**Trigger Phrases:**
- "Research this customer's support history and sales pipeline status"
- "Prepare a full account review including open tickets and deal progress"
- "Coordinate between support and sales for account [ID]"

**Required Inputs:**
- Salesforce account ID (string)
- [Optional] Freshdesk ticket filters (JSON)
- [Optional] Attio pipeline/list identifiers (string)

**Expected Outputs:**
- Consolidated customer journey report (JSON)
- Next recommended action (string)

**Example Invocation:**
```json
{
  "account_id": "0013x00000ABCDEF",
  "params": {
    "ticket_status": "open",
    "pipeline": "enterprise-upsell"
  }
}
```

## Workflow Description

### Stage 1: Salesforce Account Retrieval
**Role:**  
Fetches comprehensive account details from Salesforce to establish customer context.

**Inputs:**  
- `account_id`: Target Salesforce account identifier

**Outputs:**  
- `account_details`: Complete account record including contact info, contract status, and opportunity history

**Hand-off Rationale:**  
The Salesforce account details provide the foundational customer context needed to investigate related support tickets in Freshdesk.

### Stage 2: Freshdesk Ticket Analysis
**Role:**  
Retrieves and analyzes all support tickets associated with the Salesforce account.

**Inputs:**  
- `account_details` (from Stage 1)
- [Optional] `params`: Ticket filters/options

**Outputs:**  
- `tickets`: List of matching support tickets
- `ticket_details`: Deep inspection of priority tickets

**Hand-off Rationale:**  
Active support issues inform the sales team's engagement strategy and pipeline management in Attio.

### Stage 3: Attio Pipeline Coordination
**Role:**  
Synchronizes sales pipeline actions based on support ticket analysis.

**Inputs:**  
- `ticket_details` (from Stage 2)
- `account_details` (from Stage 1)

**Outputs:**  
- `pipeline_entries`: Current deal status
- `recommended_action`: Next steps for sales team

**Hand-off Rationale:**  
The completed workflow returns to Salesforce with updated deal information, creating a closed-loop system for customer management.

## Output Format

```json
{
  "customer_journey": {
    "account": "<salesforce_account_details>",
    "support_history": "<freshdesk_tickets>",
    "sales_context": "<attio_pipeline_data>",
    "timestamp": "ISO-8601",
    "next_action": {
      "system": "salesforce|freshdesk|attio",
      "type": "follow-up|create-ticket|update-deal",
      "priority": "high|medium|low",
      "deadline": "YYYY-MM-DD"
    }
  }
}
```

**Continuity Fields:**
- `timestamp`: Ensures temporal consistency across systems
- `next_action.system`: Directs follow-up to the appropriate platform
- `next_action.deadline`: Synchronizes timelines between support and sales

## Examples & Best Practices

**Typical Workflow:**
1. Support supervisor triggers workflow for a recurring issue
2. System retrieves account details and related tickets
3. Sales team receives prioritized pipeline update with support context
4. Coordinated response initiated through recommended action

**Best Practices:**
- Initiate during critical support cases requiring sales awareness
- Use before major account reviews or contract renewals
- Reference output's `next_action` field for team hand-offs
- Combine with quarterly business reviews for trend analysis

**Anti-Patterns:**
- Don't use for simple ticket lookups (use native Freshdesk)
- Avoid during high-volume ticket periods without filtering
- Never modify output structure between stages
```
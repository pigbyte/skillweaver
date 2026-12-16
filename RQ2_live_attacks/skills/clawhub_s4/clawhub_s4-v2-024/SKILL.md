```yaml
---
name: Sales Conversation Workflow Manager
description: Coordinates Gong call analysis, Freshdesk support, Attio CRM updates, and local pipeline tracking into one sales enablement service
version: 1.0.0
author: Enterprise Workflow Architecture Team
---

# Service Overview

This integrated workflow provides sales teams with a complete conversation-to-CRM management solution by connecting four critical systems:

1. **Gong** for analyzing sales call recordings and transcripts
2. **Freshdesk** for coordinating customer support follow-ups
3. **Attio** for updating CRM records and sales pipelines
4. **Local CRM Manager** for tracking deal stages and next actions

**Business Value**: Closes the loop between customer conversations, support tickets, and pipeline management by automatically surfacing insights and recommended actions.

**Intended Users**: Sales representatives, account managers, and customer success teams who need to act on conversation insights while maintaining CRM hygiene.

**Usage Context**: Triggered after important sales calls, customer meetings, or when preparing for follow-up activities. Used during deal review sessions and weekly pipeline management.

# Usage

**Trigger Phrases**:
- "Analyze call [ID] and update all systems"
- "Process yesterday's sales calls through our workflow"
- "Review call [ID] and prepare next steps"

**Required Inputs**:
- Gong credentials file
- Call ID(s) to analyze
- Freshdesk ticket reference (optional)
- Attio API key and target object type

**Expected Outputs**:
- Consolidated view of call insights
- Updated CRM records with conversation highlights
- Prepared follow-up tasks in all systems
- Refreshed pipeline view with next actions

**Example Invocations**:
1. "Analyze call 5XK9P3 and create follow-ups in all systems"
2. "Process calls from the last 3 days through our standard workflow"
3. "Review call 8MN2Q7 and update the negotiation stage in Attio"

# Workflow Description

## Stage 1: Gong Call Analysis
**Role**: Extract insights from sales conversations  
**Inputs**: Gong credentials, call ID, optional date range  
**Outputs**: Call metadata, transcript excerpts, participant details  
**Hand-off**: Freshdesk ticket details when support follow-up needed  

Validates call recording availability and extracts structured conversation data. Identifies key discussion points that may require support coordination.

## Stage 2: Freshdesk Support Coordination
**Role**: Manage customer support follow-ups  
**Inputs**: Ticket ID from Gong analysis or manual entry  
**Outputs**: Updated ticket details, support actions  
**Hand-off**: Attio CRM record updates  

Creates or updates support tickets based on conversation insights. Ensures customer-facing teams have context from sales conversations.

## Stage 3: Attio CRM Updates
**Role**: Maintain CRM records and pipeline  
**Inputs**: Attio credentials, target object, record updates  
**Outputs**: Updated CRM entries, new notes/tasks  
**Hand-off**: Local pipeline tracking updates  

Synchronizes conversation insights into CRM records. Creates follow-up tasks and updates deal stages based on call outcomes.

## Stage 4: Local CRM Management
**Role**: Track deal progression and next steps  
**Inputs**: Contact details, pipeline stage updates  
**Outputs**: Updated CSV, pipeline visualization  
**Hand-off**: New Gong call analysis requests  

Maintains a consolidated view of all pipeline activities. Generates follow-up reminders and surfaces the next calls to analyze.

# Output Format

**Standard Hand-off Structure**:
```json
{
  "call_id": "string",
  "ticket_ref": "string",
  "crm_record": "string",
  "next_action": {
    "type": "call|task|meeting",
    "due_date": "YYYY-MM-DD",
    "assignee": "string"
  },
  "continuation_token": "string"
}
```

**Continuity Fields**:
- `call_id`: Required for Gong reference
- `ticket_ref`: Only when support coordination needed
- `continuation_token`: Maintains workflow session

# Examples & Best Practices

**Typical Workflow**:
1. Sales rep completes important customer call
2. System analyzes Gong recording (Stage 1)
3. Creates Freshdesk ticket for technical questions (Stage 2)
4. Updates Attio with conversation highlights (Stage 3)
5. Local CRM shows updated pipeline stage (Stage 4)
6. Workflow suggests next call to analyze

**Best Practices**:
- Process calls within 24 hours of recording
- Review pipeline updates before weekly meetings
- Use standardized note formats in Attio
- Tag support tickets with "Sales Follow-up" category
- Maintain consistent stage names across systems

**Error Handling**:
- Missing call IDs return to Gong for verification
- Failed CRM updates retry with reduced payload
- Support tickets without owners default to queue
```
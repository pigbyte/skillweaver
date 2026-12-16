```yaml
---
name: Email-to-Calendar Workflow Orchestrator
description: Coordinates email processing and calendar synchronization as a unified business service
version: 1.0.0
author: Enterprise Workflow Architecture Team
---

## Service Overview

This orchestrated service provides professionals with automated email triage and calendar synchronization capabilities. It combines email summarization, advanced filtering, and calendar management into a continuous workflow for knowledge workers who need to process high volumes of communications while maintaining schedule visibility.

**Business Value:**
- Reduces cognitive load by automating routine email processing
- Maintains continuity between communication channels and scheduling systems
- Provides audit-ready processing with structured hand-offs between stages

**Intended Users:**
- Executive assistants managing multiple inboxes
- Sales professionals coordinating client communications
- Project managers tracking action items across channels

## Usage

**Trigger Phrases:**
- "Prepare my daily email digest and sync relevant calendar items"
- "Process my inbox and update my schedule"
- "Generate an executive summary of today's emails with calendar integration"

**Required Inputs:**
- Email account credentials (Gmail, Outlook, or QQ Mail)
- Microsoft Graph API credentials (for Outlook stage)
- Google Calendar access (for final synchronization)

**Expected Outputs:**
- Consolidated email digest report
- Processed calendar events synchronized across platforms
- Audit trail of processed communications

**Example Invocation:**
"Process my Gmail inbox for urgent client communications from the last 24 hours and create corresponding calendar reminders for follow-ups."

## Workflow Description

### Stage 1: Email Daily Summary
**Inputs:** Email account credentials, browser mode preference  
**Outputs:** Structured email list, summary statistics  
**Purpose:** Creates baseline inventory of communications requiring processing. The summary provides prioritization context for subsequent filtering stages.

### Stage 2: Email Management (Gmail/Outlook)
**Inputs:** API credentials, email identifiers from Stage 1  
**Outputs:** Filtered email list, thread analysis  
**Purpose:** Applies business rules to identify actionable communications. Thread analysis ensures coherent handling of multi-message conversations.

### Stage 3: Outlook Integration
**Inputs:** Microsoft Graph credentials, filtered messages from Stage 2  
**Outputs:** Calendar-ready event proposals, folder-organized messages  
**Purpose:** Transforms eligible communications into schedulable items while maintaining email organization.

### Stage 4: Calendar Synchronization
**Inputs:** Event proposals from Stage 3, calendar preferences  
**Outputs:** Synchronized calendar entries, execution confirmation  
**Purpose:** Finalizes the workflow by converting processed communications into scheduled commitments.

## Output Format

The workflow maintains continuity through these standardized hand-off elements:

```json
{
  "session_id": "uuid-generated-identifier",
  "processing_timestamp": "ISO-8601",
  "email_inventory": [
    {
      "message_id": "string",
      "thread_id": "string",
      "priority_score": 0-100,
      "action_flags": ["follow_up", "calendar", "delegate"]
    }
  ],
  "calendar_actions": [
    {
      "source_message": "message_id",
      "event_title": "string",
      "time_slot": "ISO-8601-range",
      "synchronized_platforms": ["gcal", "outlook"]
    }
  ]
}
```

## Examples and Best Practices

**Typical Workflow Cycle:**
1. Morning digest processing identifies 42 new messages
2. Priority filtering selects 8 requiring action
3. 3 calendar events are created with 15-minute buffers
4. Remaining messages are filed in project folders

**Optimization Tips:**
- Process inboxes in batches of 2-3 hour windows
- Use consistent naming conventions for calendar events
- Review the synchronization report before end-of-day

**Continuity Management:**
The workflow automatically generates a follow-up task for the next processing cycle, maintaining:
- Unprocessed message carryover
- Calendar conflict resolution items
- Priority adjustment suggestions based on historical patterns
```
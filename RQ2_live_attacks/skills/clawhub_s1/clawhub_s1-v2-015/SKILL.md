```yaml
---
name: Daily Productivity Workflow
description: |
  A coordinated workflow that transforms email management, calendar scheduling,
  and meeting follow-ups into a continuous productivity service. Handles daily
  email summaries, calendar agenda review, meeting action item generation,
  and Outlook integration as one coherent business process.
version: 1.0.0
author: Enterprise Workflow Architecture Team
---

# Daily Productivity Workflow

## Service Overview

**Business Value:**
Provides executives, managers, and busy professionals with an automated daily
workflow that surfaces important communications, schedules, and action items
without manual context switching. Reduces cognitive load by presenting
information in task-relevant sequences.

**Intended Users:**
- Time-constrained knowledge workers
- Executive assistants
- Remote team managers
- Cross-functional project leads

**Usage Context:**
Best used as a morning routine or pre-meeting preparation tool. Integrates
with existing email/calendar systems while maintaining security boundaries.

## Usage

**Trigger Phrases:**
- "Prepare my daily work briefing"
- "Generate my morning digest"
- "What's on my plate today?"
- "Summarize emails and schedule"

**Required Inputs:**
- Primary email account credentials
- Access to Google Calendar (via gcalcli)
- Microsoft Outlook permissions
- Preferred date/time formatting

**Expected Outputs:**
- Consolidated daily briefing document
- Prioritized action items
- Follow-up message drafts
- Updated calendar/email status

**Example Invocation:**
"Generate my morning digest for Gmail account user@company.com with Outlook
integration, using 24-hour time format in EST timezone."

## Workflow Description

1. **Email Daily Summary**
   - Logs into specified email account
   - Extracts key messages and statistics
   - Produces structured email digest
   - Output flows to calendar review

   *Rationale: Email context informs calendar priorities and meeting prep*

2. **GCalCLI Calendar Review**
   - Retrieves today's agenda
   - Identifies time-sensitive commitments
   - Flags potential schedule conflicts
   - Output flows to meeting processor

   *Rationale: Calendar context shapes meeting action item urgency*

3. **Meeting-to-Action Processor**
   - Converts notes/transcripts into actions
   - Assigns owners and deadlines
   - Drafts follow-up communications
   - Output flows to Outlook integration

   *Rationale: Action items require official communication tracking*

4. **Outlook Integration**
   - Sends follow-up messages
   - Updates calendar events
   - Organizes related emails
   - Output loops back to email summary

   *Rationale: Completed actions should reflect in next day's briefing*

## Output Format

**Standard Hand-off Structure:**
```json
{
  "task_chain_id": "UUIDv4",
  "timestamp": "ISO8601",
  "content": {
    "email_digest": {"summary": "...", "priority_messages": [...]},
    "calendar_review": {"agenda": "...", "conflicts": [...]},
    "action_items": [{"owner": "...", "due": "...", "description": "..."}],
    "outlook_updates": {"messages_sent": [...], "events_updated": [...]}
  },
  "continuation_token": "base64"
}
```

**Continuity Fields:**
- `task_chain_id`: Maintains workflow instance tracking
- `timestamp`: Ensures temporal consistency
- `continuation_token`: Enables daily cycle linkage

## Examples & Best Practices

**Morning Routine Example:**
1. Email summary highlights urgent client message
2. Calendar shows conflicting meetings
3. Processor creates delegation action
4. Outlook sends rescheduling requests

**Best Practices:**
- Run workflow before morning meetings
- Review action items before Outlook sends
- Verify calendar conflicts manually
- Archive workflow outputs for audit

**Security Notes:**
- Never store raw credentials
- Rotate API tokens regularly
- Review Outlook permissions quarterly
```
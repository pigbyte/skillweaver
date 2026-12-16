```yaml
---
name: "Meeting Coordination Workflow"
description: "Integrated service for processing meeting-related communications from emails to actionable follow-ups"
version: 1.0
author: "Enterprise Workflow Architecture Team"
---

# Meeting Coordination Workflow

## Service Overview

This workflow provides end-to-end meeting management by:
1. Converting email communications into calendar events
2. Providing agenda visibility
3. Extracting action items from meetings
4. Facilitating follow-up communications

**Business Value:** Reduces manual meeting coordination work by 70% through automated processing of meeting-related emails, standardized agenda visibility, and structured action item tracking.

**Intended Users:** 
- Executive assistants managing leadership calendars
- Project managers coordinating cross-functional meetings
- Professionals handling high volumes of meeting requests

**Usage Context:** 
- Processing inbound meeting invitation emails
- Preparing for scheduled meetings
- Conducting meeting follow-ups
- Maintaining calendar hygiene

## Usage

**Trigger Phrases:**
- "Process these meeting emails into calendar events"
- "Show me today's agenda and prepare meeting notes"
- "Create action items from yesterday's client meeting"
- "Follow up on the team sync from this morning"

**Required Inputs:**
- Email content containing meeting details
- User confirmation for event creation
- Meeting transcripts or notes for action items
- Follow-up recipient information

**Expected Outputs:**
- Calendar events with proper metadata
- Human-readable agenda views
- Structured action items with owners
- Draft follow-up communications

**Example Invocations:**
1. "Take these three meeting request emails and add them to my calendar after I confirm"
2. "Show me today's 2pm strategy meeting details and prepare action items"
3. "Send follow-ups to all attendees from the 9am client call"

## Workflow Description

### Stage 1: Email-to-Calendar Processing
- **Inputs:** Raw email content, user confirmation, email identifiers
- **Processing:** Extracts meeting details (time, participants, location) and creates calendar events after user confirmation
- **Outputs:** Structured calendar events, processed email tracking
- **Transition:** Verified events passed to calendar management

*Why this works:* The structured event format preserves all meeting details while the tracking mechanism prevents duplicate processing.

### Stage 2: Agenda Management
- **Inputs:** Calendar query parameters (date ranges, search terms)
- **Processing:** Generates human-readable agenda views with contextual prioritization
- **Outputs:** Formatted agenda, search results when applicable
- **Transition:** Meeting details prepared for note processing

*Why this works:* The agenda output provides the necessary context for effective meeting preparation and note-taking.

### Stage 3: Action Item Extraction
- **Inputs:** Meeting transcripts/notes, participant information
- **Processing:** Identifies decisions, action items, and follow-up needs
- **Outputs:** Structured action items, meeting summary, draft follow-ups
- **Transition:** Prepared communications sent to email system

*Why this works:* The standardized action item format enables clear ownership while the draft messages maintain meeting context.

### Stage 4: Follow-up Communication
- **Inputs:** Composed messages, recipient lists, timing preferences
- **Processing:** Sends and tracks follow-up communications
- **Outputs:** Sent messages, updated tracking information
- **Transition:** New email threads monitored for responses

*Why this works:* The closed loop ensures new communications feed back into the workflow as they're received.

## Output Format

**Standard Hand-off Structure:**
```json
{
  "event_metadata": {
    "created_at": "ISO8601",
    "meeting_id": "UUID",
    "participants": ["email1", "email2"],
    "scheduled_time": "ISO8601"
  },
  "action_items": [
    {
      "description": "string",
      "owner": "email",
      "due_date": "ISO8601",
      "status": "pending|completed"
    }
  ],
  "follow_up": {
    "last_sent": "ISO8601",
    "recipients": ["email1", "email2"],
    "thread_id": "string"
  }
}
```

**Continuity Fields:**
- `meeting_id` maintains context across stages
- `thread_id` links related communications
- Timestamps enable time-bound processing

## Examples & Best Practices

**Effective Use Cases:**
1. Processing a week's worth of meeting invitations in batch
2. Preparing for back-to-back meetings with pre-generated agendas
3. Conducting post-meeting follow-ups within 1 business day

**Performance Tips:**
- Process emails in batches at set intervals (e.g., morning/afternoon)
- Review auto-generated action items before sending follow-ups
- Use the agenda view to prioritize meeting preparation

**Error Handling:**
- The workflow maintains 24-hour undo capability for calendar events
- Failed follow-ups are flagged for manual review
- Duplicate detection prevents redundant processing
```
```yaml
---
name: "Enterprise Email-to-Action Workflow"
description: "Integrated email management and meeting follow-up system that transforms inbox items into actionable work items"
version: 1.0
author: "Enterprise Workflow Architecture Team"
---

## Service Overview

This coordinated service provides business professionals with a continuous workflow from email triage through meeting action item execution. The system is designed for:

- **Knowledge workers** who need to process high volumes of meeting-related emails
- **Project managers** coordinating follow-ups across multiple stakeholders
- **Executive assistants** managing calendar-to-action pipelines

The workflow is particularly valuable in:
- Cross-functional project coordination
- Client meeting follow-up cycles
- Recurring operational review processes

## Usage

**Trigger Phrases:**
- "Process my latest client meeting emails into action items"
- "Create follow-ups from yesterday's leadership team discussions"
- "Turn my Outlook meeting thread into assigned tasks"

**Required Inputs:**
- Authenticated email/calendar access
- Meeting-related email thread or calendar event
- Preferred due date format specification

**Expected Outputs:**
- Action item assignments with owners/dates
- Meeting summary documentation
- Prepared follow-up communications

**Example Invocation:**
"From my Outlook inbox, process all emails with subject 'Q3 Planning' into action items using MM/DD/YYYY format and assign to the project team."

## Workflow Description

### Stage 1: Email Retrieval (email-gmail-outlook)
- **Role:** Fetch meeting-related emails from Gmail/Outlook
- **Inputs:** Email filters (sender, subject, date range)
- **Outputs:** Structured email threads with full content
- **Hand-off:** Selected threads to Outlook processor

The email retrieval establishes the source material for processing, preserving complete meeting context including attachments and participant lists.

### Stage 2: Thread Processing (outlook)
- **Role:** Extract meeting content from email threads
- **Inputs:** Selected email thread IDs
- **Outputs:** Cleaned meeting content blocks
- **Hand-off:** Extracted content to calendar verification

This stage normalizes email content into standardized meeting records, removing email-specific formatting while preserving key details.

### Stage 3: Calendar Verification (gcalcli-calendar)
- **Role:** Cross-reference with calendar events
- **Inputs:** Meeting dates/times from emails
- **Outputs:** Verified meeting timeframes
- **Hand-off:** Temporal context to action generator

Calendar verification ensures action items inherit correct temporal context from official meeting records rather than email timestamps.

### Stage 4: Action Generation (meeting-to-action)
- **Role:** Create executable work items
- **Inputs:** Verified meeting content
- **Outputs:** Structured action plan
- **Hand-off:** Follow-up tasks to email system

The final stage produces ready-to-execute deliverables including assigned tasks, decision records, and pre-drafted follow-up communications.

## Output Format

The workflow produces a consolidated output containing:

```json
{
  "meeting_reference": {
    "source_thread_id": "string",
    "calendar_event_id": "string",
    "verification_timestamp": "ISO8601"
  },
  "action_items": [
    {
      "description": "string",
      "owner": "string",
      "due_date": "formatted_string",
      "status": "pending|in_progress|complete"
    }
  ],
  "follow_up_materials": {
    "summary": "string",
    "draft_message": "string"
  }
}
```

## Examples and Best Practices

**Effective Use Cases:**
1. Processing a week's worth of daily standup emails into a sprint task list
2. Converting client review meeting threads into deliverable tracking items
3. Transforming executive briefing threads into department action plans

**Recommended Practices:**
- Process meeting threads within 24 hours of occurrence
- Verify participant lists before assigning actions
- Use consistent due date formats across related workstreams
- Review auto-generated summaries before distribution

**Continuity Tips:**
- Reference original email thread IDs in all follow-ups
- Maintain consistent naming between calendar events and action plans
- Archive processed threads with "Actioned" label for audit trails
```
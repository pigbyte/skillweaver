```yaml
---
name: "Meeting Follow-up Workflow"
description: "End-to-end service for processing meeting content into actionable items and follow-up communications"
version: "1.0"
author: "Enterprise Workflow Team"
---

# Meeting Follow-up Workflow

## Service Overview

This workflow provides a complete solution for business professionals to:
1. Extract relevant meeting information from email threads
2. Process meeting content into structured action items
3. Schedule follow-up tasks in calendars
4. Generate and send recap communications

**Business Value:**
- Reduces manual meeting follow-up work by 70-80%
- Ensures consistent documentation of decisions and action items
- Maintains continuity across email, calendar, and task management systems

**Intended Users:**
- Project managers
- Team leads
- Executive assistants
- Anyone responsible for meeting coordination

**Usage Context:**
- Post-meeting workflows
- Cross-team collaboration
- Client/project follow-ups

## Usage

**Trigger Phrases:**
- "Process yesterday's client meeting emails into action items"
- "Create follow-ups from the quarterly planning meeting thread"
- "Summarize the team sync and schedule next steps"

**Required Inputs:**
- Email thread containing meeting information
- Participant list (optional)
- Preferred date format and timezone
- Target audience for recap (internal/external)

**Expected Outputs:**
- Structured action items with owners and deadlines
- Calendar entries for follow-ups
- Draft follow-up communications

**Example Invocation:**
"From the email thread with subject 'Q3 Planning - Action Required', extract the meeting notes, create action items for the engineering team with deadlines in EST format, and draft a follow-up email to the project stakeholders."

## Workflow Description

### Stage 1: Email Retrieval (email-gmail-outlook)
- **Role:** Fetch meeting-related emails and threads
- **Inputs:** Email search parameters (threadId, subject, date ranges)
- **Outputs:** Structured email content including meeting transcripts/notes
- **Hand-off:** Raw meeting content to Google Workspace processing

*The email retrieval provides the source material containing meeting discussions that need to be processed into actionable items.*

### Stage 2: Content Processing (gog)
- **Role:** Extract and prepare meeting content from email attachments/docs
- **Inputs:** Email content from Stage 1, document IDs if attachments exist
- **Outputs:** Cleaned meeting transcripts in standardized format
- **Hand-off:** Processed meeting content to calendar integration

*The content processing stage ensures meeting materials are in a consistent format for action item extraction, handling both email bodies and attached documents.*

### Stage 3: Calendar Integration (gcalcli-calendar)
- **Role:** Schedule follow-up items and deadline reminders
- **Inputs:** Action items with due dates from meeting content
- **Outputs:** Calendar entries for follow-up tasks and deadlines
- **Hand-off:** Scheduled items to meeting recap service

*Calendar integration establishes time-bound accountability by creating visible reminders for all action item owners.*

### Stage 4: Meeting Recap (meeting-to-action)
- **Role:** Generate structured follow-up communications
- **Inputs:** Processed meeting content, scheduled calendar items
- **Outputs:** Action item summary, draft follow-up email/message
- **Hand-off:** Completed recap materials back to email system

*The recap stage closes the loop by documenting outcomes and preparing communications to keep all stakeholders aligned.*

## Output Format

**Standard Hand-off Structure:**
```json
{
  "meeting_context": {
    "source_thread": "email_thread_id",
    "participants": ["list_of_attendees"],
    "original_date": "meeting_timestamp"
  },
  "action_items": [
    {
      "description": "task_description",
      "owner": "responsible_party",
      "due_date": "ISO_format_date",
      "calendar_event_id": "optional_calendar_reference"
    }
  ],
  "follow_up_materials": {
    "summary": "meeting_summary_text",
    "draft_message": "follow_up_content"
  }
}
```

**Continuity Fields:**
- `source_thread`: Maintains traceability to original discussion
- `calendar_event_id`: Links actions to scheduled reminders
- `original_date`: Provides temporal context for follow-ups

## Examples and Best Practices

**Example Workflow Execution:**
1. User requests processing of "Budget Approval Meeting" emails
2. System retrieves thread with meeting minutes attachment
3. Extracts 5 action items with Finance team owners
4. Creates calendar reminders for 2-week follow-up
5. Generates draft email to department heads with decisions

**Best Practices:**
- Always verify participant lists against calendar invites
- Set action item deadlines relative to meeting date, not processing date
- Include original meeting context in follow-up communications
- Review automated calendar entries for timezone accuracy
- Flag action items without clear owners for manual review

**Continuation Patterns:**
- Completed workflows generate new email threads for follow-ups
- Action items without resolution become inputs for subsequent meetings
- Calendar entries trigger reminder workflows as deadlines approach
```
```yaml
name: "Meeting Management Workflow"
description: "Automated end-to-end meeting lifecycle management from email processing to action item generation and follow-up"
version: "1.0.0"
author: "Enterprise Workflow Architect"
```

# Meeting Management Workflow

## Service Overview

This integrated workflow transforms meeting-related communications into structured calendar events, actionable outcomes, and follow-up tasks. Designed for business professionals and executive assistants, it streamlines the entire meeting lifecycle across email, calendar, and task management systems.

Key business value:
- Reduces manual meeting coordination work by 70%
- Ensures consistent follow-through on action items
- Maintains unified records across communication platforms
- Prevents missed deadlines and duplicate scheduling

Primary users:
- Busy executives managing packed schedules
- Project managers coordinating cross-functional teams
- Administrative professionals handling meeting logistics
- Remote teams needing structured virtual meeting follow-ups

## Usage

**Trigger Phrases:**
- "Process these meeting emails and schedule follow-ups"
- "Turn my inbox meetings into calendar events with action items"
- "Create a meeting wrap-up from these emails"
- "Schedule these discussions and generate next steps"

**Required Inputs:**
- Initial meeting request emails (Gmail or Outlook)
- User confirmation for event creation
- Preferred date/time formats and timezone
- Participant list (optional)

**Expected Outputs:**
- Calendar events with proper scheduling
- Meeting summaries with decisions recorded
- Assigned action items with due dates
- Follow-up emails to participants

**Example Invocation:**
"Please process all emails with 'Q2 Planning Meeting' in the subject, create calendar invites for confirmed times, and generate action items from the attached notes."

## Workflow Description

### Stage 1: Email to Calendar Conversion
- **Input**: Raw email content containing meeting details
- **Processing**: Extracts event details, checks for duplicates, proposes calendar entry
- **Output**: Structured calendar event ready for confirmation
- **Hand-off**: Calendar event details to Google Workspace CLI

*Rationale*: Converts unstructured meeting requests into standardized calendar format while preventing duplicate entries. Output contains all necessary metadata for calendar system integration.

### Stage 2: Calendar Event Creation
- **Input**: Validated calendar event details
- **Processing**: Creates calendar invite with proper timing, attendees and location
- **Output**: Confirmed calendar event with system-generated IDs
- **Hand-off**: Meeting details and transcript to action item generator

*Rationale*: Leverages native calendar system capabilities while preserving the original meeting context needed for follow-up actions.

### Stage 3: Action Item Generation
- **Input**: Meeting details and any available transcripts/notes
- **Processing**: Analyzes content for decisions, action items, and open questions
- **Output**: Structured meeting summary with assigned tasks
- **Hand-off**: Action items and follow-up content to email system

*Rationale*: Transforms meeting discussions into accountable outcomes with clear ownership and deadlines.

### Stage 4: Follow-up Communication
- **Input**: Action items and meeting summary
- **Processing**: Generates participant follow-up emails with assigned tasks
- **Output**: Sent emails with meeting recap and next steps
- **Hand-off**: New email thread back to monitoring system

*Rationale*: Closes the loop by communicating outcomes to all stakeholders and creating trackable follow-up items.

## Output Format

All hand-offs use this standardized structure:
```json
{
  "meeting_id": "uuid-generated-identifier",
  "timestamp": "ISO-8601",
  "core_content": {
    "event_details": {...},
    "action_items": [...],
    "participants": [...]
  },
  "system_references": {
    "calendar_id": "...",
    "email_thread_id": "...",
    "action_item_ids": [...]
  }
}
```

**Continuity Fields:**
- `meeting_id`: Cross-system correlation key
- `timestamp`: Processing time marker
- `system_references`: Platform-specific identifiers

## Examples & Best Practices

**Effective Use Cases:**
1. Weekly team meeting series with rotating action items
2. Client workshop follow-up with assigned deliverables
3. Board meeting minute distribution with voting items

**Optimization Tips:**
- Process emails in batches at set times (e.g., morning/evening)
- Review auto-generated action items before sending
- Use consistent meeting naming conventions in emails
- Archive processed emails to maintain clean inbox

**Error Handling:**
- System will flag conflicting meeting times
- Duplicate detection prevents double-booking
- Missing attendee lists trigger verification
- Unclear action items are highlighted for review
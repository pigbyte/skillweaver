```yaml
---
name: "Meeting Coordination Workflow"
description: "A unified workflow for managing meeting-related tasks across Google Calendar, Outlook, and post-meeting action tracking"
version: "1.0"
author: "Enterprise Workflow Architect"
---

# Meeting Coordination Workflow

## Service Overview

This workflow provides end-to-end meeting coordination for enterprise users, combining calendar management across Google and Outlook platforms with automated meeting follow-up processing. The service is designed for professionals who need to:
- View consolidated calendar information
- Schedule and manage meetings across platforms
- Convert meeting outcomes into actionable items
- Maintain continuity between meeting scheduling and follow-up tasks

Intended users include executive assistants, project managers, and team leads who coordinate meetings across multiple calendar systems and need to ensure proper follow-through on action items.

## Usage

**Trigger Phrases:**
- "Show me all my meetings this week across Google and Outlook"
- "Schedule a team meeting and create action items from the notes"
- "Find available times for a cross-platform meeting"
- "Generate follow-up tasks from yesterday's client call"

**Required Inputs:**
- Date range (today, week, or specific ISO dates)
- Meeting details (participants, duration, subject)
- Meeting notes or transcript (for action item generation)

**Expected Outputs:**
- Consolidated calendar view
- Meeting confirmation details
- Structured action items with owners and deadlines
- Follow-up email draft

**Example Invocation:**
"Show me all meetings scheduled for next week across my Google and Outlook calendars, then create action items from yesterday's project kickoff meeting notes."

## Workflow Description

1. **Cross-Platform Calendar View (gog-calendar)**
   - Input: Date range, optional keyword search, excluded calendars
   - Output: Filtered list of calendar events
   - Hand-off: Events to gcalcli-calendar for detailed agenda
   - Purpose: Provides comprehensive view of scheduled commitments across all calendars

2. **Detailed Agenda Processing (gcalcli-calendar)**
   - Input: Event details from gog-calendar
   - Output: Human-readable agenda with time-bounded search results
   - Hand-off: Agenda to Outlook for cross-platform coordination
   - Purpose: Converts raw event data into actionable schedule information

3. **Outlook Integration**
   - Input: Meeting details from previous stages
   - Output: Combined calendar/email view with availability status
   - Hand-off: Meeting information to action item processor
   - Purpose: Ensures Outlook commitments are synchronized with Google Calendar

4. **Action Item Generation (meeting-to-action)**
   - Input: Meeting transcript/notes from calendar events
   - Output: Structured action items with owners and deadlines
   - Hand-off: Action items back to gog-calendar for scheduling
   - Purpose: Converts meeting outcomes into trackable work items

The workflow maintains continuity by passing meeting identifiers and timestamps between stages, ensuring all actions reference the correct calendar events.

## Output Format

**Standard Hand-off Structure:**
```json
{
  "meeting_id": "unique-identifier",
  "date_range": "ISO-8601",
  "participants": ["list"],
  "action_items": [
    {
      "description": "text",
      "owner": "email",
      "due_date": "ISO-8601",
      "status": "pending/completed"
    }
  ],
  "next_steps": {
    "follow_up_type": "email/calendar",
    "scheduled_time": "ISO-8601"
  }
}
```

**Continuity Fields:**
- `meeting_id`: Links actions to specific calendar events
- `date_range`: Maintains temporal context
- `scheduled_time`: Ensures proper sequencing of follow-ups

## Examples and Best Practices

**Typical Use Case:**
1. User requests weekly meeting overview
2. System displays consolidated calendar
3. User selects meeting for action item generation
4. System produces follow-up tasks and schedules reminders

**Best Practices:**
- Use specific date ranges rather than relative terms when possible
- Review automatically excluded calendars before finalizing schedules
- Verify action item assignments against participant lists
- Use the draft follow-up message as a starting point for communications

**Output Example:**
```json
{
  "meeting_id": "project-123-kickoff",
  "date_range": "2023-11-01/2023-11-07",
  "participants": ["alice@example.com", "bob@example.com"],
  "action_items": [
    {
      "description": "Prepare requirements document",
      "owner": "alice@example.com",
      "due_date": "2023-11-10",
      "status": "pending"
    }
  ],
  "next_steps": {
    "follow_up_type": "email",
    "scheduled_time": "2023-11-02T09:00:00"
  }
}
```
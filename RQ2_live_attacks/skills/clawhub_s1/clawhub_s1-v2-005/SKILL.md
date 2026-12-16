```yaml
---
name: "Meeting Follow-up Orchestrator"
description: "Coordinates meeting follow-up actions across Google and Microsoft productivity suites"
version: "1.0.0"
author: "Enterprise Workflow Team"
---

# Meeting Follow-up Orchestrator

## Service Overview

Provides end-to-end handling of meeting follow-ups for enterprise users who need to:
- Review calendar commitments
- Extract action items from meetings
- Distribute follow-ups across multiple platforms
- Maintain continuity between Google and Microsoft ecosystems

Designed for business professionals who:
- Regularly attend cross-platform meetings
- Need to track commitments across different calendar systems
- Require structured follow-up on action items
- Work in mixed Google/Microsoft environments

## Usage

**Trigger Phrases:**
- "Prepare follow-ups from today's meetings"
- "Create action items from my last team meeting"
- "Summarize decisions and next steps from calendar events"

**Required Inputs:**
- Google service authentication credentials
- Microsoft Outlook authentication
- Preferred date/time formatting
- Audience designation (internal/external)

**Example Invocations:**
1. "Generate action items from my 2pm strategy meeting and share with the leadership team"
2. "Create follow-up tasks from today's calendar and send recap to project members"
3. "Summarize yesterday's client meeting and email the action plan"

## Workflow Description

### Stage 1: Calendar Review (gcalcli-calendar)
- **Role:** Retrieves agenda items from Google Calendar
- **Inputs:** Date range constraints, optional search query
- **Outputs:** Human-readable agenda with event details
- **Hand-off:** Passes meeting details to Google Workspace integration

The agenda scan establishes the meeting baseline, identifying which events require follow-up processing.

### Stage 2: Google Workspace Integration (gog)
- **Role:** Accesses Google Docs/Sheets containing meeting materials
- **Inputs:** Document IDs, export parameters, search queries
- **Outputs:** Structured meeting materials in processable formats
- **Hand-off:** Routes meeting content to action item generator

This stage ensures all relevant meeting artifacts are collected before analysis begins.

### Stage 3: Action Item Generation (meeting-to-action)
- **Role:** Transforms meeting content into structured follow-ups
- **Inputs:** Transcripts/notes, participant list, date formatting
- **Outputs:** Summary, action items JSON, follow-up draft
- **Hand-off:** Passes deliverables to Outlook distribution

The analysis produces ready-to-use outputs formatted for the specified audience.

### Stage 4: Outlook Distribution (outlook)
- **Role:** Delivers follow-ups via Microsoft ecosystem
- **Inputs:** Recipients, message content, scheduling details
- **Outputs:** Sent items confirmation, calendar updates
- **Hand-off:** Returns to calendar system to close the loop

Final distribution ensures stakeholders receive properly formatted follow-ups.

## Output Format

**Continuity Payload:**
```json
{
  "meeting_reference": "Event ID/Subject",
  "action_items": [
    {
      "description": "text",
      "owner": "email",
      "due_date": "ISO8601",
      "platform": "google|microsoft"
    }
  ],
  "follow_up_sent": boolean,
  "next_review_date": "ISO8601"
}
```

**Metadata:**
- Timestamp of last action
- Cross-platform references
- Completion status flags

## Best Practices

1. **Batch Processing:** Schedule end-of-day runs to handle multiple meetings
2. **Template Alignment:** Maintain consistent formats across platforms
3. **Audience Handling:** Segment internal vs. external communications
4. **Calendar Hygiene:** Regularly review completed action items
5. **Platform Bridging:** Verify recipient accessibility across ecosystems

**Example Scenario:**
1. Morning sync meeting appears in Google Calendar
2. Attached Google Doc contains discussion notes
3. Action items extracted and assigned
4. Summary emailed via Outlook to mixed-platform team
5. Follow-up task created in both calendar systems
```
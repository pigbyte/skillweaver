```yaml
---
name: "Daily Productivity Workflow"
description: "Automated daily workflow combining email processing, meeting action items, calendar management, and document reading"
version: "1.0"
author: "Enterprise Workflow Architect"
---

# Daily Productivity Workflow

## Service Overview

This coordinated workflow service provides executives, managers, and knowledge workers with an automated daily productivity routine that:
1. Processes incoming emails into actionable summaries
2. Converts meeting content into structured action plans
3. Manages calendar events and agendas
4. Processes reference documents
5. Creates a continuous loop for daily task management

**Business Value:**
- Reduces cognitive load of daily administrative tasks
- Creates structured follow-ups from unstructured communications
- Maintains continuity between different productivity tools
- Provides a single point of access for daily work preparation

**Intended Users:**
- Busy executives needing consolidated daily updates
- Project managers coordinating team actions
- Administrative professionals handling multiple workflows
- Remote workers managing distributed communications

**Usage Context:**
- Morning routine preparation
- Post-meeting follow-up processing
- End-of-day wrap-up activities
- Continuous task management cycles

## Usage

**Trigger Phrases:**
- "Prepare my daily work summary"
- "Process today's emails and meetings"
- "Generate my daily action plan"
- "Compile my morning briefing"

**Required Inputs:**
- Email account credentials (Gmail, Outlook, QQ Mail)
- Meeting transcripts or notes (when available)
- Calendar access permissions
- Reference documents (when applicable)

**Expected Outputs:**
- Consolidated daily email summary
- Structured meeting action items
- Calendar agenda updates
- Document extracts
- Continuous task loop initialization

**Example Invocations:**
1. "Process my Gmail inbox and prepare today's action items"
2. "Generate my daily summary including yesterday's project meeting notes"
3. "Prepare my morning briefing with emails, calendar, and client documents"

## Workflow Description

### Stage 1: Email Processing (email-daily-summary)
- **Role:** Creates structured daily digest from email accounts
- **Inputs:** Email credentials, browser mode preferences
- **Outputs:** Email list (JSON), summary text, optional screenshots
- **Hand-off:** Meeting content for action item processing

The email processing output provides structured message content that may contain meeting invitations, project updates, or action requests that feed into the next stage.

### Stage 2: Meeting Action Processor (meeting-to-action)
- **Role:** Converts meeting content into structured follow-ups
- **Inputs:** Meeting transcripts/notes, participant list, date format preferences
- **Outputs:** Meeting summary, action items (JSON), follow-up drafts
- **Hand-off:** Calendar management for scheduling

The structured action items and identified follow-ups provide clear inputs for calendar scheduling and task management in the next stage.

### Stage 3: Calendar Management (gcalcli-calendar)
- **Role:** Manages Google Calendar events and agendas
- **Inputs:** Date ranges, search queries, calendar selection
- **Outputs:** Human-readable agenda, search results
- **Hand-off:** Document processing for reference materials

The calendar output may contain references to documents or materials needed for scheduled meetings or tasks, feeding into the document processing stage.

### Stage 4: Document Processor (read-word)
- **Role:** Extracts content from reference documents
- **Inputs:** Document file paths
- **Outputs:** Extracted document text
- **Hand-off:** Email processing for new daily cycle

The document extracts may contain reference information or action items that should be incorporated into the next daily processing cycle.

## Output Format

**Standard Hand-off Structure:**
```json
{
  "task_continuity": {
    "cycle_id": "timestamp-based-identifier",
    "previous_stage": "stage-name",
    "next_actions": ["actionable items"]
  },
  "content": {
    "structured_data": {},
    "human_summary": ""
  }
}
```

**Continuity Fields:**
- `cycle_id`: Maintains workflow continuity across stages
- `previous_stage`: Tracks workflow progression
- `next_actions`: Carries forward pending items between stages

## Examples and Best Practices

**Effective Usage Patterns:**
1. Morning routine: Start with email processing, then handle meetings and calendar
2. Post-meeting: Process meeting notes immediately after sessions
3. Document review: Process reference materials before relevant meetings

**Integration Tips:**
- Maintain consistent timezone settings across stages
- Use uniform naming conventions for projects and contacts
- Process documents before related calendar events when possible

**Continuity Maintenance:**
- Review hand-off items between stages
- Verify calendar entries against action items
- Flag important emails for next-day follow-up
```
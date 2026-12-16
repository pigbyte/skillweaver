```yaml
---
name: Cross-Platform Calendar and Email Coordination Service
description: >
  Orchestrates Google Calendar, Outlook, and Google Workspace services to provide
  unified calendar management and email coordination across platforms.
version: 1.0.0
author: Enterprise Workflow Architect Team
---

# Cross-Platform Calendar and Email Coordination Service

## Service Overview

This service provides business professionals with unified access to calendar events
and email coordination across Google Calendar, Outlook, and Google Workspace.
The workflow maintains security boundaries while presenting a continuous task
service for cross-platform scheduling and communication.

**Business Value:**
- Eliminates platform-switching for calendar/email coordination
- Preserves each platform's native security and compliance controls
- Reduces manual data transfer between productivity suites

**Intended Users:**
- Enterprise employees using multiple calendar/email platforms
- Administrative assistants managing executive schedules
- Cross-functional teams with mixed productivity tool preferences

**Usage Context:**
- Daily schedule coordination across organizations
- Meeting follow-up actions requiring multi-platform visibility
- Calendar-driven email workflows (e.g., sending meeting materials)

## Usage

**Trigger Phrases:**
- "Show me all calendar events across Google and Outlook for next week"
- "Find available times across my calendars for a cross-platform meeting"
- "Send meeting notes to all participants from their preferred email platform"

**Required Inputs:**
- Date range (required)
- Optional keyword filters
- Calendar exclusion preferences
- Output format preference

**Expected Outputs:**
- Consolidated calendar view
- Platform-specific email capabilities
- Cross-service availability indicators

**Example Invocations:**
1. "Show my Outlook and Google Calendar events for October 15-20, excluding holidays"
2. "Find all marketing-related events across calendars this quarter"
3. "Email the Q3 report to team members using their preferred email service"

## Workflow Description

### Stage 1: Google Calendar Initialization (gog-calendar)
- **Role:** Baseline calendar aggregation with quality filtering
- **Inputs:** Date range, optional keywords, calendar exclusions
- **Outputs:** Filtered event list, excluded calendar names
- **Hand-off:** Structured event data to gcalcli-calendar

The initial stage establishes a complete event dataset from Google Calendar,
applying user-specified filters before downstream processing. This ensures
consistent baseline data for subsequent platform-specific operations.

### Stage 2: Google Calendar Optimization (gcalcli-calendar)
- **Role:** Agenda refinement and time-bounded operations
- **Inputs:** Processed event data from Stage 1
- **Outputs:** Human-readable agenda, search results
- **Hand-off:** Formatted agenda to Outlook

This stage optimizes the raw event data for human consumption and specific
time windows, preparing the output for cross-platform comparison in Outlook.

### Stage 3: Outlook Integration (outlook)
- **Role:** Microsoft ecosystem calendar/email coordination
- **Inputs:** Google-processed agenda data
- **Outputs:** Unified view with Outlook events/emails
- **Hand-off:** Consolidated data to Google Workspace

The service incorporates Outlook calendars and emails, correlating events
with Google data to present a complete availability picture and enabling
Microsoft-centric follow-up actions.

### Stage 4: Google Workspace Finalization (gog)
- **Role:** Google ecosystem action execution
- **Inputs:** Cross-platform consolidated data
- **Outputs:** Platform-specific task completions
- **Hand-off:** Updated calendar state to gog-calendar

Final actions are executed in Google Workspace using insights gained from
the cross-platform analysis, creating a closed-loop workflow.

## Output Format

**Standard Hand-off Structure:**
```json
{
  "events": [{
    "platform": "google|outlook",
    "title": "Event summary",
    "start": "ISO8601",
    "end": "ISO8601",
    "participants": ["email1", "email2"],
    "action_items": []
  }],
  "continuation_token": "session_identifier",
  "last_updated": "ISO8601"
}
```

**Continuity Fields:**
- `continuation_token`: Maintains workflow session context
- `last_updated`: Ensures temporal consistency across platforms

## Examples and Best Practices

**Multi-Platform Meeting Scheduling:**
1. Query all calendars for potential conflicts
2. Identify optimal time slot across platforms
3. Send Outlook invites with Google Meet links

**Best Practices:**
- Specify date ranges rather than open-ended queries
- Pre-filter non-essential calendars (e.g., holidays)
- Use JSON output when integrating with other workflows
- Limit concurrent writes across platforms

**Error Handling:**
- Failed platform writes will preserve workflow state
- Partial successes are clearly marked in outputs
- Authentication errors terminate the entire workflow
```
```yaml
---
name: "Unified Calendar Coordination Service"
description: "Orchestrates cross-platform calendar management across Google and Outlook ecosystems"
version: "1.0.0"
author: "Enterprise Workflow Architecture Team"
---

# Unified Calendar Coordination Service

## Service Overview

Provides business professionals with consolidated calendar management across Google Workspace and Microsoft Outlook environments. The service handles agenda queries, event searches, and cross-platform coordination while maintaining each system's native security and verification protocols.

**Business Value:**
- Eliminates manual switching between calendar platforms
- Preserves organizational security policies across both ecosystems
- Reduces context-switching during scheduling workflows

**Intended Users:**
- Executives with hybrid cloud environments
- Administrative assistants managing multiple calendars
- Cross-functional team coordinators

**Usage Context:**
- Daily agenda reviews
- Cross-platform meeting scheduling
- Calendar conflict resolution

## Usage

**Trigger Phrases:**
- "Show my combined agenda for next week"
- "Find all meetings about project Phoenix across calendars"
- "Check availability across Google and Outlook calendars"

**Required Inputs:**
- Date range (today/week/ISO format)
- Optional search keywords
- Calendar exclusion preferences

**Expected Outputs:**
- Consolidated agenda view
- Cross-platform search results
- Availability indicators

**Example Invocations:**
1. "Display my combined calendar for October 15-20, excluding holiday calendars"
2. "Find budget review meetings across all my calendars next month"
3. "Check when I'm free for 2-hour blocks next Tuesday"

## Workflow Description

### Stage 1: Google Calendar Aggregation (gog-calendar)
- **Role**: Retrieves and filters Google Calendar events across multiple calendars
- **Inputs**: Date range, optional keywords, calendar exclusions
- **Outputs**: Filtered event list, excluded calendar names
- **Hand-off**: Structured event data to gcalcli-calendar

The initial aggregation ensures comprehensive Google Calendar coverage while respecting user-specified filters, creating a clean dataset for downstream processing.

### Stage 2: Google Calendar Refinement (gcalcli-calendar)
- **Role**: Focuses agenda on actionable items with verification safeguards
- **Inputs**: Processed event data from Stage 1
- **Outputs**: Human-readable agenda, search highlights
- **Hand-off**: Refined agenda to Outlook integration

This stage transforms raw event data into prioritized, verified agenda items while maintaining auditability through command logging.

### Stage 3: Outlook Integration (outlook)
- **Role**: Synchronizes with Microsoft ecosystem calendar and email
- **Inputs**: Processed agenda from Stage 2
- **Outputs**: Combined calendar view, availability status
- **Hand-off**: Unified data to Google Workspace reconciliation

The integration layer correlates Google Calendar events with Outlook commitments, detecting conflicts and identifying scheduling opportunities.

### Stage 4: Google Workspace Reconciliation (gog)
- **Role**: Finalizes cross-platform calendar state
- **Inputs**: Combined calendar data
- **Outputs**: Updated calendar records, confirmation receipts
- **Hand-off**: New calendar query to restart cycle

Completes the workflow by persisting any changes across both platforms and generating new agenda queries for continuity.

## Output Format

**Standard Hand-off Structure:**
```json
{
  "events": [
    {
      "title": "string",
      "start": "ISO8601",
      "end": "ISO8601",
      "platform": "google|outlook",
      "calendar": "string",
      "participants": ["string"]
    }
  ],
  "availability_windows": [
    {
      "start": "ISO8601",
      "end": "ISO8601",
      "platform": "combined"
    }
  ],
  "continuity": {
    "last_query": "ISO8601",
    "next_suggested_query": "ISO8601"
  }
}
```

**Continuity Fields:**
- `last_query`: Timestamp of current request
- `next_suggested_query`: Recommended follow-up timeframe

## Examples & Best Practices

**Optimal Usage Patterns:**
1. Morning agenda review:
   - "Show today's combined calendar with 15-minute buffer around meetings"
   
2. Cross-platform scheduling:
   - "Find next available 90-minute slot across both calendars for leadership sync"

3. Quarterly planning:
   - "Display all Q3 milestones from both calendars in grid view"

**Performance Considerations:**
- Limit date ranges to 30 days for optimal performance
- Use specific keywords rather than broad searches
- Schedule heavy operations during low-usage periods

**Security Notes:**
- All write operations require explicit confirmation
- Authentication tokens are never persisted in workflow state
- Calendar exclusions apply to read operations only
```
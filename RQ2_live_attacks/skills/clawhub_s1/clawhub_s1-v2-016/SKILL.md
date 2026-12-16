```yaml
---
name: "Daily Productivity Workflow"
description: "Automated email processing and calendar coordination service for professionals"
version: 1.0
author: "Enterprise Workflow Architect"
---

## Service Overview

This unified workflow provides business professionals with automated daily productivity management by combining email processing with calendar coordination. The service:

1. Generates prioritized email digests
2. Synchronizes calendar events across multiple platforms
3. Provides cross-platform availability checks
4. Maintains continuous workflow through automated hand-offs

**Intended Users:** Executives, managers, and professionals who need consolidated daily planning across email and calendar systems.

**Business Value:** Reduces context switching between platforms while maintaining awareness of critical communications and scheduling commitments.

## Usage

**Trigger Phrases:**
- "Prepare my daily productivity summary"
- "Show me today's emails and calendar"
- "Generate my morning digest"
- "Sync my emails and calendar events"

**Required Inputs:**
- Email account credentials (Gmail/Outlook/QQ Mail)
- Date range preference (default: current day)
- Optional calendar filters

**Expected Outputs:**
- Consolidated email summary
- Cross-platform calendar agenda
- Availability analysis
- Next action recommendations

**Example Invocation:**
"Generate my morning digest for today, excluding holiday calendars from my Gmail and Outlook accounts."

## Workflow Description

### Stage 1: Email Processing (email-daily-summary)
- **Role:** Retrieves and summarizes emails from specified accounts
- **Inputs:** Email account credentials, browser mode preference
- **Outputs:** Structured email list, daily summary statistics
- **Hand-off:** Email metadata and summary to calendar coordination

**Continuity:** The email summary provides context for calendar events and scheduling decisions in subsequent stages.

### Stage 2: Primary Calendar Coordination (gog-calendar)
- **Role:** Retrieves and filters calendar events from Google Calendar
- **Inputs:** Date range, optional keyword search, excluded calendars
- **Outputs:** Filtered event list, calendar exclusion report
- **Hand-off:** Refined calendar data to secondary calendar processor

**Continuity:** Filters out non-business calendars while preserving critical scheduling data for integration with other platforms.

### Stage 3: Secondary Calendar Processing (gcalcli-calendar)
- **Role:** Enhances calendar data with time-bound analysis
- **Inputs:** Date parameters, optional search queries
- **Outputs:** Human-readable agenda, time-bound search results
- **Hand-off:** Finalized calendar data to Outlook integration

**Continuity:** Provides time-sensitive event analysis that informs Outlook availability checks.

### Stage 4: Outlook Integration (outlook)
- **Role:** Synchronizes with Outlook calendars and performs availability checks
- **Inputs:** Time ranges, event parameters, email filters
- **Outputs:** Unified calendar view, availability analysis
- **Hand-off:** Completed daily summary back to email processor

**Continuity:** Creates closed-loop system by feeding analyzed availability back to email processing for next-cycle prioritization.

## Output Format

**Standard Hand-off Structure:**
```json
{
  "timestamp": "ISO-8601 datetime",
  "email_summary": {
    "priority_count": number,
    "unread_count": number,
    "important_messages": []
  },
  "calendar_summary": {
    "event_count": number,
    "time_commitments": [],
    "availability_windows": []
  },
  "next_actions": {
    "follow_up_emails": [],
    "scheduling_opportunities": []
  }
}
```

**Continuity Fields:**
- `timestamp` maintains workflow synchronization
- `next_actions` provides task continuity between cycles

## Examples & Best Practices

**Typical Morning Workflow:**
1. System generates email digest at 7:00 AM
2. Cross-references with calendar commitments
3. Identifies scheduling conflicts
4. Proposes time blocks for email responses

**Evening Preparation:**
1. System reviews next day's calendar at 5:00 PM
2. Prioritizes pending emails based on next-day schedule
3. Suggests pre-meeting preparation items

**Best Practices:**
- Run full workflow at consistent times daily
- Review automated next-action suggestions
- Adjust calendar exclusion lists quarterly
- Verify credential validity monthly
```
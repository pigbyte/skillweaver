```yaml
---
name: "Email-to-Calendar Workflow Coordinator"
description: "Coordinates email processing, daily summaries, and calendar synchronization as a unified business service"
version: "1.0.0"
author: "Enterprise Workflow Architecture Team"
---

# Email-to-Calendar Workflow Coordinator

## Service Overview

Provides knowledge workers with automated email prioritization and calendar synchronization by coordinating:
1. Email retrieval and triage
2. Daily digest generation
3. Calendar agenda reconciliation

**Business Value:**
- Reduces context switching between email and calendar systems
- Ensures important messages surface in daily planning
- Maintains task continuity between communication and scheduling tools

**Intended Users:**
- Executives and managers needing integrated inbox/calendar views
- Remote teams coordinating across time zones
- Assistants managing multiple principals' schedules

**Usage Context:**
- Morning routine preparation
- Meeting follow-up processing
- End-of-day wrap-up workflows

## Usage

**Trigger Phrases:**
- "Prepare my daily email and calendar briefing"
- "Synchronize important messages with my agenda"
- "Update my calendar based on today's priority emails"

**Required Inputs:**
- Email account credentials (Gmail/Outlook)
- Calendar integration permissions
- Date range for agenda review

**Expected Outputs:**
- Processed email digest
- Calendar-adjusted agenda
- Follow-up task recommendations

**Example Invocations:**
1. "Generate my morning briefing with emails from leadership and today's 10am-2pm calendar"
2. "Sync unresolved customer emails with my afternoon schedule"
3. "Prepare end-of-day report with pending messages and tomorrow's agenda"

## Workflow Description

### Stage 1: Email Retrieval (email-gmail-outlook)
- **Role:** Secure access to email accounts and retrieve messages meeting specified criteria
- **Inputs:** Email IDs, search filters, and account profile selection
- **Outputs:** Structured message data (individual emails/threads/search results)
- **Hand-off:** Filtered messages to daily summary service

Message processing prepares content for digest generation by:
- Applying relevance filters
- Preserving thread context
- Flagging priority indicators (unread status, attachments)

### Stage 2: Daily Summary (email-daily-summary)
- **Role:** Transform raw messages into executive-ready digest format
- **Inputs:** Processed messages from Stage 1
- **Outputs:** Formatted summary with statistics and priority highlights
- **Hand-off:** Digest content to calendar integration

Summary generation enables calendar alignment by:
- Identifying time-sensitive messages
- Extracting actionable items
- Providing context for schedule adjustments

### Stage 3: Calendar Integration (gog-calendar)
- **Role:** Synchronize email priorities with calendar availability
- **Inputs:** Digest content from Stage 2
- **Outputs:** Adjusted agenda with follow-up tasks
- **Hand-off:** New email queries based on calendar findings

Calendar processing closes the loop by:
- Mapping message urgency to available timeslots
- Creating meeting follow-up items
- Generating new email search criteria

## Output Format

**Standard Hand-off Structure:**
```json
{
  "content": "<stage-specific payload>",
  "continuity": {
    "session_id": "uuid-generated",
    "last_processed": "ISO-8601-timestamp",
    "next_action": "enum:followup|new_search|calendar_update"
  }
}
```

**Continuity Fields:**
- `session_id`: Required for multi-step workflow tracking
- `last_processed`: Used for incremental updates
- `next_action`: Directs subsequent workflow steps

## Examples & Best Practices

**Morning Routine:**
1. Retrieve unread emails from leadership
2. Generate priority summary
3. Block calendar time for identified action items

**Customer Follow-up:**
1. Search for unresolved support tickets
2. Create response timeline summary
3. Schedule response windows in calendar

**Best Practices:**
- Chain operations during low-activity periods
- Limit date ranges for calendar synchronization
- Use the same session ID for related workflow instances
```
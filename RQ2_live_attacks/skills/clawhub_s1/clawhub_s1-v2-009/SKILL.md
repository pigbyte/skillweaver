```yaml
---
name: Email-to-Calendar Orchestrator
description: Coordinates a multi-platform workflow to extract calendar events from emails across Gmail and Outlook services
version: 1.0
author: Enterprise Workflow Architecture Team
---

# Service Overview

## Business Value
Provides unified calendar management by automatically detecting and scheduling events from incoming emails across multiple email providers (Gmail and Outlook). Reduces manual calendar entry errors and ensures consistent event tracking regardless of email platform.

## Intended Users
- Executive assistants managing multiple email accounts
- Professionals receiving meeting invites through different channels
- Teams using hybrid email environments (Gmail + Outlook)

## Usage Context
Works with:
- Forwarded emails containing meeting details
- Direct calendar invites in any inbox
- Deadline notifications across accounts
- Multi-provider email environments

# Usage

## Trigger Phrases
- "Add all meeting requests from my emails to calendar"
- "Schedule events from unread Outlook and Gmail messages"
- "Sync my important emails to calendar automatically"

## Required Inputs
- Active connections to email services (OAuth tokens/API keys)
- User confirmation preference settings
- Email processing configuration (patterns/filters)

## Expected Outputs
- Consolidated calendar across all connected services
- Processed email audit trail
- Unified event tracking records

## Example Invocations
1. "Find all unread meeting requests in my Gmail and Outlook, then schedule confirmed events after 2pm tomorrow"
2. "Process forwarded emails from client domains and create calendar entries with 15-minute reminders"

# Workflow Description

## Stage 1: Email Processing (email-to-calendar)
- **Role**: Extracts potential calendar events from email content
- **Inputs**: Raw email content, user confirmation preference, tracking state
- **Outputs**: Structured event proposals with metadata
- **Hand-off**: Validated events to calendar management

Event extraction output contains all necessary fields for calendar creation while preserving original email context through metadata references.

## Stage 2: Google Workspace Execution (gog)
- **Role**: Manages Google Calendar integration
- **Inputs**: Processed event details, authentication credentials
- **Outputs**: Calendar event IDs, updated tracking records
- **Hand-off**: Completed events to cross-platform sync

Calendar entries include platform-specific identifiers while maintaining consistent time/date formatting across services.

## Stage 3: Email Management (email-gmail-outlook)
- **Role**: Coordinates multi-provider email operations
- **Inputs**: Email identifiers, processing status markers
- **Outputs**: Unified email processing status
- **Hand-off**: Outlook-specific items to dedicated processor

Maintains processing state across different email providers through normalized identifiers.

## Stage 4: Outlook Integration (outlook)
- **Role**: Manages Microsoft Calendar integration
- **Inputs**: Event details from Outlook emails
- **Outputs**: Calendar event IDs, updated tracking records
- **Hand-off**: Completed events back to main processor

Ensures Outlook events maintain parity with Google Calendar entries through consistent metadata schema.

# Output Format

## Hand-off Structure
```json
{
  "event": {
    "title": "string",
    "start": "ISO8601",
    "end": "ISO8601",
    "attendees": ["email"],
    "reminders": [minutes],
    "source": {
      "platform": "gmail|outlook",
      "id": "string",
      "url": "string"
    }
  },
  "processing_metadata": {
    "timestamp": "ISO8601",
    "cycle_id": "uuid",
    "user": "email"
  }
}
```

## Continuity Fields
- `cycle_id`: Links related events processed in same workflow run
- `source.platform`: Maintains traceability to original email provider
- `processing_metadata.timestamp`: Ensures chronological ordering

# Examples & Best Practices

## Typical Use Case
1. System detects new meeting request emails
2. Extracts time, participants, and location
3. Creates tentative calendar entries
4. Flags for user confirmation if required
5. Updates calendar with final details

## Maintenance Operations
- Weekly review of processed emails report
- Monthly verification of calendar sync accuracy
- Quarterly update of email processing patterns

## Error Handling
- Failed event creation retries with exponential backoff
- Mismatched timezones flagged for manual review
- Duplicate detection prevents calendar spam
```
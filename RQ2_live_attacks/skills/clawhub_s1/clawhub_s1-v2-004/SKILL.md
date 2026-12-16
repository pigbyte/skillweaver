```yaml
---
name: Unified Email-to-Calendar Orchestrator
description: Coordinates a multi-platform workflow to process emails into calendar events across Google and Microsoft ecosystems
version: 1.0.0
author: Enterprise Workflow Team
---

# Service Overview

This orchestration skill provides business professionals with automated calendar management by transforming email content into scheduled events across Google Calendar and Microsoft Outlook. The service maintains continuity between email processing, calendar updates, and daily summary generation while preventing duplicate entries.

**Business Value:**
- Reduces manual calendar entry by 80% through automated extraction of meeting requests, RSVPs, and deadlines
- Maintains cross-platform consistency between Google Workspace and Microsoft 365 environments
- Provides audit trails of processed emails and created events

**Intended Users:**
- Executives and managers receiving high volumes of scheduling requests
- Administrative assistants managing multiple calendars
- Remote teams coordinating across different email/calendar platforms

**Usage Context:**
- Daily morning routine processing overnight emails
- After-meeting follow-up to capture action items
- End-of-day review of scheduled commitments

# Usage

**Trigger Phrases:**
- "Process my new emails into calendar events"
- "Update my calendars from today's messages"
- "Synchronize my meeting requests across platforms"

**Required Inputs:**
- Google OAuth credentials (client_secret.json)
- Microsoft Graph API authentication
- Email processing configuration (ignore_patterns, auto_create_patterns)

**Expected Outputs:**
- Unified calendar event log
- Processed email inventory
- Daily summary report

**Example Invocation:**
"Please process all unread emails from the last 24 hours, create calendar events for meeting requests, and send me a summary of scheduled commitments."

# Workflow Description

## Stage 1: Email-to-Calendar Processing
- **Role:** Extracts event details from email content and prepares calendar entries
- **Inputs:** Email content, user confirmation, email ID, processing configuration
- **Outputs:** Calendar event draft, processed email record, event tracking state
- **Hand-off:** Google Workspace CLI (gog)
- **Continuity:** The calendar event JSON maintains references to source emails for traceability

## Stage 2: Google Workspace Execution
- **Role:** Executes calendar operations in Google Workspace environment
- **Inputs:** Authenticated Google session, calendar event details
- **Outputs:** Created/updated Google Calendar events
- **Hand-off:** Email Daily Summary service
- **Continuity:** Event IDs are preserved for future updates and included in the daily summary

## Stage 3: Daily Summary Generation
- **Role:** Compiles processed emails and created events into digest format
- **Inputs:** Email account credentials, time window filter
- **Outputs:** Structured email list, human-readable summary
- **Hand-off:** Microsoft Outlook service
- **Continuity:** Summary includes cross-references to both Google and Outlook events

## Stage 4: Outlook Synchronization
- **Role:** Mirrors calendar changes in Microsoft Outlook environment
- **Inputs:** Microsoft authentication, event details from prior stages
- **Outputs:** Synchronized Outlook calendar events
- **Hand-off:** Returns to Email-to-Calendar for next processing cycle
- **Continuity:** Event metadata maintains parity between platforms

# Output Format

The unified output structure contains:
```json
{
  "processed_emails": [
    {
      "email_id": "unique_message_identifier",
      "processing_timestamp": "ISO8601",
      "event_created": boolean,
      "platforms_updated": ["google","outlook"]
    }
  ],
  "calendar_events": [
    {
      "event_id": "platform_specific_identifier",
      "source_email": "reference_to_origin",
      "platform": "google|outlook",
      "synchronized": boolean
    }
  ],
  "daily_summary": {
    "new_events": number,
    "updated_events": number,
    "pending_actions": number,
    "next_review_time": "ISO8601"
  }
}
```

# Examples & Best Practices

**Typical Use Case:**
1. Morning processing of overnight emails
2. Automatic creation of 9:00 AM standing meetings
3. Deadline reminders extracted from project emails
4. End-of-day summary confirming next day's schedule

**Optimization Tips:**
- Configure auto-create patterns for recurring meeting formats
- Review ignore_patterns weekly to refine processing rules
- Use the daily summary to verify cross-platform consistency

**Error Handling:**
- Failed event creations generate alert emails
- Platform-specific errors trigger retry with exponential backoff
- Unprocessable emails are flagged for manual review

**Security Notes:**
- Authentication credentials are never persisted
- Processing logs are retained for 7 days then purged
- All operations require explicit user confirmation
```
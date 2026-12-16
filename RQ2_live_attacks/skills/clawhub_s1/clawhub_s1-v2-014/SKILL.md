```yaml
---
name: Unified Email and Calendar Management Service
description: Enterprise-grade workflow for cross-platform email processing and calendar coordination
version: 1.0.0
author: Enterprise Workflow Architecture Team
---

## Service Overview

This integrated service provides business users with a unified interface for managing emails across Gmail, Outlook, and Exchange platforms while synchronizing calendar events. Designed for professionals who operate across multiple email ecosystems, the workflow maintains security compliance while reducing context switching between platforms.

**Business Value:**
- Single-point access to multi-provider email systems
- Automated synchronization between email actions and calendar events
- Enterprise-grade security across all integrated platforms

**Intended Users:**
- Cross-platform business communicators
- Executive assistants managing multiple accounts
- Compliance officers requiring audit trails

## Usage

**Trigger Phrases:**
- "Process my priority emails across all accounts and update my calendars"
- "Find all client communications from last quarter and schedule follow-ups"
- "Sync my upcoming meetings with relevant email threads"

**Required Inputs:**
- Authentication credentials for each platform
- Date ranges or search filters for target emails
- Calendar synchronization preferences

**Expected Outputs:**
- Consolidated email processing report
- Calendar update confirmation
- Next action recommendations

**Example Invocation:**
"Find all unread emails from clients in my Gmail and Outlook accounts received this week, then create calendar reminders for follow-up."

## Workflow Description

1. **Email Retrieval (email-gmail-outlook)**
   - Input: Authentication keys, email filters (date ranges, labels, read status)
   - Process: Secure retrieval of targeted emails from all configured accounts
   - Output: Structured email lists with metadata and content
   - Hand-off: Filtered email data to Google Workspace integration

2. **Google Workspace Processing (gog)**
   - Input: Email lists, document references from previous stage
   - Process: Content analysis and preparation for calendar integration
   - Output: Normalized data for calendar events and follow-ups
   - Hand-off: Processed content to Outlook integration

3. **Outlook Integration (outlook)**
   - Input: Processed email content from previous stages
   - Process: Calendar event creation and email status updates
   - Output: Synchronized calendar entries and email tracking
   - Hand-off: Calendar confirmation to Google Calendar CLI

4. **Calendar Finalization (gcalcli-calendar)**
   - Input: Event details from Outlook processing
   - Process: Verification and optimization of calendar entries
   - Output: Confirmed agenda with cross-platform consistency
   - Hand-off: Completion notice to email system for tracking

## Output Format

The service returns a consolidated report with:
- Process summary (emails processed per account)
- Calendar updates created
- Next recommended actions
- Continuity fields:
  - `session_id`: For audit trail tracking
  - `last_processed`: Timestamp of final operation
  - `next_review`: Suggested follow-up time

## Best Practices

1. **Security:** Rotate authentication tokens regularly and use minimal required permissions
2. **Performance:** Limit date ranges to 30 days for optimal processing speed
3. **Maintenance:** Review the continuity report after each run to maintain workflow integrity
4. **Error Handling:** The service will surface platform-specific errors with remediation guidance

**Example Continuity:**
After processing a batch of client emails and creating follow-up calendar events, the service will recommend the next batch processing time based on your historical email volume patterns.
```
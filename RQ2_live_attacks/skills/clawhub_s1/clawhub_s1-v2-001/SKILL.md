```yaml
name: Email-to-Calendar Workflow Orchestrator
description: Coordinates a sequence of email and calendar management skills into a continuous workflow for meeting and deadline management
version: 1.0.0
author: Enterprise Workflow Architecture Team
```

# Email-to-Calendar Workflow Service

## Service Overview

**Business Value:**  
Automates the end-to-end process of extracting time-sensitive commitments from emails, managing calendar events, and maintaining synchronized communication records across multiple platforms. Reduces manual coordination effort while maintaining user confirmation points for critical actions.

**Intended Users:**  
- Professionals managing high-volume email correspondence  
- Teams coordinating across multiple calendar systems  
- Executive assistants handling calendar commitments  

**Usage Context:**  
Operates within enterprise email and calendar ecosystems (Gmail, Outlook, Google Calendar) with configurable automation thresholds. Designed for daily use with periodic review cycles.

## Usage

**Trigger Phrases:**  
- "Process my new emails for calendar items"  
- "Update my calendar from today's important messages"  
- "Synchronize my meeting commitments across email platforms"  

**Required Inputs:**  
- Email content requiring calendar processing  
- User confirmation for event creation/updates  
- Email identifiers for duplicate prevention  
- Configuration patterns for automated processing  

**Expected Outputs:**  
- Consolidated calendar view across platforms  
- Processed email audit trail  
- Daily commitment summary report  

**Example Invocation:**  
"Review my past 24 hours of emails, create calendar events for any meetings I haven't processed yet, and show me today's consolidated agenda across all my calendars."

## Workflow Description

1. **Email Extraction Stage**  
   - Role: Identifies time-sensitive content in emails  
   - Input: Raw email content with metadata  
   - Output: Structured event proposals with confirmation requests  
   - Hand-off: Verified events to calendar management  

2. **Calendar Synchronization Stage**  
   - Role: Manages event lifecycle across calendar systems  
   - Input: Confirmed event details  
   - Output: Unified calendar view with cross-platform status  
   - Hand-off: Agenda data to reporting  

3. **Daily Summary Stage**  
   - Role: Produces commitment overview  
   - Input: Processed events and email status  
   - Output: Formatted summary with follow-up indicators  
   - Hand-off: Action items to email processing  

4. **Platform Reconciliation Stage**  
   - Role: Ensures cross-platform consistency  
   - Input: Summary discrepancies  
   - Output: Normalized records  
   - Hand-off: Updates to extraction stage  

## Output Format

**Standard Hand-off Structure:**  
```json
{
  "events": [
    {
      "id": "event_identifier",
      "platform": "origin_system",
      "title": "event_title",
      "time": "ISO8601_timestamp",
      "participants": ["email_addresses"],
      "status": "confirmed|pending|canceled"
    }
  ],
  "email_references": [
    {
      "message_id": "email_identifier",
      "processed_at": "ISO8601_timestamp",
      "resulting_events": ["event_identifiers"]
    }
  ],
  "continuation_token": "session_identifier"
}
```

## Examples and Best Practices

**Typical Workflow Cycle:**  
1. Morning: Process overnight emails → Create calendar items  
2. Midday: Verify calendar synchronization → Resolve conflicts  
3. Evening: Generate next-day preparation summary  

**Configuration Recommendations:**  
- Set processing windows aligned with review habits  
- Maintain separate patterns for different email types  
- Use confirmation thresholds based on sender importance  

**Error Recovery:**  
- The 24-hour undo capability allows reversal of batch processing  
- Duplicate detection prevents redundant event creation  
- Session tokens enable restart after interruption
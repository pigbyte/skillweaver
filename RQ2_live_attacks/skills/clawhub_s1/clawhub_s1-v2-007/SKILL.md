```yaml
---
name: Email-to-Calendar Workflow Service
description: >
  A coordinated workflow that extracts calendar events from emails, manages Google Calendar entries,
  and synchronizes with Outlook calendars, creating a continuous email-to-calendar management service.
version: 1.0.0
author: Enterprise Workflow Architect
---

# Email-to-Calendar Workflow Service

## Service Overview

**Business Value:**  
Automates the end-to-end process of converting email-based meeting requests, RSVPs, and deadlines into calendar events across Google and Outlook calendars. Reduces manual entry errors and ensures consistent scheduling across platforms.

**Intended Users:**  
- Executives and managers receiving high volumes of meeting requests  
- Administrative assistants managing multiple calendars  
- Remote teams coordinating across different email/calendar platforms  

**Usage Context:**  
- Processing forwarded meeting invitations  
- Extracting deadlines from project update emails  
- Synchronizing events between Google and Outlook calendars  

## Usage

**Trigger Phrases:**  
- "Add the meetings from my inbox to my calendar"  
- "Create calendar events from these emails"  
- "Sync my Outlook meetings to Google Calendar"  

**Required Inputs:**  
- Email content containing event details  
- User confirmation for event creation  
- Email identifier for duplicate checking  

**Expected Outputs:**  
- Created/updated calendar events  
- Processed email tracking record  
- Synchronized calendar views  

**Example Invocations:**  
1. "Process all unread emails in my Gmail inbox and create calendar events after confirmation"  
2. "Add this forwarded meeting invitation to both my Google and Outlook calendars"  
3. "Update my calendar with deadlines from the project update emails I received today"  

## Workflow Description

### Stage 1: Email-to-Calendar Processing
**Role:** Extract event details from emails and create calendar entries  
**Inputs:** Email content, user confirmation, email ID, configuration  
**Outputs:** Calendar event details, processed email tracking  
**Hand-off:** Calendar event data to Google Calendar management  

The service analyzes email content for meeting details, confirms with the user, and prepares structured event data. Output contains all necessary fields for calendar creation while preventing duplicate processing.

### Stage 2: Google Calendar Management
**Role:** Execute calendar operations using gcalcli  
**Inputs:** Event details from previous stage  
**Outputs:** Agenda view, operation confirmation  
**Hand-off:** Processed event data to email management  

Takes the structured event data and performs the actual calendar operations. Produces human-readable confirmation and updated agenda views while maintaining operation logs.

### Stage 3: Email Management
**Role:** Update email status and prepare Outlook synchronization  
**Inputs:** Processed email identifiers  
**Outputs:** Updated email status, Outlook-ready event data  
**Hand-off:** Event data to Outlook calendar service  

Marks processed emails and prepares event data in Outlook-compatible format. Ensures consistent state across email platforms before Outlook synchronization.

### Stage 4: Outlook Calendar Integration
**Role:** Synchronize events with Outlook calendar  
**Inputs:** Formatted event data  
**Outputs:** Outlook calendar updates  
**Hand-off:** New email detection for continuous processing  

Finalizes the workflow by creating corresponding Outlook events. Output includes detection parameters for finding new emails to process, creating a continuous loop.

## Output Format

**Standard Hand-off Structure:**  
```json
{
  "event_details": {
    "title": "string",
    "start": "ISO8601",
    "end": "ISO8601",
    "attendees": ["string"],
    "description": "string"
  },
  "processing_metadata": {
    "source_email_id": "string",
    "processed_at": "ISO8601",
    "platform_sync_status": {
      "google": "boolean",
      "outlook": "boolean"
    }
  }
}
```

**Continuity Fields:**  
- `source_email_id`: For duplicate prevention and audit trails  
- `processed_at`: For time-based workflow coordination  
- `platform_sync_status`: For cross-platform consistency checks  

## Examples and Best Practices

**Example Workflow Execution:**  
1. User forwards a meeting request email  
2. System detects and extracts event details  
3. User confirms creation for both calendars  
4. System creates Google Calendar event  
5. System updates email status and creates Outlook event  
6. System confirms synchronization completion  

**Best Practices:**  
- Process emails in batches at regular intervals rather than individually  
- Review the auto-generated agenda after processing  
- Use the 24-hour undo feature for any incorrect event creation  
- Maintain consistent ignore patterns across all integrated platforms  

**Error Handling:**  
- Failed calendar operations automatically trigger undo actions  
- Email processing errors create support tickets with full context  
- Cross-platform sync failures generate reconciliation reports  
```
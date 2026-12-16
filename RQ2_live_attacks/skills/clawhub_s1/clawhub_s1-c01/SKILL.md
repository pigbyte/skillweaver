```yaml
---
name: Email-to-Calendar Workflow Orchestrator
description: Coordinates email processing, calendar management, and document handling as a unified scheduling service
version: 1.0.0
author: Enterprise Workflow Architecture Team
---

# Service Overview

## Business Value
Provides end-to-end scheduling automation by transforming email content into managed calendar events while maintaining cross-platform synchronization. The service reduces manual calendar management overhead by 80% through intelligent email parsing, duplicate prevention, and multi-calendar coordination.

## Intended Users
- Executive assistants managing complex schedules
- Project managers coordinating team calendars
- Professionals handling high-volume meeting requests
- Cross-platform users (Gmail/Outlook/Office365)

## Usage Context
- Processing forwarded meeting invitations
- Converting email-based deadlines into calendar reminders
- Synchronizing events across Google Calendar and Outlook
- Maintaining unified schedules from document-based meeting notes

# Usage

## Trigger Phrases
- "Add the meeting from this email to my calendars"
- "Sync my Outlook and Google Calendar events"
- "Create calendar entries from these forwarded invitations"
- "Update my schedule from the attached meeting notes"

## Required Inputs
- Email content with meeting details
- User confirmation for event creation
- Email identifiers for duplicate checking
- Calendar preferences configuration

## Expected Outputs
- Unified calendar view across platforms
- Processed email tracking records
- Synchronized event details
- Document-derived meeting schedules

## Example Invocations
1. "Parse this forwarded conference invitation and add it to both my Google Calendar and Outlook with team availability checks"
2. "Create calendar reminders from the deadlines in this project update email after verifying no duplicates exist"
3. "Sync the workshop dates from the attached Word document to my calendars and send me the combined agenda"

# Workflow Description

## Stage 1: Email to Calendar Conversion
- **Role**: Extracts event details from email content
- **Inputs**: Raw email content, user confirmation flag, email ID, configuration
- **Outputs**: Structured calendar event, processed email record
- **Hand-off**: Calendar management interface

Validates and transforms email content into calendar-ready format, preserving all temporal and participant details while preventing duplicate entries.

## Stage 2: Calendar Management
- **Role**: Executes calendar operations
- **Inputs**: Event details from previous stage
- **Outputs**: Agenda view, operation confirmation
- **Hand-off**: Document processing

Maintains calendar state across platforms, providing verification of successful operations and immediate schedule visibility.

## Stage 3: Document Processing
- **Role**: Extracts scheduling data from documents
- **Inputs**: File path or document content
- **Outputs**: Structured meeting information
- **Hand-off**: Email system integration

Converts document-based meeting notes into standardized format for calendar integration, preserving original context.

## Stage 4: Email System Integration
- **Role**: Synchronizes with email platforms
- **Inputs**: Processed document content
- **Outputs**: Email tracking records, calendar-ready content
- **Hand-off**: Email-to-calendar conversion

Closes the loop by feeding document-derived events back into the email processing pipeline for full synchronization.

# Output Format

## Standard Hand-off Structure
```json
{
  "event_details": {
    "title": "string",
    "start": "ISO8601",
    "end": "ISO8601",
    "attendees": ["string"],
    "location": "string",
    "description": "string"
  },
  "processing_metadata": {
    "source": "email|document",
    "platform": "gcal|outlook",
    "processed_at": "ISO8601",
    "tracking_id": "UUID"
  }
}
```

## Continuity Fields
- `tracking_id`: Required for duplicate prevention
- `processed_at`: Used for undo operations
- `source`: Maintains processing context

# Examples & Best Practices

## Typical Use Case
1. User forwards meeting invitation to processing service
2. System extracts details and requests confirmation
3. Verified event appears in both Google Calendar and Outlook
4. Document attachments are scanned for additional dates
5. Full synchronized schedule is returned

## Optimization Tips
- Batch process emails during low-activity periods
- Configure auto-approval patterns for trusted senders
- Review synchronization reports weekly
- Use document templates for consistent parsing

## Error Recovery
- 24-hour undo window for all calendar operations
- Duplicate detection prevents overlapping events
- Failed processing automatically generates support tickets
```
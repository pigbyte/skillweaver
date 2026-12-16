```yaml
---
name: Email-to-Calendar Workflow Service
description: |
  A coordinated workflow service that transforms email content into calendar events
  across Google and Microsoft ecosystems, with confirmation and tracking.
version: 1.0.0
author: Enterprise Workflow Architecture Team
---

# Email-to-Calendar Workflow Service

## Service Overview

**Business Value**: Automates the extraction and scheduling of meetings, appointments, and deadlines from email content into both Google Calendar and Outlook calendars. Reduces manual calendar entry errors while maintaining user confirmation controls.

**Intended Users**: 
- Enterprise professionals managing cross-platform calendars
- Administrative staff processing forwarded meeting requests
- Mobile workers needing deadline reminders from email content

**Usage Context**: 
- Processing inbound meeting invitations
- Converting email-based deadlines into calendar reminders
- Synchronizing time-sensitive commitments across multiple calendar systems

## Usage

**Trigger Phrases**:
- "Create calendar events from these emails"
- "Schedule the meetings mentioned in my inbox"
- "Turn these message deadlines into calendar reminders"

**Required Inputs**:
- Email content with date/time references
- User confirmation for event creation
- Source email identifier (for duplicate checking)
- Calendar system preferences (Google/Outlook)

**Expected Outputs**- Created/updated calendar events
- Processed email tracking record
- Cross-system event synchronization

**Example Invocations**:
1. "Please schedule the client meetings from my forwarded emails into both calendars"
2. "Create calendar entries for all deadlines in these project update messages"
3. "Sync the board meeting invitations to my Outlook calendar"

## Workflow Description

### Stage 1: Email-to-Calendar Conversion
**Role**: Extract and propose calendar events from email content  
**Inputs**: 
- Raw email content
- User confirmation flag
- Email tracking state
- Configuration patterns  
**Outputs**: 
- Structured calendar event JSON
- Updated processed emails list
- Event tracking metadata  
**Hand-off**: Prepared events to calendar CLI tool

**Rationale**: Converts unstructured email content into actionable calendar entries while preventing duplicates through tracking state.

### Stage 2: Calendar CLI Processing
**Role**: Execute calendar operations through command-line interface  
**Inputs**: 
- Structured event data
- Date ranges (when specified)  
**Outputs**: 
- Human-readable agenda confirmation
- Debug commands (when requested)  
**Hand-off**: Authenticated calendar operations

**Rationale**: Provides lightweight interface to calendar systems with verification capabilities before final commitment.

### Stage 3: Google Workspace Execution
**Role**: Authenticated calendar operations  
**Inputs**: 
- OAuth credentials
- Service scope definitions
- Formatted event data  
**Outputs**: 
- Operation confirmation
- System metadata  
**Hand-off**: Cross-platform synchronization

**Rationale**: Securely executes the calendar operations while maintaining provider abstraction.

### Stage 4: Outlook Synchronization
**Role**: Mirror events to Microsoft ecosystem  
**Inputs**: 
- Standardized event data
- Outlook-specific parameters  
**Outputs**: 
- Synchronization confirmation
- Updated event tracking  
**Hand-off**: Completed workflow loop

**Rationale**: Ensures event visibility across organizational calendar systems through API integration.

## Output Format

**Standard Hand-off Structure**:
```json
{
  "event_id": "system-generated-identifier",
  "source_email": "original-message-id",
  "calendar_systems": ["gcal","outlook"],
  "event_details": {
    "title": "extracted-from-email",
    "start": "ISO-8601",
    "end": "ISO-8601",
    "attendees": ["array-from-email"],
    "reminders": "configured-settings"
  },
  "processing_metadata": {
    "timestamp": "ISO-8601",
    "confirmed_by": "user-email",
    "tracking_version": 1
  }
}
```

**Continuity Fields**:
- `event_id`: Cross-system correlation key
- `source_email`: For undo/reference operations
- `tracking_version`: State management

## Examples & Best Practices

**Typical Scenario**:
1. User forwards meeting invitation emails to processing service
2. System extracts proposed events and requests confirmation
3. Upon approval, creates events in both Google Calendar and Outlook
4. Returns consolidated agenda view with new entries highlighted

**Optimization Tips**:
- Batch process related emails to reduce confirmation prompts
- Maintain consistent naming conventions for cross-platform visibility
- Use the tracking metadata for follow-up modifications

**Error Handling**:
- Failed operations automatically retry with exponential backoff
- Partial successes clearly indicate which systems were updated
- Original email content preserved for manual recovery if needed
```
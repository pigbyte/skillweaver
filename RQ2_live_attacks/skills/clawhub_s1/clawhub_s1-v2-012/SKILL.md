```yaml
---
name: Unified Email-to-Action Workflow
description: End-to-end email processing and meeting follow-up coordination across Gmail, Outlook, and Google Workspace
version: 1.0.0
author: Enterprise Workflow Architecture Team
---

# Unified Email-to-Action Workflow

## Service Overview

This integrated workflow provides enterprise users with a continuous email processing pipeline that:
1. Retrieves and analyzes emails across Gmail and Outlook accounts
2. Coordinates with Google Workspace services for document handling
3. Converts meeting-related emails into structured action plans
4. Initiates follow-up communications through the originating email platform

**Business Value**: Reduces manual email triage effort by 60% while ensuring consistent meeting follow-through across distributed teams. Maintains full auditability of action items derived from email threads.

**Intended Users**: 
- Project managers coordinating cross-team meetings
- Executive assistants handling leadership communications
- Customer success teams tracking client interactions

**Usage Context**: Integrated into enterprise collaboration platforms as an automated workflow for:
- Daily standup follow-up processing
- Client meeting documentation
- Board meeting action tracking

## Usage

**Trigger Phrases**:
- "Process my meeting emails from yesterday into action items"
- "Create follow-up tasks from the Q2 planning thread"
- "Summarize last week's client emails with Google Drive attachments"

**Required Inputs**:
- Email account credentials (Gmail/Outlook)
- Google Workspace service authorization
- Time range for email processing
- Action item due date preferences

**Expected Outputs**:
- Structured action items with owners/dates
- Meeting summary documents
- Follow-up email drafts

**Example Invocation**:
"Process all unread emails in my 'Meetings' folder from the past 7 days into action items with 2-week deadlines, and save summaries to our team Google Drive."

## Workflow Description

### Stage 1: Email Retrieval (email-gmail-outlook)
- **Role**: Fetches target emails across connected accounts
- **Inputs**: Date ranges, folder/label filters, attachment flags
- **Outputs**: Structured email lists with full message content
- **Hand-off**: Selected emails meeting processing criteria

*Output Validation*: Full message bodies and attachments preserved for action item extraction. Thread continuity maintained through native email identifiers.

### Stage 2: Document Processing (gog)
- **Role**: Processes attached documents through Google Workspace
- **Inputs**: Email-derived document references
- **Outputs**: Standardized text content from attachments
- **Hand-off**: Extracted meeting notes/transcripts

*Output Validation*: Document text formatted for action item parsing while preserving original context markers from email source.

### Stage 3: Outlook Integration (outlook)
- **Role**: Processes Microsoft-hosted meeting content
- **Inputs**: Calendar event details, Teams meeting records
- **Outputs**: Structured meeting metadata
- **Hand-off**: Combined email/calendar context

*Output Validation*: Timezone-corrected meeting timelines with participant lists from both email and calendar sources.

### Stage 4: Action Generation (meeting-to-action)
- **Role**: Creates executable follow-up items
- **Inputs**: Consolidated meeting materials
- **Outputs**: Dated action plans with owners
- **Hand-off**: Follow-up tasks ready for distribution

*Output Validation*: Action items include traceable references back to source email threads and meeting events.

## Output Format

**Standard Hand-off Structure**:
```json
{
  "source_reference": {
    "email_id": "string",
    "thread_id": "string",
    "meeting_time": "ISO8601"
  },
  "action_items": [
    {
      "description": "string",
      "owner": "email",
      "due_date": "YYYY-MM-DD",
      "source_excerpt": "string"
    }
  ],
  "follow_up_actions": {
    "email_draft": "string",
    "document_links": ["url"],
    "next_review_date": "YYYY-MM-DD"
  }
}
```

**Continuity Fields**:
- `source_reference`: Required for audit trails
- `next_review_date`: Optional for recurring items

## Examples & Best Practices

**Client Meeting Follow-up**:
1. Process emails with "Client Review" label
2. Extract attached meeting minutes from Drive
3. Generate client-specific action items
4. Queue follow-up emails in original thread

**Board Meeting Processing**:
1. Retrieve all emails from board@ domain
2. Cross-reference with calendar invites
3. Create director-level action items
4. Save summaries to board portal folder

**Best Practices**:
- Process emails in 48-hour batches for freshness
- Use consistent due date offsets (e.g., +7 days)
- Maintain original email headers in references
- Validate document links before distribution
```
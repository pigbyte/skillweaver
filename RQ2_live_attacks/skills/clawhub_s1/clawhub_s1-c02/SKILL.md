```yaml
---
name: Email-to-Action Workflow
description: Unified service for email processing, meeting extraction, and action item generation
version: 1.0.0
author: Enterprise Workflow Team
---

# Email-to-Action Workflow

## Service Overview

This workflow provides business professionals with a continuous email-to-action pipeline that:
- Processes incoming messages across multiple email platforms
- Extracts meeting content from calendar events
- Converts discussions into structured action items
- Prepares follow-up communications

**Intended Users:**  
- Executives managing high-volume inboxes
- Project managers coordinating team actions
- Administrative staff processing meeting outcomes

**Usage Context:**  
Integrated into daily work routines for:
- Morning email triage sessions
- Post-meeting follow-up procedures
- End-of-day action item reconciliation

## Usage

**Trigger Phrases:**
- "Process my emails and extract action items"
- "Generate meeting follow-ups from today's calendar"
- "Create a daily action plan from my inbox"

**Required Inputs:**
- Email account credentials
- Microsoft Graph API access
- Preferred date/time formatting

**Expected Outputs:**
- Consolidated email digest
- Structured action items
- Draft follow-up messages

**Example Invocation:**
"From my Outlook and Gmail accounts:
1. Show important messages from today
2. Extract action items from my 2pm team meeting
3. Prepare follow-up emails for all open tasks"

## Workflow Description

### Stage 1: Email Daily Summary
- **Inputs:** Email account credentials, browser mode preference
- **Processing:** Authenticates to specified accounts and retrieves message overview
- **Outputs:** Structured email list with metadata (sender, subject, timestamps)
- **Hand-off:** Filters and passes relevant messages to email management system

*Rationale:* The summary provides the initial filtering layer to identify actionable messages while preserving full message access for downstream stages.

### Stage 2: Email Management (Gmail/Outlook)
- **Inputs:** API credentials, message identifiers from Stage 1
- **Processing:** Retrieves complete message content including attachments
- **Outputs:** Full email threads with body content and metadata
- **Hand-off:** Routes calendar events and meeting-related messages to Outlook processor

*Rationale:* This stage resolves references from the summary into complete message content required for action item extraction.

### Stage 3: Outlook Processing
- **Inputs:** Message IDs, calendar event details
- **Processing:** Extracts meeting content and participant lists
- **Outputs:** Structured meeting transcripts with timestamps
- **Hand-off:** Passes qualified meeting content to action item generator

*Rationale:* Normalizes various meeting formats (invites, minutes, recordings) into standardized transcripts for action extraction.

### Stage 4: Meeting-to-Action Conversion
- **Inputs:** Meeting transcripts, participant roles
- **Processing:** Analyzes discussions for decisions and commitments
- **Outputs:** Action items with owners/dates, follow-up email drafts
- **Hand-off:** Returns new actionable emails to daily summary queue

*Rationale:* Closes the loop by converting meeting outcomes into trackable tasks and communications.

## Output Format

**Standard Hand-off Structure:**
```json
{
  "task_id": "session-correlation-id",
  "timestamp": "ISO-8601",
  "content_type": "email|meeting|action",
  "items": [
    {
      "source": "message-id|event-id",
      "content": "extracted-text",
      "metadata": {
        "participants": [],
        "dates": []
      }
    }
  ],
  "next_actions": []
}
```

**Continuity Fields:**
- `task_id` maintains workflow instance correlation
- `timestamp` ensures chronological processing
- `content_type` directs proper stage routing

## Examples & Best Practices

**Typical Workflow:**
1. Morning digest identifies 3 meeting invites
2. System extracts 2 meeting transcripts
3. Generates 5 action items with owners
4. Creates 3 follow-up email drafts

**Optimization Tips:**
- Process emails in batches of 10-15 messages
- Review action items before sending follow-ups
- Use consistent naming for recurring meetings

**Error Handling:**
- Failed logins return to daily summary with auth flags
- Unprocessable meetings route to manual review queue
- Partial content continues with warning flags
```
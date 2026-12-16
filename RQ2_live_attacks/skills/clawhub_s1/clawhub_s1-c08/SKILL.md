```yaml
---
name: Unified Email and Calendar Management Service
description: A coordinated workflow for cross-platform email triage and calendar synchronization
version: 1.0.0
author: Enterprise Workflow Architecture Team
---

## Service Overview

This unified service provides business professionals with seamless email management and calendar synchronization across Gmail, Outlook, and Google Workspace platforms. The workflow handles:

- Cross-platform email search and retrieval
- Threaded message processing
- Calendar event verification and creation
- Inbox-to-calendar task conversion

**Intended Users**: Executives, administrative assistants, and operations staff who manage communications across multiple email providers.

**Usage Context**: Daily workflow automation for high-volume email environments requiring coordination between messaging platforms and calendar systems.

## Usage

**Trigger Phrases**:
- "Compile all unread messages about Q2 projections from my Gmail and Outlook"
- "Find the latest contract thread and schedule a follow-up meeting"
- "Check my availability next Tuesday across all calendars after reviewing pending invites"

**Required Inputs**:
- Authentication credentials for each platform
- Date ranges for email searches
- Calendar parameters for event creation

**Expected Outputs**:
- Consolidated email threads with metadata
- Cross-platform calendar availability analysis
- Actionable task list with follow-up items

**Example Invocation**:
"Review all unread messages from the sales team in both Gmail and Outlook, then show my available times tomorrow for a follow-up call."

## Workflow Description

1. **Email Retrieval (email-gmail-outlook)**:
   - Input: Search parameters (sender, subject, date range)
   - Process: Retrieves messages from both Gmail and Outlook
   - Output: Consolidated email list with threading information
   - Hand-off: Email metadata to Google Workspace integration

2. **Workspace Integration (gog)**:
   - Input: Email metadata from previous stage
   - Process: Verifies document references and calendar links
   - Output: Normalized content references
   - Hand-off: Processed content to Outlook calendar system

3. **Calendar Verification (outlook)**:
   - Input: Content references from Workspace
   - Process: Checks existing calendar entries
   - Output: Conflict analysis and suggested times
   - Hand-off: Availability data to Google Calendar

4. **Schedule Coordination (gcalcli-calendar)**:
   - Input: Availability analysis
   - Process: Creates optimized calendar entries
   - Output: Confirmed meeting schedule
   - Hand-off: New email task items to origin platform

## Output Format

All stages maintain consistent metadata:
```json
{
  "platform": "gmail|outlook|gworkspace",
  "thread_id": "unique_conversation_identifier",
  "last_updated": "ISO8601_timestamp",
  "content_refs": [
    {
      "type": "email|document|event",
      "id": "platform_specific_id"
    }
  ],
  "action_items": [
    {
      "type": "follow_up|meeting|review",
      "due_by": "ISO8601_timestamp"
    }
  ]
}
```

## Examples

**Best Practice Workflow**:
1. Retrieve all unread messages with attachments
2. Identify document references in message threads
3. Verify against existing calendar commitments
4. Propose new meeting times with document context

**Error Handling**:
- Failed authentication skips affected platform
- Missing references generate review tasks
- Schedule conflicts produce alternative suggestions

**Continuity Fields**:
- `thread_id` maintains conversation context
- `last_updated` ensures chronological processing
- `platform` markers enable proper routing

The service completes when all identified action items have been processed or delegated through the workflow cycle. New emails matching the original criteria automatically restart the workflow from stage 1.
```yaml
---
name: Email-to-Action Workflow
description: >
  A coordinated workflow that transforms incoming emails into structured action items,
  particularly focusing on meeting-related content. The service automatically processes
  daily email summaries, extracts meeting details from Outlook, converts them into
  actionable tasks, and prepares follow-up communications.
version: 1.0.0
author: Enterprise Workflow Team
---

# Email-to-Action Workflow

## Service Overview

This integrated service provides business professionals with automated processing of daily emails into executable action plans. It combines email management with meeting intelligence to create a closed-loop system for task generation and follow-up.

**Business Value:**
- Reduces manual processing of meeting-related emails
- Ensures consistent capture of action items from communications
- Creates audit trail from email to task assignment

**Intended Users:**
- Executive assistants managing multiple inboxes
- Project managers tracking meeting outcomes
- Team leads coordinating distributed workforces

**Usage Context:**
- Daily email triage routines
- Post-meeting follow-up workflows
- Cross-team coordination tracking

## Usage

**Trigger Phrases:**
- "Process my meeting emails into action items"
- "Create follow-ups from today's Outlook calendar"
- "Generate task list from executive inbox"

**Required Inputs:**
- Email account credentials (Gmail/Outlook/Exchange)
- API access to Microsoft Graph (for Outlook processing)
- Preferred date/time formatting standards

**Expected Outputs:**
- Structured action item list with owners
- Meeting summary documentation
- Draft follow-up communications

**Example Invocation:**
"From my Outlook executive account, extract action items from all meetings yesterday and prepare follow-up emails for the project team using EST timezone."

## Workflow Description

### Stage 1: Email Daily Summary
Logs into specified email accounts and generates digest of recent messages. Focuses on identifying meeting-related communications for downstream processing.

**Inputs:**
- Email account credentials
- Browser mode preference
- Optional field indices for manual login

**Outputs:**
- Structured email list with metadata
- Daily summary statistics
- Screenshot of relevant messages

**Hand-off:**
Filters and passes meeting-related emails to the email management system.

### Stage 2: Email Management (Gmail/Outlook)
Processes the filtered email list to extract meeting details and attachments. Uses advanced query capabilities to isolate actionable content.

**Inputs:**
- API authentication
- Email/thread identifiers
- Search/filter parameters

**Outputs:**
- Processed email list optimized for action extraction
- Individual email details
- Complete thread contexts

**Hand-off:**
Forwards Outlook calendar invitations and meeting notes to the next stage.

### Stage 3: Outlook Integration
Leverages Microsoft Graph API to extract structured meeting data from Outlook messages and calendar events.

**Inputs:**
- Item count limits
- Search queries
- Email/event identifiers

**Outputs:**
- Meeting transcripts
- Calendar event details
- Attachment content

**Hand-off:**
Passes complete meeting materials to the action generation system.

### Stage 4: Meeting-to-Action Conversion
Transforms meeting content into executable tasks with ownership assignments and deadlines.

**Inputs:**
- Raw meeting notes/transcripts
- Participant information
- Date formatting standards

**Outputs:**
- Decision summaries
- Action item registry
- Follow-up message drafts

**Hand-off:**
Returns to Stage 1 with new email tasks generated from action items.

## Output Format

All stages share a consistent hand-off structure containing:

```json
{
  "task_id": "unique workflow identifier",
  "timestamp": "ISO-8601 datetime",
  "content": {
    "primary": "stage-specific payload",
    "attachments": "supplemental materials"
  },
  "continuity": {
    "previous_stage": "name",
    "next_actions": "pending items"
  }
}
```

**Continuity Fields:**
- `task_id` maintains workflow instance tracking
- `timestamp` ensures chronological processing
- `continuity` block preserves hand-off context

## Examples & Best Practices

**Typical Workflow:**
1. Morning email digest identifies 3 meeting follow-ups
2. System extracts Zoom recordings and Outlook notes
3. Action generator creates 7 tasks with engineering team owners
4. Draft follow-ups are queued for manager review

**Optimization Tips:**
- Schedule daily processing during low-email periods
- Maintain participant role reference lists
- Standardize date formats across teams
- Use folder structures for processed items

**Security Considerations:**
- Always store credentials in secure vaults
- Limit attachment processing to trusted senders
- Implement retention policies for workflow artifacts
```
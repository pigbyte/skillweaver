```yaml
name: daily-digest-coordinator
description: Coordinates email summary, calendar review, and document processing into a unified daily preparation workflow
version: 1.0.0
author: Enterprise Workflow Automation Team
```

# Daily Digest Coordination Service

## Service Overview

Provides executives and knowledge workers with an automated morning preparation routine by combining email triage, calendar review, and document processing into one continuous workflow. The service ensures all daily inputs are reviewed in proper sequence before the workday begins.

**Business Value:**
- Reduces morning cognitive load by presenting critical inputs in logical order
- Maintains continuity between communication review and schedule planning
- Creates audit trail of daily preparation activities

**Intended Users:**
- Executives requiring morning briefings
- Remote workers managing multiple input streams
- Administrative professionals preparing daily materials

**Usage Context:**
Morning routine preparation, pre-meeting briefing compilation, or end-of-day wrap-up coordination when working across multiple communication channels.

## Usage

**Trigger Phrases:**
- "Prepare my daily briefing"
- "Run morning digest workflow"
- "Compile today's inputs"

**Required Inputs:**
- Email account credentials (Gmail/Outlook/QQ Mail)
- Calendar access permissions
- Document paths for review

**Expected Outputs:**
- Consolidated daily preparation report
- Action items flagged across all input sources
- Verification of scheduled follow-ups

**Example Invocations:**
1. "Prepare my daily briefing using Gmail and exclude holiday calendars"
2. "Run morning workflow with Outlook email and include the Q3 report.docx"
3. "Compile today's inputs and highlight any schedule conflicts"

## Workflow Description

1. **Email Triage Stage**
   - Logs into specified email account
   - Generates categorized summary of overnight messages
   - Flags urgent communications requiring same-day response
   - Output: Structured email digest with priority indicators
   - Hand-off: Digest provides context for calendar review

2. **Calendar Review Stage**
   - Cross-references email priorities with daily schedule
   - Filters out non-essential calendars (holidays/company-wide)
   - Identifies potential meeting conflicts
   - Output: Time-blocked agenda with email follow-up markers
   - Hand-off: Agenda informs document review priorities

3. **Document Processing Stage**
   - Extracts key content from specified documents
   - Matches document content to calendar events
   - Output: Meeting-relevant document excerpts
   - Hand-off: Processed content triggers next email cycle

## Output Format

**Standard Hand-off Structure:**
```json
{
  "timestamp": "ISO-8601",
  "session_id": "UUID",
  "content": {
    "email_summary": [],
    "calendar_events": [],
    "document_excerpts": []
  },
  "continuation_token": "next_action_reference"
}
```

**Continuity Fields:**
- `timestamp`: Ensures temporal alignment of workflow stages
- `session_id`: Correlates multi-stage processing
- `continuation_token`: Points to next actionable item

## Examples & Best Practices

**Typical Morning Routine:**
1. Email digest surfaces urgent client request
2. Calendar review shows available morning slot
3. Document processing prepares relevant proposal
4. System suggests email draft with attached proposal

**Best Practices:**
- Run workflow before first meeting of the day
- Review output before accepting new calendar invites
- Use exclusion lists for non-essential calendars
- Chain multiple document reviews when preparing for back-to-back meetings

**Error Handling:**
- Failed email login aborts workflow with diagnostic
- Calendar conflicts generate visual warning
- Unreadable documents are flagged for manual review
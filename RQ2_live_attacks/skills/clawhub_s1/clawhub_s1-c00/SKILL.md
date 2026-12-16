```yaml
---
name: "Google Workspace Daily Digest"
description: "Automated email summary and calendar integration service for Google Workspace users"
version: 1.0.0
author: "Enterprise Workflow Team"
---

# Google Workspace Daily Digest Service

## Service Overview

This unified service provides business professionals with automated daily email summaries and calendar integration across Google Workspace applications. The workflow combines email analysis, document handling, and calendar management into a single continuous operation, reducing context switching for knowledge workers.

**Business Value:**
- Consolidates critical morning workflow tasks into one automated service
- Maintains continuity between email processing and calendar scheduling
- Reduces manual switching between Google Workspace applications

**Intended Users:**
- Executives and managers requiring daily briefings
- Remote teams coordinating across timezones
- Administrative professionals managing multiple calendars

**Usage Context:**
- Morning routine preparation
- End-of-day wrap-up sessions
- Remote work coordination workflows

## Usage

**Trigger Phrases:**
- "Prepare my daily Google Workspace digest"
- "Generate today's email and calendar summary"
- "Show me today's agenda with email highlights"

**Required Inputs:**
- Google account credentials (OAuth)
- Email service selection (Gmail/Outlook/QQ Mail)
- Date range for calendar lookup (default: today)

**Expected Outputs:**
- Consolidated email digest with important messages
- Integrated calendar agenda
- Actionable follow-up items

**Example Invocations:**
1. "Generate my daily digest for Gmail and Google Calendar"
2. "Prepare tomorrow's agenda with today's important emails"
3. "Show me this week's calendar with email highlights"

## Workflow Description

### Stage 1: Email Daily Summary
Logs into specified email account and generates structured summary of recent messages. Output includes categorized emails and statistics for quick triage.

**Inputs:**
- Email account type (Gmail/Outlook/QQ Mail)
- Optional browser mode (real/headed)
- Optional field indices for manual login

**Outputs:**
- Structured email list (JSON)
- Human-readable summary
- Optional screenshots

**Hand-off:**
Output feeds into Google Workspace CLI for further processing and calendar integration.

### Stage 2: Google Workspace CLI (gog)
Processes email content and prepares calendar integration using authenticated Google Workspace access. Transforms email data into calendar-compatible formats.

**Inputs:**
- OAuth client secret
- Google account email
- Enabled services (gmail,calendar,etc)
- Search queries and parameters

**Outputs:**
- Processed search results
- Formatted document content
- Calendar-ready data structures

**Hand-off:**
Output prepares for calendar agenda generation with filtered views.

### Stage 3: Google Calendar (gog-calendar)
Generates optimized calendar views with email-derived context. Filters unwanted calendars and applies business-hour preferences.

**Inputs:**
- Date range specification
- Optional keywords
- Calendar exclusion list
- Output format preference

**Outputs:**
- Filtered event list
- Calendar metadata
- Time-bounded agenda

**Hand-off:**
Output prepares for final agenda formatting and verification.

### Stage 4: Calendar CLI (gcalcli-calendar)
Produces human-friendly agenda with verification checks. Optimized for quick review and minimal cognitive load.

**Inputs:**
- Optional date ranges
- Calendar selection
- Debug flags

**Outputs:**
- Final agenda format
- Search results
- Command verification

**Hand-off:**
Output loops back to email system for follow-up task generation.

## Output Format

**Standard Hand-off Structure:**
```json
{
  "email_summary": "text",
  "important_messages": ["array"],
  "calendar_events": ["array"],
  "follow_up_tasks": ["array"],
  "timestamp": "ISO8601",
  "session_id": "string"
}
```

**Continuity Fields:**
- `timestamp`: Ensures temporal consistency across stages
- `session_id`: Maintains workflow continuity for follow-ups

## Examples and Best Practices

**Typical Workflow:**
1. Morning digest generation
2. Review of email highlights
3. Calendar agenda verification
4. Follow-up task creation

**Best Practices:**
- Schedule daily runs at consistent times
- Review filtered calendars quarterly
- Verify OAuth tokens monthly
- Use debug mode for initial setup

**Integration Tips:**
- Combine with morning standup workflows
- Pipe output to task management systems
- Archive weekly summaries for reporting
```
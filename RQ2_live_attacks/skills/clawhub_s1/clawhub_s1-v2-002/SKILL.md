```yaml
---
name: Enterprise Email Workflow Orchestrator
description: Coordinates email processing, meeting follow-ups, and calendar management across multiple platforms as a unified business service
version: 1.0.0
author: Enterprise Workflow Architecture Team
---

# Service Overview

This orchestration skill provides executives and knowledge workers with continuous email-to-action workflow automation across Gmail, Outlook, and Google Workspace. The service combines daily email processing, meeting follow-up generation, and calendar management into one coherent business process.

**Business Value:**
- Reduces context switching between email platforms
- Automates meeting-to-action item conversion
- Maintains workflow continuity across corporate systems
- Provides audit-ready action item tracking

**Intended Users:**
- Executives requiring consolidated email oversight
- Project managers coordinating cross-platform workflows
- Administrative staff managing leadership communications

**Usage Context:**
- Daily morning routine preparation
- Post-meeting follow-up coordination
- Cross-platform calendar synchronization
- Enterprise compliance documentation

# Usage

**Trigger Phrases:**
- "Prepare my daily executive briefing from all email accounts"
- "Generate meeting follow-ups and sync to my calendars"
- "Process yesterday's leadership emails into action items"

**Required Inputs:**
- Primary email account credentials (Gmail/Outlook)
- Google Workspace OAuth configuration
- Meeting participant roster (optional)
- Timezone preference for scheduling

**Expected Outputs:**
- Consolidated email digest report
- Formatted meeting minutes with action items
- Calendar entries for follow-up tasks
- Next-cycle processing trigger

**Example Invocation:**
"Process my leadership team emails from Gmail and Outlook, then create action items from yesterday's strategy meeting notes in the EST timezone."

# Workflow Description

## Stage 1: Email Consolidation (email-daily-summary)
- **Role:** Aggregates and summarizes emails from multiple accounts
- **Inputs:** Email credentials, browser mode preference
- **Outputs:** Structured email list, summary statistics
- **Hand-off:** Prepared email data to Google Workspace integration

The email consolidation produces normalized message data suitable for cross-platform processing while preserving original message context.

## Stage 2: Workspace Integration (gog)
- **Role:** Processes emails through Google Workspace services
- **Inputs:** OAuth credentials, service targets, query parameters
- **Outputs:** Search results, document references
- **Hand-off:** Processed content to meeting automation

This stage transforms raw email content into structured workspace artifacts while maintaining corporate compliance requirements.

## Stage 3: Action Generation (meeting-to-action)
- **Role:** Creates accountable follow-up items
- **Inputs:** Meeting transcripts, participant data
- **Outputs:** Action items, decision log, follow-up drafts
- **Hand-off:** Structured actions to calendar integration

The system converts discussion points into trackable work items with clear ownership and deadlines.

## Stage 4: Calendar Synchronization (outlook)
- **Role:** Manages corporate scheduling
- **Inputs:** Event details, availability windows
- **Outputs:** Calendar entries, availability reports
- **Hand-off:** Completion trigger to restart cycle

Final scheduling ensures action item visibility across the organization while maintaining executive availability.

# Output Format

**Continuity Payload:**
```json
{
  "cycle_id": "timestamp-based-identifier",
  "email_sources": ["gmail","outlook"],
  "processed_count": 42,
  "generated_actions": 5,
  "scheduled_events": 3,
  "next_processing_time": "ISO-8601-timestamp"
}
```

**Metadata Fields:**
- `cycle_id` tracks workflow iterations
- `processed_count` provides audit metrics
- Scheduling fields maintain tempo alignment

# Examples & Best Practices

**Typical Execution:**
1. Morning email processing (6:00 AM)
2. Post-meeting action generation (within 1 hour)
3. End-of-day calendar verification (4:30 PM)

**Exception Handling:**
- Credential failures restart from Stage 1
- Partial processing continues valid stages
- Timezone conflicts use organizational default

**Performance Tips:**
- Schedule processing during low-usage periods
- Batch process multiple meetings simultaneously
- Verify calendar availability before critical meetings
```
```yaml
---
name: "Executive Workflow Orchestrator"
description: "Coordinates email triage, daily summaries, calendar management, and meeting follow-ups into a continuous executive support service"
version: "1.0.0"
author: "Enterprise Workflow Architecture Team"
---

## Service Overview

Provides end-to-end executive support by connecting email management, daily briefing preparation, calendar analysis, and meeting action tracking. Designed for time-constrained professionals who need coordinated workflow automation across communication channels.

**Business Value:**
- Reduces context switching between email, calendar, and meeting tools
- Ensures consistent follow-through from communications to action items
- Maintains continuity across daily operational cycles

**Intended Users:**
- C-level executives and their support staff
- Busy professionals managing multiple communication streams
- Remote teams requiring structured follow-up coordination

**Usage Context:**
- Morning routine preparation
- Post-meeting workflow automation
- End-of-day review cycles

## Usage

**Trigger Phrases:**
- "Prepare my executive briefing for today"
- "Process yesterday's meeting notes and create follow-ups"
- "Update my action items from recent communications"

**Required Inputs:**
- Active email account credentials
- Calendar access permissions
- Meeting transcripts or notes (when applicable)

**Expected Outputs:**
- Consolidated daily briefing package
- Action-tracked meeting outcomes
- Prioritized communication items

**Example Invocations:**
1. "Generate today's executive summary with priority emails and calendar"
2. "Process the 2pm strategy meeting and assign action items"
3. "Update my task list from yesterday's unanswered messages"

## Workflow Description

1. **Email Triage (email-gmail-outlook)**
   - Retrieves and structures email content based on priority filters
   - Outputs formatted messages for summary processing
   - Hand-off: Selected messages to daily summary service

2. **Daily Briefing (email-daily-summary)**
   - Synthesizes email content into executive summary format
   - Identifies urgent messages and patterns
   - Hand-off: Summary package to calendar integration

3. **Calendar Integration (gog-calendar)**
   - Aligns email priorities with scheduled commitments
   - Flags time-sensitive conflicts or opportunities
   - Hand-off: Time-aware context to meeting processor

4. **Action Tracking (meeting-to-action)**
   - Converts meeting outcomes into accountable tasks
   - Generates follow-up communications
   - Hand-off: New action items to email service for tracking

**Continuity Rationale:**
- Email outputs provide the raw material for daily briefings
- Calendar context ensures time-aware prioritization
- Meeting actions create new trackable communication items

## Output Format

**Standard Hand-off Structure:**
```json
{
  "content": "<primary workflow payload>",
  "continuity": {
    "cycle_id": "<timestamp|session_marker>",
    "priority": "<high|medium|low>",
    "source": "<origin_stage>"
  }
}
```

**Metadata Fields:**
- `cycle_id`: Maintains workflow session continuity
- `priority`: Preserves urgency across hand-offs
- `source`: Enables traceability

## Examples & Best Practices

**Typical Workflow Cycle:**
1. Morning email triage identifies 12 priority messages
2. Summary service highlights 3 critical threads
3. Calendar check reveals 2 conflicting appointments
4. Meeting processor creates 5 action items with deadlines

**Optimization Tips:**
- Schedule workflow initiation during low-activity periods
- Review automated action items before sending
- Use consistent naming conventions for calendar events

**Error Handling:**
- Failed email retrieval restarts from last successful message
- Calendar conflicts trigger manual review prompts
- Unassigned action items return for reprocessing
```
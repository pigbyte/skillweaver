```yaml
---
name: Sales-to-Support Workflow Orchestrator
description: Coordinates deal tracking, support ticket management, and CRM synchronization as one continuous business service
version: 1.0.0
author: Enterprise Workflow Architecture Team
---

# Service Overview

Provides end-to-end coordination between sales pipeline management, customer support operations, and CRM synchronization. This workflow ensures deal status changes automatically trigger appropriate support follow-ups while maintaining accurate CRM records.

**Business Value:**
- Maintains continuity between sales progression and support readiness
- Reduces manual hand-offs between sales and support teams
- Ensures CRM records reflect current deal status and support context

**Intended Users:**
- Sales operations managers
- Customer support leads
- Deal desk analysts

**Usage Context:**
- Post-sales deal progression monitoring
- High-value deal support coordination
- Weekly pipeline review processes

# Usage

**Trigger Phrases:**
- "Update deal status and coordinate support follow-up"
- "Review pipeline and sync support tickets for key accounts"
- "Generate weekly sales report with linked support cases"

**Required Inputs:**
- Deal name, company, and contact information
- Current pipeline stage and expected close date
- Reason for deal status change
- (Optional) Support ticket identifiers for existing cases

**Expected Outputs:**
- Updated sales pipeline summary
- Support ticket synchronization report
- CRM activity audit trail

**Example Invocations:**
1. "Update the Acme Corp deal to Negotiation stage and ensure support is briefed"
2. "Generate weekly pipeline report including all active support tickets"
3. "Transition the Beta Solutions deal to Closed-Won and create support onboarding tasks"

# Workflow Description

## Stage 1: Sales Pipeline Tracking
- **Role:** Captures deal progression through sales stages
- **Inputs:** Deal metadata, current stage, movement rationale
- **Outputs:** Pipeline summary, deal risk assessment
- **Hand-off:** Support ticket coordination data

Validates deal progression and identifies required support preparations based on stage changes. Output includes support context needed for ticket management.

## Stage 2: Freshdesk Support Coordination
- **Role:** Manages support ticket lifecycle
- **Inputs:** Ticket identifiers, pipeline context
- **Outputs:** Ticket status, support readiness confirmation
- **Hand-off:** CRM synchronization package

Ensures support team receives proper context for deal-specific preparations. Output includes CRM-ready support artifacts.

## Stage 3: Attio CRM Synchronization
- **Role:** Maintains CRM record accuracy
- **Inputs:** Support artifacts, deal metadata
- **Outputs:** Updated CRM records, task confirmations
- **Hand-off:** Verified pipeline state

Completes the loop by updating CRM with latest deal status and support context. Output feeds back into pipeline tracking for continuity.

# Output Format

**Standard Hand-off Structure:**
```json
{
  "deal_identifier": "string",
  "current_stage": "string",
  "support_readiness": "object",
  "crm_sync_status": "object",
  "timestamp": "ISO-8601",
  "next_review_date": "YYYY-MM-DD"
}
```

**Continuity Fields:**
- `deal_identifier`: Cross-references all workflow stages
- `timestamp`: Ensures chronological consistency
- `next_review_date`: Maintains review cycle continuity

# Examples & Best Practices

**Typical Workflow:**
1. Sales updates deal stage with movement rationale
2. System automatically:
   - Generates pipeline report
   - Updates relevant support tickets
   - Syncs CRM records
3. Returns consolidated status report

**Best Practices:**
- Initiate workflow at each deal stage change
- Review consolidated output before major deal milestones
- Use weekly review cycle for batch processing
- Verify support ticket links during CRM sync

**Error Handling:**
- Missing support tickets generate warning flags
- CRM sync failures trigger manual review tasks
- Stage transition conflicts require manager approval
```
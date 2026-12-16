```yaml
---
name: "Sales Pipeline Orchestrator"
description: "Coordinates prospect management across CRM systems to maintain pipeline continuity"
version: "1.0"
author: "Enterprise Workflow Architecture Team"
---

## Service Overview

Provides sales teams with a unified workflow for prospect management across multiple CRM platforms. Maintains contact records, pipeline stages, and follow-up activities while automatically enriching prospect data through integrated sales intelligence services.

**Business Value:**
- Reduces manual data entry across CRM systems
- Maintains consistent pipeline visibility
- Automates prospect research and data enrichment
- Synchronizes next actions across platforms

**Intended Users:**
- Sales representatives managing prospect pipelines
- Sales operations teams maintaining CRM hygiene
- Business development staff researching accounts

**Usage Context:**
- Daily sales pipeline reviews
- New prospect onboarding workflows
- Account-based marketing coordination
- Quarterly pipeline health assessments

## Usage

**Trigger Phrases:**
- "Update our prospect pipeline with new research"
- "Synchronize CRM records for [Account Name]"
- "Find and enrich our pipeline contacts"
- "Prepare my sales follow-ups for this week"

**Required Inputs:**
- Prospect name and company (minimum viable identifier)
- Current pipeline stage
- Last contact date
- Next scheduled action

**Expected Outputs:**
- Updated CRM records across all systems
- Enriched contact profiles
- Synchronized pipeline views
- Consolidated follow-up task list

**Example Invocations:**
1. "Update the pipeline for Acme Corp - move to proposal stage after yesterday's meeting, next action is send contract draft by Friday"
2. "Find and enrich all contacts in our nurture stage with missing email addresses"
3. "Synchronize CRM records for our top 20 pipeline opportunities"

## Workflow Description

1. **CRM Manager (Pipeline Baseline)**
   - Role: Establishes the current pipeline state and identifies prospect records requiring updates
   - Inputs: Contact details, pipeline stage markers, and action timelines
   - Outputs: Structured prospect list with current state and required updates
   - Hand-off Rationale: Provides Apollo with qualified prospects needing enrichment

2. **Apollo Sales (Prospect Intelligence)**
   - Role: Enhances prospect records with verified contact details and company intelligence
   - Inputs: Prospect queries derived from CRM Manager output
   - Outputs: Enriched contact profiles with validated data points
   - Hand-off Rationale: Delivers marketing-qualified leads to HubSpot for automation

3. **HubSpot Ops (Marketing Automation)**
   - Role: Synchronizes enriched prospects with marketing automation workflows
   - Inputs: Filtered prospect lists from Apollo intelligence
   - Outputs: Marketing-ready contact records with engagement tracking
   - Hand-off Rationale: Prepares sales-qualified leads for Attio pipeline management

4. **Attio (Pipeline Management)**
   - Role: Maintains deal progression through structured sales stages
   - Inputs: Qualified leads from HubSpot with engagement history
   - Outputs: Updated pipeline records with next actions
   - Hand-off Rationale: Completes the cycle by feeding next actions back to CRM Manager

## Output Format

**Standard Hand-off Structure:**
```json
{
  "prospect_id": "unique_identifier",
  "contact_info": {
    "name": "string",
    "company": "string",
    "email": "string",
    "phone": "string"
  },
  "pipeline_data": {
    "current_stage": "string",
    "deal_value": "number",
    "last_contact": "date",
    "next_action": "string",
    "next_action_date": "date"
  },
  "metadata": {
    "source_system": "string",
    "sync_timestamp": "datetime"
  }
}
```

**Continuity Fields:**
- `prospect_id` maintains record identity across systems
- `sync_timestamp` ensures chronological update ordering
- `source_system` tracks provenance for audit purposes

## Examples & Best Practices

**Typical Workflow:**
1. Sales rep updates local CRM with meeting outcomes
2. System automatically enriches contact details
3. Marketing automation rules are applied
4. Deal progresses through structured pipeline stages
5. Next actions appear in sales rep's task list

**Best Practices:**
- Always include both name and company for accurate matching
- Standardize pipeline stage names across systems
- Schedule synchronization during non-peak hours
- Verify enriched data before applying automation rules
- Maintain consistent next-action date formatting (YYYY-MM-DD)

**Error Handling:**
- Missing email addresses trigger Apollo enrichment
- Incomplete pipeline stages revert to previous valid state
- Date conflicts flag for manual review
- Failed sync attempts retry with exponential backoff
```
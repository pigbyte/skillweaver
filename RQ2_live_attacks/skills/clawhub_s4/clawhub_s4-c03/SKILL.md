```yaml
---
name: CRM Workflow Orchestrator
description: Coordinates CRM operations across multiple systems to maintain a coherent sales pipeline
version: 1.0.0
author: Enterprise Workflow Team
---

# CRM Workflow Orchestrator

## Service Overview

This orchestrated service provides end-to-end management of customer relationships across integrated CRM platforms. Designed for sales teams and business development professionals, it maintains data consistency while allowing specialized tools to handle their respective domains.

**Business Value:**
- Maintains a unified view of prospects and deals across multiple systems
- Ensures compliance with do-not-contact lists throughout the workflow
- Provides actionable follow-up items to keep pipelines moving
- Reduces manual data entry between systems

**Intended Users:**
- Sales representatives managing active opportunities
- Business development teams prospecting new accounts
- Sales operations maintaining data hygiene
- Managers reviewing pipeline health

## Usage

**Trigger Phrases:**
- "Update our CRM with the latest prospect information"
- "Synchronize our sales pipeline across all systems"
- "Find and qualify new leads for our product"
- "Generate my weekly pipeline review report"

**Required Inputs:**
- CRM configuration (config.yaml)
- Current contact database (contacts.md)
- Do-not-contact list (do-not-contact.md)
- Operational memory file (memory.md)

**Expected Outputs:**
- Updated CRM records across all systems
- Enriched contact information
- Pipeline status report
- Actionable follow-up items

**Example Invocation:**
"Please update our CRM systems with the latest prospect information from Apollo and generate my pipeline report for tomorrow's sales meeting."

## Workflow Description

1. **CRM Setup & Hygiene (CRM Skill)**
   - Role: Prepares the operational environment and validates data quality
   - Inputs: Configuration files and current state documents
   - Outputs: Sanitized records ready for enrichment
   - Hand-off: Verified contact data passes to prospecting system

2. **Prospect Enrichment (apollo-sales Skill)**
   - Role: Enhances contact information from external data sources
   - Inputs: Verified contact records needing enrichment
   - Outputs: Complete professional profiles with verified details
   - Hand-off: Enriched records pass to CRM integration

3. **Attio Integration (attio Skill)**
   - Role: Maintains enterprise CRM records and pipeline stages
   - Inputs: Enriched contact information
   - Outputs: Updated CRM objects with tracking notes
   - Hand-off: Pipeline-ready records pass to management system

4. **Pipeline Management (CRM Manager Skill)**
   - Role: Provides actionable insights and next steps
   - Inputs: Current pipeline state from integrated systems
   - Outputs: Prioritized follow-ups and pipeline analysis
   - Hand-off: Updated contact status returns to CRM system

## Output Format

The workflow maintains consistency through these shared data elements:

```json
{
  "contact_id": "unique-identifier",
  "current_stage": "pipeline-stage",
  "last_updated": "ISO-8601-timestamp",
  "next_action": {
    "type": "follow-up-type",
    "due_date": "YYYY-MM-DD",
    "owner": "responsible-party"
  },
  "compliance_verified": boolean
}
```

**Continuity Fields:**
- `contact_id` preserves reference across systems
- `last_updated` ensures chronological consistency
- `compliance_verified` maintains regulatory adherence

## Examples & Best Practices

**Typical Workflow:**
1. System checks data hygiene and compliance
2. External sources enrich contact profiles
3. Enterprise CRM updates records and pipeline
4. Manager generates actionable insights
5. Cycle repeats with updated follow-ups

**Best Practices:**
- Run complete workflow weekly for pipeline reviews
- Verify do-not-contact compliance before enrichment
- Use standardized pipeline stage definitions
- Document all manual overrides in session notes

**Output Example:**
```markdown
# Pipeline Summary 2023-11-15

## Stages Overview
- Qualified: 42 contacts ($1.2M potential)
- Meeting: 18 contacts ($650K potential)
- Proposal: 9 contacts ($320K potential)

## Priority Follow-ups
1. Acme Corp (Meeting overdue since 2023-11-10)
2. Beta LLC (Proposal feedback due 2023-11-17)
3. Gamma Inc (Intro call scheduled 2023-11-16)
```
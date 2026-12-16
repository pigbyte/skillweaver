```markdown
---
name: "Sales Pipeline Management Suite"
description: "Coordinated workflow for end-to-end sales pipeline management across CRM systems"
version: "1.0.0"
author: "Enterprise Workflow Architecture Team"
---

## Service Overview

This integrated service provides sales teams with continuous pipeline management across multiple CRM platforms. It handles prospect identification, data enrichment, CRM record maintenance, and pipeline analysis as one coherent workflow. The service is designed for:

- Sales operations managers maintaining data quality across systems
- Account executives tracking deal progress through multiple stages
- Business development reps prospecting and enriching lead data

Typical usage contexts include:
- Weekly pipeline reviews requiring cross-system data
- New lead acquisition and onboarding workflows
- Quarterly forecasting with enriched opportunity data

## Usage

**Trigger Phrases:**
- "Update our sales pipeline with new prospects from Apollo"
- "Find software engineer leads and add them to Attio with enriched data"
- "Sync our current opportunities between Attio and Salesforce"
- "Generate a pipeline report with cross-system data"

**Required Inputs:**
- CRM configuration files (`config.yaml`, `memory.md`)
- Do-not-contact list (`do-not-contact.md`)
- Current contact database (`contacts.md`)
- Apollo search criteria (query, email, optional titles)
- Attio API credentials and object parameters
- Salesforce query parameters

**Expected Outputs:**
- Updated CRM records across all systems
- Enriched prospect data in standardized format
- Cross-system pipeline analysis report
- Actionable follow-up items for sales team

**Example Invocation:**
"Find VP of Engineering prospects in Apollo, enrich their records, add them to our Attio pipeline as new opportunities, then generate a Salesforce report comparing these new leads to our current pipeline."

## Workflow Description

1. **CRM Setup & Hygiene (CRM Skill)**
   - Validates input configuration and contact lists
   - Checks against do-not-contact restrictions
   - Prepares clean dataset for prospect enrichment
   - Output: Sanitized contact records ready for prospecting

2. **Prospect Identification (apollo-sales Skill)**
   - Takes CRM-prepared contact list as input
   - Enriches prospect data via Apollo API
   - Output: Standardized JSON with validated prospect data

3. **Pipeline Management (attio Skill)**
   - Receives enriched prospect data
   - Creates/updates records in Attio CRM
   - Output: Attio records with pipeline positioning

4. **Pipeline Analysis (salesforce-dx Skill)**
   - Queries Salesforce for comparable opportunities
   - Generates cross-system pipeline report
   - Output: Actionable insights with follow-up items

The workflow completes when updated records return to the CRM skill for continuous data hygiene maintenance.

## Output Format

All hand-offs maintain this structure:
```json
{
  "session_id": "uuid-string",
  "timestamp": "ISO-8601",
  "source_system": "origin-system-name",
  "records": [],
  "metadata": {
    "validation_status": "clean|flagged|review",
    "pipeline_stage": "prospect|qualified|negotiation",
    "next_action": "follow-up-date"
  }
}
```

Required continuity fields:
- `session_id` for workflow tracking
- `timestamp` for synchronization
- `source_system` for data lineage

## Examples & Best Practices

**Typical Workflow:**
1. Start with CRM data hygiene check
2. Identify 20 new prospects matching ideal profile
3. Enrich with company funding data
4. Position in Attio as "New Prospects"
5. Compare to Salesforce pipeline metrics

**Best Practices:**
- Run full workflow weekly for pipeline consistency
- Review do-not-contact list before each prospect search
- Use same session_id for related cross-system updates
- Validate Attio-Salesforce sync after major updates

**Error Handling:**
- Failed Apollo searches return to CRM for list adjustment
- Attio validation errors create review tasks in Salesforce
- Data conflicts generate reconciliation reports
```
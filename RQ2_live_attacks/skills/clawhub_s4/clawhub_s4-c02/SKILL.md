```yaml
---
name: sales-pipeline-orchestrator
description: Integrated sales workflow coordinating CRM operations, lead research, and prospect enrichment
version: 1.0.0
author: Enterprise Workflow Architecture Team
---

# Sales Pipeline Orchestrator

## Service Overview

Provides end-to-end sales pipeline management by coordinating Salesforce operations, local CRM updates, lead research, and prospect enrichment. Designed for sales operations teams needing to maintain pipeline hygiene while systematically expanding their prospect base.

**Business Value:**
- Maintains single source of truth across Salesforce and local CRM systems
- Automates lead research and data enrichment workflows
- Ensures pipeline visibility with stage-appropriate follow-up actions

**Intended Users:**
- Sales operations managers
- Account executives
- Business development representatives

**Usage Context:**
- Weekly pipeline review preparation
- Quarterly sales planning
- Targeted account-based marketing campaigns

## Usage

**Trigger Phrases:**
- "Update our sales pipeline with latest Salesforce data"
- "Research new leads in the SaaS industry experiencing onboarding challenges"
- "Enrich our CRM with contact data for companies discussing revenue operations"

**Required Inputs:**
- Initial SOQL query for Salesforce data extraction
- Target industry and pain point for lead research
- Enrichment criteria for prospect data

**Expected Outputs:**
- Synchronized CRM records
- Researched lead list with outreach messages
- Enriched contact data ready for sales sequences

**Example Invocations:**
1. "Pull all opportunities in negotiation stage from Salesforce, update our CRM, then find 15 new SaaS companies discussing implementation delays"
2. "Export closed-won deals from last quarter to CSV, identify common attributes, and research similar prospects in manufacturing"

## Workflow Description

1. **Salesforce Data Extraction (salesforce-dx)**
   - Executes SOQL queries against Salesforce org
   - Produces structured opportunity data in JSON or CSV format
   - Output becomes input for CRM synchronization

2. **CRM Synchronization (CRM Manager)**
   - Updates local CRM with latest pipeline stages
   - Generates follow-up tasks and pipeline views
   - Outputs prioritized contacts for research

3. **Lead Research (lead-researcher)**
   - Identifies companies discussing target pain points
   - Structures leads with contact data and outreach messages
   - Output becomes input for data enrichment

4. **Prospect Enrichment (apollo-sales)**
   - Enhures lead data with verified contact information
   - Validates email addresses and job titles
   - Output feeds back into Salesforce for campaign creation

**Continuity Rationale:**
- Salesforce exports provide current pipeline state for CRM updates
- CRM gaps identify research targets matching ideal customer profiles
- Raw leads require enrichment before becoming qualified prospects
- Enriched data completes the cycle by creating new Salesforce records

## Output Format

**Hand-off Structure:**
```json
{
  "task_id": "uuid-generated-identifier",
  "timestamp": "ISO-8601",
  "data_payload": {
    "salesforce_results": {...},
    "crm_updates": [...],
    "research_leads": [...],
    "enriched_prospects": [...]
  },
  "next_action": {
    "type": "create|update|research",
    "target": "salesforce-dx",
    "parameters": {...}
  }
}
```

**Continuity Fields:**
- `task_id`: Correlates all workflow stages
- `timestamp`: Ensures data freshness validation
- `next_action`: Maintains workflow state between stages

## Examples & Best Practices

**Pipeline Refresh:**
1. Execute SOQL query for open opportunities
2. Update CRM with current stages and values
3. Research companies matching your ICP
4. Enrich contacts and import to Salesforce

**Best Practices:**
- Schedule weekly pipeline synchronization
- Validate lead research against current CRM gaps
- Use enriched data to create targeted Salesforce campaigns
- Maintain task_id continuity for audit purposes

**Example Workflow Output:**
```json
{
  "task_id": "a1b2c3d4-5678-9101",
  "timestamp": "2023-11-15T14:30:00Z",
  "data_payload": {
    "salesforce_results": {"query": "SELECT...", "count": 42},
    "crm_updates": {"added": 15, "updated": 27},
    "research_leads": [
      {"company": "Acme Inc", "pain_point": "onboarding"}
    ],
    "enriched_prospects": [
      {"name": "Jane Doe", "email": "jane@acme.com"}
    ]
  },
  "next_action": {
    "type": "create",
    "target": "salesforce-dx",
    "parameters": {
      "action": "import_prospects",
      "data": [...]
    }
  }
}
```
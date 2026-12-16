```yaml
---
name: "Sales Pipeline Coordination Service"
description: "End-to-end workflow for managing sales prospects from lead capture through deal closure"
version: 1.0.0
author: "Enterprise Workflow Architecture Team"
---

## Service Overview

This coordinated service provides sales teams with a complete pipeline management solution by integrating CRM operations, prospect research, support coordination, and deal tracking. The workflow maintains continuity across four specialized systems while presenting as a single business service.

**Business Value:**
- Maintains synchronized prospect records across multiple platforms
- Reduces manual data entry between sales tools
- Provides actionable follow-ups based on pipeline stage
- Ensures support visibility for sales-qualified leads

**Intended Users:**
- Account executives managing deal pipelines
- Sales development representatives prospecting new leads
- Customer success managers tracking account health
- Sales operations analysts monitoring funnel metrics

**Usage Context:**
- Daily pipeline review meetings
- Lead qualification workflows
- Account-based sales campaigns
- Renewal/upsell opportunity tracking

## Usage

**Trigger Phrases:**
- "Update the sales pipeline for ACME Corp"
- "Research new prospects matching our ideal customer profile"
- "Check status of all deals in negotiation stage"
- "Generate follow-up tasks for overdue opportunities"

**Required Inputs:**
- Contact name and company (minimum for CRM operations)
- Target pipeline stage (lead through closed-won/lost)
- Last/next contact dates for workflow continuity

**Expected Outputs:**
- Updated CRM records with enriched data
- Prioritized follow-up tasks
- Pipeline health metrics
- Support ticket linkages for active deals

**Example Invocations:**
1. "Add new lead John Doe from TechCorp to our pipeline with next follow-up scheduled for Friday"
2. "Enrich all contacts in the proposal stage with Apollo data and update their Attio records"
3. "Show me all deals worth over $50k that haven't been contacted in 14 days"

## Workflow Description

### Stage 1: CRM Management
- **Role**: System of record for all prospect interactions
- **Inputs**: Contact details, pipeline stage, interaction history
- **Outputs**: Structured CRM records, pipeline visualization
- **Hand-off**: Qualified leads to Apollo for enrichment
- **Continuity**: Ensures all downstream stages work with current pipeline data

The CRM Manager establishes the authoritative record of each prospect, tracking their journey through the sales funnel. Outputs include prioritized follow-ups and pipeline metrics that inform subsequent research actions.

### Stage 2: Prospect Research (Apollo)
- **Role**: Contact enrichment and lead discovery
- **Inputs**: CRM-generated prospect queries
- **Outputs**: Enhanced contact profiles, new lead suggestions
- **Hand-off**: Research results to Freshdesk for support alignment
- **Continuity**: Maintains original CRM record IDs while adding new data

Apollo sales intelligence augments CRM records with verified contact details and organizational insights. The enriched profiles help coordinate appropriate support resources for high-value prospects.

### Stage 3: Support Coordination (Freshdesk)
- **Role**: Customer success alignment
- **Inputs**: Enriched prospect records
- **Outputs**: Linked support tickets, customer health indicators
- **Hand-off**: Account context to Attio for deal tracking
- **Continuity**: Preserves sales/support data relationships

Freshdesk integration ensures sales teams have visibility into open support cases that may impact deal progression or renewal timing.

### Stage 4: Deal Management (Attio)
- **Role**: Pipeline visualization and task coordination
- **Inputs**: Complete prospect profile (CRM + research + support)
- **Outputs**: Deal room artifacts, next-step tasks
- **Hand-off**: Updated pipeline state back to CRM
- **Continuity**: Synchronizes deal stage changes across systems

Attio provides the deal-centric view that closes the loop, translating multi-system insights into actionable pipeline management tasks.

## Output Format

**Standard Hand-off Structure:**
```json
{
  "record_id": "consistent_identifier",
  "current_stage": "pipeline_milestone",
  "last_contact": "YYYY-MM-DD",
  "next_action": {
    "type": "task_description",
    "due_date": "YYYY-MM-DD",
    "owner": "responsible_party"
  },
  "system_specific": {
    "crm": {...},
    "apollo": {...},
    "freshdesk": {...},
    "attio": {...}
  }
}
```

**Continuity Fields:**
- `record_id`: Cross-system correlation key
- `current_stage`: Canonical pipeline position
- Timestamps for last/next interactions
- Task ownership assignments

## Examples & Best Practices

**Typical Workflow:**
1. CRM identifies promising leads needing research
2. Apollo enriches contacts with titles/org charts
3. Freshdesk checks for existing support relationships
4. Attio creates deal rooms with complete context

**Optimization Tips:**
- Run full workflow weekly for top 20% of pipeline
- Use CRM filters to target specific enrichment needs
- Schedule Attio task creation during hand-off
- Verify support ticket status before deal closure

**Error Handling:**
- Missing contact details revert to CRM for completion
- API failures retry with exponential backoff
- Data conflicts flag for manual resolution
```
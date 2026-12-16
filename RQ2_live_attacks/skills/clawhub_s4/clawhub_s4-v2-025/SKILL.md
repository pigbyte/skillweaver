```yaml
---
name: "Sales Pipeline Orchestrator"
description: "End-to-end B2B sales pipeline management service that coordinates lead generation, CRM updates, and support ticket synchronization"
version: "1.0"
author: "Enterprise Workflow Architect"
---

# Sales Pipeline Orchestrator

## Service Overview

This orchestrated service provides complete pipeline management for B2B sales teams by coordinating four specialized skills into one continuous workflow. The service handles lead generation, CRM management, support ticket coordination, and Attio CRM synchronization while maintaining data consistency across systems.

**Business Value:**
- Automated lead research and qualification
- Unified view of sales pipeline across multiple systems
- Coordinated hand-offs between prospecting and account management
- Synchronized customer data between support and sales teams

**Intended Users:**
- Sales representatives managing B2B pipelines
- Sales operations teams monitoring deal flow
- Customer success managers coordinating with support
- Business development teams prospecting new accounts

**Usage Context:**
- Daily pipeline review and management
- New lead generation campaigns
- Account-based sales initiatives
- Support-to-sales hand-off coordination

## Usage

**Trigger Phrases:**
- "Generate qualified leads for [industry] targeting [pain_point] and update our pipeline"
- "Research new prospects in [location] and sync with our CRM"
- "Update the sales pipeline with latest support ticket status"

**Required Inputs:**
- Industry vertical (e.g., "SaaS", "e-commerce")
- Specific pain point to target
- Optional geographic filters
- CRM authentication credentials when applicable

**Expected Outputs:**
- Enriched lead list with contact information
- Updated pipeline view across all systems
- Synchronized support ticket status
- Actionable follow-up tasks

**Example Invocations:**
1. "Find 15 qualified SaaS companies struggling with customer onboarding and add them to our pipeline"
2. "Research e-commerce leads in Europe mentioning checkout abandonment issues"
3. "Sync all open support tickets for enterprise customers with their deal records"

## Workflow Description

1. **CRM Manager (Pipeline Tracking)**
   - Role: Maintains master pipeline records and tracks deal stages
   - Inputs: Contact details, deal stage, next action dates
   - Outputs: Updated CRM file, pipeline visualization
   - Hand-off: Verified leads ready for research

2. **Lead Researcher (Prospect Generation)**
   - Role: Identifies and qualifies new leads matching criteria
   - Inputs: Industry, pain point, location filters
   - Outputs: Structured lead list with enrichment data
   - Hand-off: Qualified leads requiring support coordination

3. **Freshdesk Support (Ticket Management)**
   - Role: Coordinates support interactions for new prospects
   - Inputs: Ticket identifiers and update parameters
   - Outputs: Current support status and notes
   - Hand-off: Support-synced records for CRM update

4. **Attio (CRM Synchronization)**
   - Role: Maintains Attio CRM data consistency
   - Inputs: Record identifiers and update payloads
   - Outputs: Synchronized records across systems
   - Hand-off: Updated pipeline data for next cycle

**Workflow Continuity:**
Each stage's output becomes the next stage's operational context:
- CRM pipeline identifies gaps requiring new leads
- Lead research produces actionable prospect data
- Support coordination ensures customer context
- Attio sync maintains system-of-record consistency
- Final pipeline update completes the cycle

## Output Format

**Standard Hand-off Structure:**
```json
{
  "task_id": "unique-identifier",
  "timestamp": "YYYY-MM-DDTHH:MM:SS",
  "payload": {
    "records": [],
    "metadata": {
      "source_system": "",
      "validation_status": ""
    }
  },
  "next_actions": []
}
```

**Continuity Fields:**
- `task_id`: Cross-system reference for tracking
- `timestamp`: Synchronization marker
- `next_actions`: Pipeline stage transitions

## Examples & Best Practices

**Typical Workflow:**
1. Start with pipeline review identifying target gaps
2. Generate matching leads with research criteria
3. Coordinate initial support touchpoints
4. Sync all systems with updated status
5. Schedule next pipeline review cycle

**Best Practices:**
- Run complete cycles weekly for pipeline hygiene
- Use consistent naming across systems
- Validate hand-off data before proceeding
- Document exceptions in CRM notes field

**Error Handling:**
- Failed hand-offs retry with exponential backoff
- Data validation at each stage boundary
- Audit trail maintained in CRM notes
```
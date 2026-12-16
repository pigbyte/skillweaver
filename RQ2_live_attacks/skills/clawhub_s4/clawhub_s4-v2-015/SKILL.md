```markdown
---
name: "Sales Pipeline Orchestrator"
description: "Coordinated pipeline management service integrating deal tracking, CRM operations, and sales workflow automation"
version: "1.0"
author: "Enterprise Workflow Architecture Team"
---

## Service Overview

Provides end-to-end sales pipeline management by orchestrating deal tracking, CRM synchronization, and pipeline hygiene operations. Sales teams and revenue operations specialists use this service to:

- Maintain accurate pipeline visibility across multiple systems
- Ensure deal progression triggers appropriate CRM updates
- Automate routine pipeline maintenance tasks
- Generate actionable pipeline insights without manual data consolidation

## Usage

**Trigger Phrases:**
- "Update our sales pipeline with the latest deal status"
- "Synchronize pipeline changes between our CRM systems"
- "Generate a consolidated pipeline health report"

**Required Inputs:**
- Deal details (name, company, contact, value, stage)
- CRM credentials and configuration
- Pipeline movement rationale

**Expected Outputs:**
- Unified pipeline status report
- Synchronized CRM records
- Cleaned pipeline data
- Actionable follow-up items

**Example Invocation:**
"Track our Acme Corp deal through the qualification stage with $250K estimated value. The decision maker is Jane Doe and we need to schedule a product demo next week."

## Workflow Description

1. **Pipeline Tracking Stage**
   - Receives: Raw deal parameters and movement rationale
   - Produces: Structured pipeline analysis (stage distribution, deal velocity, risk assessment)
   - Hands-off: Standardized deal record to CRM integration
   - Purpose: Transforms ad-hoc deal updates into quantified pipeline metrics

2. **CRM Integration Stage**
   - Receives: Normalized deal records from tracker
   - Produces: Synchronized CRM objects (deals, contacts, tasks)
   - Hands-off: Sanitized pipeline extract to local CRM
   - Purpose: Maintains system-of-record accuracy across platforms

3. **Local CRM Management Stage**
   - Receives: CRM-compatible pipeline snapshot
   - Produces: Operational CRM files with staged deals
   - Hands-off: Structured data for hygiene processing
   - Purpose: Creates audit-ready pipeline records with complete context

4. **Pipeline Hygiene Stage**
   - Receives: CRM data files requiring validation
   - Produces: Cleaned records and maintenance alerts
   - Hands-off: Verified pipeline data back to tracker
   - Purpose: Ensures pipeline quality for subsequent analysis cycles

Each stage's output contains the necessary structured fields to initiate the next processing step while preserving the original deal context. The workflow maintains continuity through embedded deal identifiers and standardized timestamps.

## Output Format

Hand-off payloads maintain this structure:
```json
{
  "deal_id": "consistent_identifier",
  "current_stage": "standardized_value",
  "next_action": "specific_task",
  "value_data": {
    "amount": number,
    "probability": number
  },
  "contacts": [
    {
      "name": "string",
      "role": "string"
    }
  ],
  "system_metadata": {
    "last_updated": "ISO8601",
    "source_system": "string"
  }
}
```

## Examples & Best Practices

**Typical Workflow:**
1. Sales rep reports deal advancement
2. System updates all connected CRMs
3. Pipeline hygiene checks flag missing data
4. Cleaned records feed next forecast cycle

**Optimization Tips:**
- Batch deal updates for hourly synchronization
- Resolve hygiene flags before monthly reporting
- Use standardized stage names across systems
- Validate contact records during pipeline movement

**Maintenance Guidance:**
- Review synchronization logs weekly
- Audit pipeline continuity monthly
- Refresh API credentials quarterly
```
```yaml
---
name: "Cross-Platform CRM Orchestrator"
description: "Coordinates Salesforce, Attio, local CRM, and HubSpot operations into a unified sales pipeline management service"
version: "1.0.0"
author: "Enterprise Workflow Architecture Team"
---

# Cross-Platform CRM Orchestrator

## Service Overview

Provides sales teams with continuous pipeline visibility across multiple CRM platforms by orchestrating data flows between Salesforce, Attio, local tracking systems, and HubSpot. Designed for sales operations managers and account executives who need consolidated deal tracking without platform switching.

**Business Value:**
- Eliminates manual data transfers between disparate CRM systems
- Maintains pipeline consistency across enterprise and team-level tracking tools
- Automates prospect information synchronization for follow-up actions

**Intended Users:**
- Sales operations managers maintaining multi-platform hygiene
- Account executives tracking high-value opportunities
- Revenue operations teams auditing pipeline health

**Usage Context:**
- Weekly pipeline review preparation
- Deal progression tracking across platforms
- Strategic account planning sessions

## Usage

**Trigger Phrases:**
- "Update all systems with latest deal status for Acme Corp"
- "Sync Salesforce opportunities to our Attio pipeline"
- "Generate cross-platform pipeline report for Q3 forecast"
- "Find all overdue follow-ups across our CRM tools"

**Required Inputs:**
- Target company name or opportunity identifier
- Date range for pipeline analysis (optional)
- Priority stage filter (optional)

**Expected Outputs:**
- Consolidated pipeline view across all systems
- Synchronized records in each platform
- Next-action recommendations with system timestamps

**Example Invocations:**
1. "Pull all stage 3+ opportunities from Salesforce and mirror in Attio"
2. "Compare HubSpot and local CRM pipeline stages for discrepancies"
3. "Create follow-up tasks in all systems for Acme Corp negotiation"

## Workflow Description

### Stage 1: Salesforce Data Extraction
**Role:** Retrieves authoritative opportunity data from the enterprise CRM  
**Inputs:** SOQL query defining target records and fields  
**Outputs:** JSON results with deal attributes and contact information  
**Hand-off Rationale:** Raw Salesforce data provides the source truth for all downstream synchronization

### Stage 2: Attio Pipeline Synchronization
**Role:** Mirrors Salesforce opportunities in team-level Attio pipelines  
**Inputs:** Processed Salesforce records formatted for Attio objects  
**Outputs:** Attio record IDs and pipeline positions  
**Hand-off Rationale:** Attio becomes the working environment for deal collaboration after initial sync

### Stage 3: Local CRM Tracking
**Role:** Maintains lightweight pipeline tracking with custom stages  
**Inputs:** Consolidated records from both enterprise systems  
**Outputs:** CSV with timestamped stage changes and next actions  
**Hand-off Rationale:** Local tracking provides interim state management between platform syncs

### Stage 4: HubSpot Verification
**Role:** Validates marketing-sales alignment in HubSpot  
**Inputs:** Key identifiers from previous stages  
**Outputs:** Contact engagement data from marketing automation  
**Hand-off Rationale:** Completes the cycle by feeding marketing insights back to Salesforce

## Output Format

**Standard Hand-off Structure:**
```json
{
  "system_of_record": "source platform identifier",
  "record_id": "unique opportunity key",
  "company": "account name",
  "deal_stage": "current pipeline position",
  "next_action": "required follow-up",
  "action_by": "YYYY-MM-DD",
  "last_sync": "ISO8601 timestamp"
}
```

**Continuity Fields:**
- `last_sync` ensures idempotent operations across platforms
- `system_of_record` maintains audit trails
- Standardized stage names enable cross-platform reporting

## Examples & Best Practices

**Typical Workflow:**
1. Start with Salesforce opportunity export
2. Enrich with Attio collaboration history
3. Apply local pipeline rules and reminders
4. Verify HubSpot engagement metrics
5. Return updated Salesforce tasks

**Optimization Tips:**
- Schedule full syncs weekly with daily incremental updates
- Use consistent stage names across all platforms
- Maintain field mapping documentation for audit purposes

**Error Handling:**
- Failed syncs automatically retry with exponential backoff
- Platform-specific errors generate system-specific recovery tasks
- Partial successes maintain consistency flags for manual review
```
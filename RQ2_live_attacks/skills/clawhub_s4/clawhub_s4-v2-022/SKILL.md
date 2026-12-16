```yaml
---
name: "Enterprise CRM Orchestration"
description: "Coordinated workflow for multi-system CRM management across CSV, Twenty, Freshdesk, and Attio platforms"
version: 1.0
author: "Enterprise Workflow Architecture Team"
---

# Enterprise CRM Orchestration

## Service Overview

This unified service provides sales and support teams with continuous workflow management across four critical CRM systems. The orchestrated path enables:

- **Pipeline Visibility**: Consolidated view of deals across simple CSV tracking and enterprise Twenty/Attio platforms
- **Support Coordination**: Automatic linkage between customer tickets (Freshdesk) and account records (Attio/Twenty)
- **Data Consistency**: Synchronized company/contact information across all platforms
- **Action Tracking**: Next-step management from initial lead capture through deal closure

**Intended Users**: Sales operations managers, account executives, and customer success teams requiring cross-system coordination without manual data transfers.

**Usage Context**: Follow-up workflows after customer interactions, pipeline review sessions, and support ticket escalations requiring commercial context.

## Usage

**Trigger Phrases**:
- "Update our CRM records after the Acme meeting"
- "Create follow-up tasks from today's pipeline review"
- "Link this support ticket to the Attio account record"
- "Synchronize our Twenty CRM with the latest CSV pipeline"

**Required Inputs**:
1. Core contact details (name, company, email)
2. Pipeline stage and next action date
3. System credentials (Twenty API key, Attio API key)
4. Freshdesk ticket reference when applicable

**Expected Outputs**:
- Updated CRM records across all systems
- Cross-platform reference IDs
- Next-action task list
- Pipeline summary report

**Example Invocation**:
"After closing the support ticket #FD-5432, update the Attio record for Beta Corp with our latest proposal details and set a follow-up task for next Thursday."

## Workflow Description

### Stage 1: Local CRM Baseline (CRM Manager)
Initializes the workflow with local CSV-based pipeline tracking. Captures:
- Contact details and deal stage
- Next action items
- Historical notes

**Outputs feed to**: Twenty CRM integration by providing validated company/contact records and pipeline positions.

### Stage 2: Enterprise CRM Sync (twenty-crm)
Synchronizes records with the Twenty platform via REST/GraphQL. Ensures:
- Company records exist with proper domains
- Contact hierarchy matches local tracking
- Pipeline stages align with enterprise standards

**Outputs feed to**: Freshdesk integration by providing enterprise-grade company references for support ticket linkage.

### Stage 3: Support Coordination (freshdesk-support)
Links technical support context to commercial records by:
- Attaching CRM references to tickets
- Pulling ticket details into account history
- Flagging high-priority commercial issues

**Outputs feed to**: Attio CRM by providing complete support/commercial context for deal management.

### Stage 4: Deal Management (attio)
Finalizes the workflow with Attio-specific actions:
- Creates pipeline-specific tasks
- Attaches support ticket references
- Updates deal values and timelines
- Generates cross-platform summary

**Outputs feed to**: Local CRM Manager by providing updated next-action dates and consolidated notes for the next cycle.

## Output Format

All stages produce JSON payloads containing:

```json
{
  "contact_reference": "unique ID across systems",
  "company_identifier": "consistent naming",
  "pipeline_stage": "current deal phase",
  "next_action": {
    "description": "task text",
    "due_date": "YYYY-MM-DD",
    "assigned_system": "target platform"
  },
  "cross_references": {
    "twenty_id": "",
    "attio_id": "",
    "freshdesk_id": ""
  }
}
```

Continuity fields include last_update_timestamp and workflow_cycle_id for audit purposes.

## Examples & Best Practices

**Scenario**: Post-meeting follow-up
1. Update local CSV with meeting notes (CRM Manager)
2. Create Twenty company record if new (twenty-crm)
3. Link any support tickets mentioned (freshdesk-support)
4. Set Attio tasks for proposal follow-up (attio)

**Best Practices**:
- Always start with local CRM to capture raw data
- Use Twenty company records as system-of-record
- Attach Freshdesk tickets before Attio updates
- Review Attio output before restarting cycle

**Error Handling**:
- Missing company records trigger Twenty creation
- Unlinked tickets pause for manual review
- Date conflicts flag for sales manager approval
```
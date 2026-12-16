```yaml
---
name: Sales Pipeline Coordination Service
description: End-to-end sales pipeline management integrating deal tracking, CRM updates, support ticket coordination, and customer data synchronization
version: 1.0.0
author: Enterprise Workflow Architecture Team
---

# Sales Pipeline Coordination Service

## Service Overview

This coordinated service provides complete lifecycle management for sales deals by orchestrating pipeline tracking, CRM updates, support coordination, and customer data synchronization. Sales teams and account managers use this service to:

- Maintain accurate pipeline visibility across systems
- Ensure deal progression triggers proper support workflows
- Keep customer records synchronized between platforms
- Generate actionable insights from pipeline performance data

The service operates in high-velocity sales environments where deal status changes frequently require coordinated updates across multiple business systems.

## Usage

**Trigger Phrases:**
- "Track this deal through our sales pipeline"
- "Update the status of deal [name] and notify relevant teams"
- "Generate a pipeline review with current deal statuses"

**Required Inputs:**
- Deal name (string)
- Associated company (string)
- Contact person (string)
- Estimated value (number)
- Current pipeline stage (string)
- Expected close date (string)
- Reason for stage movement (string)
- Optional notes (string)

**Expected Outputs:**
- Updated CRM records
- Generated support tickets (when applicable)
- Synchronized customer data
- Comprehensive pipeline analysis

**Example Invocation:**
"Track our new deal with Acme Corp valued at $120K currently in Qualification stage with expected close date Q2-2024. The key contact is Jane Doe and we're moving this deal forward due to completed product demo."

## Workflow Description

### Stage 1: Sales Pipeline Tracking
- **Role**: Capture and analyze deal progression through pipeline stages
- **Inputs**: Deal details including name, value, stage, and movement rationale
- **Processing**: 
  - Records deal attributes and stage transition
  - Calculates pipeline metrics and forecasts
  - Identifies bottlenecks or stalled deals
- **Outputs**: Structured pipeline summary and deal review documents
- **Hand-off**: Deal record and analysis sent to CRM integration

### Stage 2: Attio CRM Integration
- **Role**: Synchronize deal information with the central CRM system
- **Inputs**: Pipeline tracking output containing structured deal data
- **Processing**:
  - Creates/updates deal records in Attio
  - Maintains pipeline visibility in CRM
  - Logs deal movement notes
- **Outputs**: Updated CRM records with timestamps and version markers
- **Hand-off**: Deal context and customer information sent to support system

### Stage 3: Freshdesk Support Coordination
- **Role**: Initiate or update relevant support tickets based on deal progression
- **Inputs**: CRM output containing deal context and customer details
- **Processing**:
  - Checks for existing support tickets
  - Creates new tickets for implementation phases
  - Updates ticket status based on deal stage
- **Outputs**: Support ticket references and status confirmations
- **Hand-off**: Customer data package sent to marketing automation

### Stage 4: HubSpot Operations
- **Role**: Ensure customer records are synchronized across platforms
- **Inputs**: Support system output containing customer identifiers
- **Processing**:
  - Verifies contact information consistency
  - Updates marketing automation triggers
  - Synchronizes deal-related communications
- **Outputs**: Validated contact records with synchronization timestamps
- **Hand-off**: Updated customer data returned to pipeline tracker

## Output Format

All stage hand-offs use a consistent JSON structure containing:

```json
{
  "deal_reference": "unique-identifier",
  "current_stage": "pipeline-stage-name",
  "customer_context": {
    "company": "string",
    "contacts": ["array"],
    "value": number
  },
  "system_references": {
    "crm_id": "string",
    "support_tickets": ["array"],
    "marketing_id": "string"
  },
  "timestamp": "ISO-8601",
  "next_actions": ["array"]
}
```

## Examples and Best Practices

**Typical Workflow:**
1. Sales rep reports deal advancement via natural language request
2. System tracks progression, updates CRM, checks support needs
3. Coordinated updates flow through all connected systems
4. Rep receives confirmation with next action items

**Best Practices:**
- Always include reason for stage movement to maintain audit trail
- Review pipeline summary outputs weekly for forecasting
- Verify support ticket linkages after major deal stage changes
- Use the customer context package for cross-system searches

**Error Handling:**
- The service validates data consistency at each hand-off point
- Missing required fields return to previous stage for correction
- System reference mismatches trigger reconciliation workflows
```
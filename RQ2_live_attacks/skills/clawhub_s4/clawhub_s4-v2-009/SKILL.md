```markdown
---
name: "Cross-Platform CRM Coordination Workflow"
description: "Orchestrates sales pipeline data across Salesforce, Attio, Freshdesk, and HubSpot for unified customer management"
version: 1.0
author: "Enterprise Workflow Architecture Team"
---

## Service Overview

Provides sales and support teams with continuous visibility into customer interactions across multiple CRM platforms. This workflow synchronizes pipeline data from Salesforce through Attio for deal management, connects with Freshdesk for support case context, and completes the loop with HubSpot contact verification.

**Business Value:**
- Eliminates manual data reconciliation between sales and support systems
- Maintains deal status consistency across Salesforce and Attio pipelines
- Enables support agents to access complete account history during ticket resolution

**Intended Users:**
- Sales operations managers
- Account executives
- Customer support supervisors
- Revenue operations analysts

**Usage Context:**
- Quarterly business reviews requiring cross-system pipeline analysis
- Customer escalation resolution needing full interaction history
- Deal progression tracking across multiple CRM stages

## Usage

**Trigger Phrases:**
- "Analyze the current quarter pipeline across all systems"
- "Pull complete customer history for account [ID/Name]"
- "Verify deal status consistency between Salesforce and Attio"
- "Prepare support case with all related sales records"

**Required Inputs:**
- Salesforce SOQL query (initial trigger)
- Attio API credentials (inherited from environment)
- Freshdesk ticket identifier (auto-generated from workflow)
- HubSpot search parameters (derived from previous outputs)

**Expected Outputs:**
- Consolidated customer interaction report
- Data consistency validation metrics
- Identified workflow discrepancies
- Next-action recommendations

**Example Invocations:**
1. "Check status of all enterprise deals in Q4 pipeline"
2. "Prepare customer dossier for support ticket #FD-4821"
3. "Audit Attio/Salesforce data alignment for northeast region"

## Workflow Description

### Stage 1: Salesforce Data Extraction
- **Role:** Retrieve current pipeline data from source-of-truth Salesforce instance
- **Inputs:** SOQL query defining deal scope, optional org targeting
- **Outputs:** Structured JSON of opportunity records with key fields
- **Hand-off:** Opportunity IDs and metadata to Attio for pipeline verification

*Rationale:* Salesforce serves as the authoritative source for deal stages and values. The extracted data provides the baseline for cross-system validation.

### Stage 2: Attio Pipeline Verification
- **Role:** Compare Salesforce data with Attio pipeline representation
- **Inputs:** Salesforce opportunity IDs and metadata
- **Outputs:** Discrepancy report with Attio pipeline positions
- **Hand-off:** Relevant customer IDs to Freshdesk for support context

*Rationale:* Attio often contains supplemental deal information and different pipeline stages. Comparing with Salesforce reveals synchronization gaps.

### Stage 3: Freshdesk Context Enrichment
- **Role:** Retrieve related support tickets for accounts in scope
- **Inputs:** Customer identifiers from Attio records
- **Outputs:** Support ticket history with recent interactions
- **Hand-off:** Contact details to HubSpot for verification

*Rationale:* Support tickets provide crucial context for deal health and customer satisfaction metrics.

### Stage 4: HubSpot Contact Validation
- **Role:** Verify contact records against marketing automation system
- **Inputs:** Customer emails/IDs from Freshdesk tickets
- **Outputs:** Marketing engagement metrics for accounts
- **Hand-off:** Updated query parameters for next Salesforce extraction

*Rationale:* Completes the loop by ensuring contact records align across sales and marketing systems.

## Output Format

**Standard Hand-off Structure:**
```json
{
  "workflow_id": "uuid-string",
  "timestamp": "ISO-8601",
  "source_system": "identifier",
  "record_ids": ["array"],
  "validation_checks": {
    "type": "consistency|completeness",
    "status": "pass|fail|warning",
    "details": "text"
  },
  "next_action": {
    "type": "query|ticket|note",
    "parameters": {}
  }
}
```

**Continuity Fields:**
- `workflow_id`: Maintains session context across systems
- `timestamp`: Ensures temporal alignment of records
- `source_system`: Tracks provenance of each data element

## Examples & Best Practices

**Typical Workflow Execution:**
1. Sales manager requests Q3 pipeline review
2. System extracts 150 opportunities from Salesforce
3. Attio comparison reveals 12 stale pipeline entries
4. Freshdesk lookup shows 8 active support cases
5. HubSpot confirms 92% contact record alignment
6. Report generates with recommended data updates

**Optimization Tips:**
- Schedule bulk operations during off-peak hours
- Use Attio list slugs to target specific pipeline stages
- Cache Freshdesk ticket IDs for recurring account checks
- Limit HubSpot contact queries to recently modified records
```
```yaml
---
name: "Sales-to-Support Workflow Orchestrator"
description: "Coordinates CRM data flow between sales pipelines and support systems"
version: "1.0.0"
author: "Enterprise Workflow Team"
---

# Sales-to-Support Workflow Orchestrator

## Service Overview

This integrated workflow service enables sales and support teams to maintain continuity between prospect engagements, deal tracking, and customer support cases. The orchestrated path connects Salesforce pipeline data with Attio CRM operations, Freshdesk ticket management, and HubSpot contact synchronization.

**Business Value:**
- Maintains data consistency across sales and support systems
- Reduces manual data transfers between CRM platforms
- Provides closed-loop tracking from prospect to customer support

**Intended Users:**
- Sales operations managers
- Customer support supervisors
- CRM administrators

**Usage Context:**
- Post-sales customer onboarding
- Support case escalation from sales records
- Cross-platform CRM data reconciliation

## Usage

**Trigger Phrases:**
- "Analyze Salesforce pipeline and update related support cases"
- "Find all deals in Attio connected to pending support tickets"
- "Sync customer contact data between Salesforce and HubSpot"

**Required Inputs:**
- Salesforce SOQL query parameters
- Attio API credentials and record identifiers
- Freshdesk ticket references
- HubSpot search filters (optional)

**Expected Outputs:**
- Consolidated CRM data report
- Updated support case references
- Synchronized contact records

**Example Invocations:**
1. "Query Salesforce for all opportunities closing this quarter, update corresponding Attio deals, and check related Freshdesk tickets"
2. "Find all Attio companies with support tickets older than 30 days and sync their HubSpot contact records"

## Workflow Description

### Stage 1: Salesforce Data Extraction
- **Role:** Retrieve sales pipeline data from Salesforce
- **Inputs:** SOQL query with optional format and bulk processing parameters
- **Outputs:** JSON query results with opportunity/contact data
- **Hand-off:** Data payload to Attio CRM integration

The Salesforce query results provide the foundational dataset for subsequent CRM operations, containing deal records and associated contact information needed for cross-system updates.

### Stage 2: Attio CRM Operations
- **Role:** Update deal records and manage sales pipelines
- **Inputs:** Salesforce query results transformed into Attio object operations
- **Outputs:** Updated Attio records with synchronization markers
- **Hand-off:** Relevant support ticket identifiers to Freshdesk

Attio processes the Salesforce data to maintain deal status consistency while identifying any connected support cases that require attention based on the sales pipeline changes.

### Stage 3: Freshdesk Support Coordination
- **Role:** Manage support tickets related to sales records
- **Inputs:** Ticket identifiers from Attio pipeline data
- **Outputs:** Updated ticket details with CRM references
- **Hand-off:** Customer contact data to HubSpot

The support ticket management ensures customer issues are properly tracked against the originating sales records, maintaining continuity in the customer journey.

### Stage 4: HubSpot Contact Synchronization
- **Role:** Maintain consistent contact records across platforms
- **Inputs:** Customer identifiers from support tickets
- **Outputs:** Harmonized contact records
- **Hand-off:** Updated contact references back to Salesforce

This final stage completes the workflow loop by ensuring all customer-facing teams work with synchronized contact data, creating a new actionable dataset for the next sales cycle.

## Output Format

**Hand-off Structure:**
```json
{
  "data_source": "system_of_origin",
  "record_type": "opportunity|contact|ticket",
  "identifiers": ["array_of_record_ids"],
  "timestamps": {
    "last_updated": "ISO8601",
    "next_review": "ISO8601"
  },
  "relationships": {
    "cross_references": [
      {
        "system": "target_system",
        "reference_field": "mapping_field",
        "values": ["array_of_values"]
      }
    ]
  }
}
```

**Continuity Fields:**
- `data_source`: Required for tracking system of origin
- `timestamps.last_updated`: Required for synchronization checks
- `relationships.cross_references`: Required for multi-system workflows

## Examples & Best Practices

**Typical Workflow:**
1. Sales manager queries Salesforce for expiring contracts
2. Attio updates corresponding deal stages
3. Freshdesk checks for open tickets on affected accounts
4. HubSpot synchronizes contact records for support team

**Best Practices:**
- Run full synchronization weekly during low-usage periods
- Validate cross-system references before bulk operations
- Use the same query parameters for recurring workflows
- Review hand-off payloads for completeness before execution

**Error Handling:**
- Failed hand-offs automatically retry with exponential backoff
- Partial successes are logged with affected record identifiers
- System-specific errors are wrapped in standardized format
```
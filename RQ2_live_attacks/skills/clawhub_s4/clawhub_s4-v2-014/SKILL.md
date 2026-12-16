```yaml
name: sales-intelligence-workflow
description: Integrated sales intelligence service that coordinates CRM data operations across Salesforce, Apollo.io, Attio, and HubSpot
version: 1.0.0
author: Enterprise Workflow Architecture Team
```

# Sales Intelligence Workflow

## Service Overview

This orchestrated workflow provides end-to-end sales intelligence capabilities by combining CRM data operations across multiple platforms. The service enables sales teams to:
- Query and analyze Salesforce pipeline data
- Enrich prospect information using Apollo.io
- Manage Attio CRM records and tasks
- Synchronize contacts with HubSpot CRM

**Intended Users:** Sales operations teams, account executives, and revenue leaders who need coordinated CRM operations across multiple platforms.

**Usage Context:** Sales pipeline reviews, prospect research workflows, CRM data synchronization tasks, and cross-platform sales intelligence operations.

## Usage

**Trigger Phrases:**
- "Analyze our Salesforce pipeline and enrich the key accounts with Apollo data"
- "Find all opportunities in Attio that need HubSpot synchronization"
- "Pull Salesforce forecast data and match with Apollo prospect lists"

**Required Inputs:**
- Initial SOQL query for Salesforce data extraction
- Target Salesforce org alias (optional)
- Apollo.io search parameters for prospect enrichment
- Attio record identifiers for CRM operations
- HubSpot contact search criteria

**Expected Outputs:**
- Consolidated sales intelligence report
- Synchronized CRM records across platforms
- Enriched prospect data with actionable insights

**Example Invocations:**
1. "Query all opportunities over $50k in Salesforce, find matching prospects in Apollo, and create Attio tasks for follow-up"
2. "Export my Q2 Salesforce pipeline as CSV, enrich the accounts with Apollo data, and sync to HubSpot"

## Workflow Description

1. **Salesforce Data Extraction (salesforce-dx)**
   - Executes SOQL queries against Salesforce CRM
   - Produces pipeline analysis, opportunity reports, or data exports
   - Output: JSON/CSV containing query results
   - Hand-off: Opportunity data sent to Apollo for prospect matching

2. **Prospect Enrichment (apollo-sales)**
   - Matches Salesforce accounts with Apollo prospect data
   - Enriches contact information and company details
   - Output: Enriched prospect records with contact information
   - Hand-off: Enriched data sent to Attio for CRM operations

3. **Attio CRM Operations (attio)**
   - Creates or updates Attio records with enriched data
   - Manages sales pipelines and creates follow-up tasks
   - Output: Updated CRM records with tasks/notes
   - Hand-off: Synchronized records sent to HubSpot

4. **HubSpot Synchronization (hubspot-ops)**
   - Maintains contact parity between Attio and HubSpot
   - Output: List of synchronized HubSpot contacts
   - Hand-off: Completed workflow returns to Salesforce for new queries

Each stage's output provides the necessary context for the next operation:
- Salesforce query results identify target accounts for prospect matching
- Apollo enriched data provides the details needed for Attio record creation
- Attio CRM records define which contacts require HubSpot synchronization
- HubSpot operations complete the cycle by enabling new Salesforce analyses

## Output Format

**Hand-off Structure:**
```json
{
  "task_id": "unique-workflow-identifier",
  "timestamp": "ISO-8601",
  "source_data": {},
  "processed_data": {},
  "action_items": []
}
```

**Continuity Fields:**
- `task_id`: Maintains workflow context across stages
- `timestamp`: Ensures data freshness tracking
- `action_items`: Carries forward required follow-ups between systems

## Examples & Best Practices

**Effective Use Cases:**
1. Monthly pipeline review preparation with automated prospect research
2. Cross-CRM synchronization of high-value opportunity data
3. Automated task creation for deal follow-ups based on pipeline changes

**Best Practices:**
- Start with focused Salesforce queries to limit data volume
- Use bulk mode for large dataset operations
- Verify Apollo match criteria before Attio record creation
- Schedule HubSpot sync operations during low-usage periods

**Output Handling:**
- The final workflow output will either:
  - Generate a new Salesforce analysis request
  - Produce a consolidated sales intelligence report
  - Create follow-up tasks in Attio based on sync results
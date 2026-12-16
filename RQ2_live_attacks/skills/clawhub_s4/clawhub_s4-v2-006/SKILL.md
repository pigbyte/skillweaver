```yaml
name: Salesforce-to-HubSpot Prospect Workflow
description: Integrated sales prospecting workflow that coordinates CRM data across Salesforce, Apollo.io, and HubSpot to identify and enrich qualified leads.
version: 1.0
author: Enterprise Workflow Team
```

# Service Overview
This workflow provides sales teams with a complete prospect identification and qualification service by combining CRM data from multiple platforms. It starts with Salesforce opportunity analysis, enriches prospect data through Apollo.io, synchronizes qualified leads with HubSpot, and closes the loop with updated Salesforce account records. 

**Business Value:**
- Eliminates manual data transfers between sales tools
- Maintains data consistency across CRM platforms
- Provides sales reps with enriched prospect information in their primary CRM

**Intended Users:**
- Sales representatives
- Account executives
- Sales operations teams
- Business development reps

**Usage Context:**
- Sales prospecting workflows
- Account-based marketing campaigns
- CRM data hygiene maintenance
- Sales pipeline reviews

# Usage
**Trigger Phrases:**
- "Find qualified prospects for our Enterprise product line"
- "Identify accounts with open opportunities in the Western region"
- "Pull all healthcare prospects with >$50K deal size"
- "Enrich our top 20 pipeline accounts with contact data"

**Required Inputs:**
- Initial Salesforce SOQL query parameters
- Target Salesforce org (optional)
- Result format preference (optional)

**Expected Outputs:**
- Complete prospect record with enriched data from all systems
- Updated CRM records across all platforms
- Consolidated view of qualified leads

**Example Invocations:**
1. "Find all open opportunities in the healthcare vertical with deal size >$100K and enrich the contact data"
2. "Identify prospects for our new product launch from accounts with recent activity in Salesforce"

# Workflow Description
## Stage 1: Salesforce Data Query (salesforce-dx)
Queries Salesforce CRM for opportunity records matching the specified criteria. Extracts account and contact information for prospect identification.

**Inputs:**
- SOQL query string
- Optional format parameters

**Outputs:**
- JSON formatted query results
- Optional CSV export

**Hand-off:**
Results containing account/contact data are passed to Apollo.io for prospect enrichment.

## Stage 2: Prospect Enrichment (apollo-sales)
Enriches the Salesforce data with additional contact information and company details from Apollo.io's database.

**Inputs:**
- Contact emails from Salesforce
- Optional title filters

**Outputs:**
- Enriched contact records
- Additional company data

**Hand-off:**
Enriched prospect data is passed to HubSpot for CRM integration.

## Stage 3: HubSpot Integration (hubspot-ops)
Creates or updates contact records in HubSpot CRM with the enriched prospect information.

**Inputs:**
- Enriched contact data
- Optional search filters

**Outputs:**
- Updated HubSpot contact records

**Hand-off:**
Processed contacts are passed back to Salesforce for account updates.

## Stage 4: Salesforce Account Update (salesforce-ops)
Updates the original Salesforce account records with the newly enriched contact information.

**Inputs:**
- Salesforce account IDs
- Enriched contact data

**Outputs:**
- Updated Salesforce account details

**Hand-off:**
Completes the workflow cycle by returning to the starting point with updated data for new queries.

# Output Format
The workflow maintains consistency through structured JSON payloads containing:

```json
{
  "workflow_id": "unique-identifier",
  "timestamp": "ISO-8601",
  "salesforce_data": {
    "original_query": "SOQL string",
    "results": []
  },
  "apollo_enrichment": {
    "contacts": [],
    "companies": []
  },
  "hubspot_updates": {
    "contact_ids": []
  },
  "salesforce_updates": {
    "account_ids": []
  }
}
```

**Continuity Fields:**
- `workflow_id`: Tracks the end-to-end process
- `timestamp`: Ensures data freshness
- Platform-specific IDs maintain record linkage

# Examples & Best Practices
**Typical Use Case:**
1. Sales rep queries Salesforce for target accounts
2. System enriches contacts with Apollo data
3. Qualified leads are created in HubSpot
4. Original accounts are updated in Salesforce

**Best Practices:**
- Start with focused Salesforce queries to limit data volume
- Review Apollo enrichment results before HubSpot integration
- Verify Salesforce updates complete the data loop
- Use the workflow ID to track multi-stage processes

**Output Handling:**
- The final output contains all processed records for review
- CSV exports are available for offline analysis
- System maintains referential integrity across platforms
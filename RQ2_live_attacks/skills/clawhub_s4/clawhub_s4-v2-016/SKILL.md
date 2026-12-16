```yaml
name: Salesforce Prospect Management Workflow
description: End-to-end sales prospect management service coordinating CRM queries, lead enrichment, and pipeline updates
version: 1.0
author: Enterprise Workflow Team
```

# Salesforce Prospect Management Workflow

## Service Overview

This coordinated service provides sales teams with continuous prospect management capabilities across Salesforce, Apollo.io, and Attio CRM systems. The workflow enables sales representatives to:

- Identify high-value opportunities from Salesforce pipeline data
- Enrich prospect information with Apollo.io's lead intelligence
- Synchronize qualified leads into Attio CRM pipelines
- Maintain accurate Salesforce account records

Intended for sales operations teams and account executives who need to combine CRM analysis with targeted outreach while maintaining data consistency across platforms.

## Usage

**Trigger Phrases:**
- "Analyze our Salesforce pipeline and identify expansion prospects"
- "Find decision makers for our top opportunities in manufacturing"
- "Update our CRM records with enriched contact data"

**Required Inputs:**
- Initial SOQL query for opportunity analysis
- Target industry or title filters (optional)
- Attio API credentials (pre-configured)

**Expected Outputs:**
- Consolidated prospect report
- Updated CRM records
- New pipeline entries

**Example Invocation:**
"Analyze opportunities over $50K in the Northeast region, find VP-level contacts at those accounts, and add them to our Attio outreach pipeline."

## Workflow Description

### Stage 1: Salesforce Opportunity Analysis (salesforce-dx)
- **Role:** Identify high-value opportunities from Salesforce pipeline
- **Inputs:** SOQL query targeting opportunities by region, amount, or stage
- **Outputs:** JSON results with account details and contact emails
- **Hand-off:** Qualified accounts to Apollo.io for contact enrichment

The initial query extracts actionable opportunities from Salesforce, providing the target accounts for prospect research.

### Stage 2: Contact Enrichment (apollo-sales)
- **Role:** Find and enrich decision-maker contacts
- **Inputs:** Account domains and target titles from Stage 1
- **Outputs:** Enriched contact data with verified emails and roles
- **Hand-off:** Qualified prospects to Attio for pipeline management

This stage adds critical contact intelligence by matching Salesforce account data with Apollo's professional network graph.

### Stage 3: Pipeline Management (attio)
- **Role:** Create structured outreach pipeline
- **Inputs:** Enriched contact data from Stage 2
- **Outputs:** New pipeline entries with complete prospect profiles
- **Hand-off:** Account updates back to Salesforce

The workflow culminates with properly structured CRM records ready for sales engagement while maintaining data lineage.

### Stage 4: Account Synchronization (salesforce-ops)
- **Role:** Maintain source system accuracy
- **Inputs:** Finalized prospect records
- **Outputs:** Updated Salesforce account records
- **Hand-off:** New analytics queries for continuous improvement

This stage closes the loop by updating source systems with workflow outcomes, enabling measurable results tracking.

## Output Format

All hand-offs maintain consistent structure:
```json
{
  "session_id": "workflow-correlation-uuid",
  "account_data": {
    "sfdc_id": "001...",
    "domain": "company.com",
    "opportunity_value": 50000
  },
  "contacts": [
    {
      "name": "Jane Smith",
      "title": "VP Sales",
      "email": "jsmith@company.com",
      "source": "apollo"
    }
  ],
  "pipeline_status": "qualified",
  "timestamp": "ISO-8601"
}
```

## Best Practices

1. Start with precise SOQL queries targeting your ideal customer profile
2. Review Apollo enrichment results before pipeline commitment
3. Use Attio's pipeline stages to reflect your sales process
4. Schedule weekly workflow runs for consistent prospect replenishment

The service creates a closed-loop system where each execution informs the next through updated CRM data and refined targeting criteria.
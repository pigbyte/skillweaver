```yaml
---
name: "Sales Intelligence Workflow"
description: "End-to-end sales intelligence pipeline combining CRM data with prospect enrichment"
version: "1.0"
author: "Enterprise Workflow Architect"
---

# Sales Intelligence Workflow

## Service Overview

This integrated workflow provides sales teams with a complete intelligence pipeline, combining existing CRM account data with prospect enrichment and pipeline management across multiple platforms. The service maintains continuity between Salesforce account records, Apollo.io prospect data, Attio CRM operations, and local pipeline tracking.

**Business Value:**
- Creates a closed-loop system for sales intelligence
- Maintains data consistency across multiple CRM platforms
- Automates prospect research and pipeline updates
- Provides actionable follow-up tasks based on enriched data

**Intended Users:**
- Sales representatives
- Account managers
- Sales operations teams
- Business development professionals

**Usage Context:**
- Account-based sales strategies
- Prospect research and outreach
- CRM data enrichment workflows
- Sales pipeline management

## Usage

**Trigger Phrases:**
- "Research this Salesforce account and find relevant contacts"
- "Enrich our CRM data with prospect intelligence"
- "Update our sales pipeline with new prospect information"
- "Find decision makers for this account"

**Required Inputs:**
- Salesforce account ID
- Search criteria for relevant contacts
- Target job titles (optional)

**Expected Outputs:**
- Enriched prospect records
- Updated CRM entries
- Actionable follow-up tasks
- Pipeline status report

**Example Invocations:**
1. "Research account ID 0015g00000ABCDE and find marketing directors"
2. "Enrich our Salesforce account data with Apollo.io contacts"
3. "Update Attio CRM with new prospect information from this account"

## Workflow Description

### Stage 1: Salesforce Account Retrieval
**Role:** Retrieves base account information from Salesforce to establish context for prospect research.

**Inputs:**
- `account_id`: The unique identifier of the Salesforce account

**Outputs:**
- `account_details`: Complete account record from Salesforce

**Transition:** The account details provide the company context needed to search for relevant contacts in Apollo.io, including company name and industry data that improves prospect targeting.

### Stage 2: Apollo.io Prospect Research
**Role:** Enriches the Salesforce account data with relevant contacts and decision makers.

**Inputs:**
- `query`: Search query derived from Salesforce account details
- `person_titles`: Target job titles for relevant contacts (optional)
- `email`: Contact email for additional enrichment (when available)

**Outputs:**
- `search_results`: Contacts matching the search criteria
- `enriched_data`: Complete professional profiles including contact methods

**Transition:** The enriched prospect data contains all necessary information to create or update records in Attio CRM, including contact details and professional context.

### Stage 3: Attio CRM Management
**Role:** Creates or updates CRM records with the enriched prospect information.

**Inputs:**
- `object`: Type of record to create/update (people, companies)
- `query`: Search criteria for existing records
- `json`: Prospect data package from Apollo.io
- Pipeline and task parameters

**Outputs:**
- `records`: Created or updated CRM entries
- `task`: Follow-up actions created in Attio
- `pipeline_entries`: Current pipeline status

**Transition:** The updated CRM records and pipeline status provide the foundation for local tracking and next-step planning in the CRM Manager stage.

### Stage 4: CRM Manager Pipeline Tracking
**Role:** Maintains local pipeline visibility and generates follow-up tasks.

**Inputs:**
- Contact and company details from Attio
- Pipeline stage and value information
- Follow-up dates and actions

**Outputs:**
- `pipeline_view`: Current pipeline status
- `followups`: Prioritized contact list
- `crm_data`: Updated local tracking file

**Transition:** The pipeline summary and follow-up tasks feed back into Salesforce as new activities, completing the intelligence loop.

## Output Format

**Hand-off Structure:**
```json
{
  "account_context": {
    "id": "Salesforce account ID",
    "name": "Account name",
    "industry": "Industry classification"
  },
  "prospects": [
    {
      "name": "Contact name",
      "title": "Job title",
      "email": "Contact email",
      "phone": "Phone number",
      "enrichment_data": {
        "social_profiles": [],
        "employment_history": []
      }
    }
  ],
  "pipeline_status": {
    "current_stage": "lead|qualified|meeting|etc",
    "next_action": "Action description",
    "followup_date": "YYYY-MM-DD"
  }
}
```

**Continuity Fields:**
- `account_id`: Maintains context throughout workflow
- `last_updated`: Timestamp for data freshness
- `workflow_id`: Unique identifier for the intelligence cycle

## Examples and Best Practices

**Typical Workflow:**
1. Start with a Salesforce account needing prospect research
2. Identify 3-5 relevant job titles for targeting
3. Review enriched profiles in Apollo.io
4. Create Attio records for high-potential contacts
5. Schedule follow-ups based on pipeline priorities

**Best Practices:**
- Limit prospect searches to 5-7 highly relevant titles
- Standardize pipeline stages across all platforms
- Schedule follow-ups within 48 hours of enrichment
- Verify email addresses before creating CRM records
- Update Salesforce activities after local tracking

**Error Handling:**
- Missing account details: Requery Salesforce with additional fields
- No prospect matches: Widen title criteria or search related companies
- CRM conflicts: Merge duplicate records rather than creating new ones
```
```yaml
---
name: CRM Pipeline Orchestrator
description: Coordinates a multi-system sales workflow from prospect research to CRM updates
version: 1.0.0
author: Enterprise Workflow Architecture Team
---

# CRM Pipeline Orchestrator

## Service Overview

Provides sales teams with an integrated prospect-to-pipeline management service that:
1. Queries Salesforce for existing account/opportunity data
2. Enriches prospect information via Apollo.io
3. Updates centralized CRM records in Attio
4. Maintains local pipeline tracking with actionable follow-ups

**Intended Users:**  
- Account executives managing complex deals  
- Sales operations teams maintaining data hygiene  
- Business development reps conducting outreach  

**Usage Context:**  
- Quarterly pipeline reviews  
- Strategic account planning sessions  
- Daily sales cadence management  

## Usage

**Trigger Phrases:**  
"Research [company] for our pipeline"  
"Update our CRM with new prospect details"  
"Prepare my weekly pipeline review"  

**Required Inputs:**  
- Target company name  
- Existing Salesforce opportunity ID (when available)  
- Desired pipeline stage  

**Example Invocation:**  
"Research Acme Corp's leadership team and add them to our negotiation pipeline stage, starting with their current Salesforce opportunities"

## Workflow Description

1. **Salesforce Data Query**  
   - Input: Company name or opportunity ID  
   - Action: Executes SOQL query for related accounts/opportunities  
   - Output: JSON results with account contacts and deal history  
   - Hand-off: Contact emails and company details to Apollo enrichment  

2. **Prospect Enrichment (Apollo.io)**  
   - Input: Salesforce-derived contact emails and company names  
   - Action: Searches Apollo.io for additional contacts and firmographics  
   - Output: Enriched leadership profiles with verified contact methods  
   - Hand-off: Complete prospect dossiers to Attio CRM  

3. **CRM Record Management (Attio)**  
   - Input: Enriched prospect data with target pipeline stage  
   - Action: Creates/updates people/company records in Attio  
   - Output: Structured CRM entries with pipeline positioning  
   - Hand-off: Pipeline change notifications to local tracker  

4. **Pipeline Tracking**  
   - Input: Attio-processed records with stage assignments  
   - Action: Updates local CRM with next-action dates and owners  
   - Output: Formatted pipeline view and follow-up reminders  
   - Hand-off: New task items for Salesforce opportunity updates  

## Output Format

**Continuity Payload:**  
```json
{
  "session_id": "uuidv4",
  "company": "Acme Corp",
  "primary_contacts": ["email1@domain.com", "email2@domain.com"],
  "current_stage": "negotiation",
  "next_review_date": "YYYY-MM-DD",
  "sfdc_opportunity_ref": "006XXXXXXXXXXXX"
}
```

## Examples & Best Practices

**Strategic Account Research:**  
1. Start with known Salesforce opportunities  
2. Layer Apollo.io insights for new contacts  
3. Maintain consistent pipeline staging across systems  

**Data Hygiene:**  
- Run quarterly through the orchestrator to:  
  - Verify contact information  
  - Reconcile pipeline stages  
  - Identify stale opportunities  

**Pipeline Reviews:**  
- Generate pre-meeting dossiers with:  
  - Salesforce historical data  
  - Apollo.io insights  
  - Attio pipeline positioning  
  - Local tracker action items  
```
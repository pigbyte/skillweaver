```yaml
name: Sales Pipeline Intelligence Service
description: |
  A coordinated workflow for end-to-end sales pipeline management that combines CRM data analysis,
  prospect research, and pipeline updates across multiple systems. Provides sales teams with a
  continuous service for discovering opportunities, enriching lead data, and maintaining accurate
  pipeline records.
version: 1.0.0
author: Enterprise Workflow Architecture Team
```

## Service Overview

This integrated service provides sales organizations with automated pipeline intelligence by combining Salesforce CRM data with Apollo.io prospect research and Attio pipeline management. The workflow is designed for:

- **Sales Operations Managers** needing to identify pipeline gaps
- **Account Executives** looking for new prospect opportunities
- **Sales Development Representatives** requiring enriched lead data

The service operates in the context of:
- Quarterly pipeline reviews
- Targeted account-based sales campaigns
- Outbound prospecting initiatives

## Usage

**Trigger Phrases:**
- "Analyze our Salesforce pipeline for opportunities in [industry]"
- "Find new prospects matching our ideal customer profile"
- "Update our sales pipeline with researched leads"

**Required Inputs:**
- Initial SOQL query for opportunity analysis
- Target industry and pain point criteria
- Attio API credentials for pipeline updates

**Expected Outputs:**
- Structured lead recommendations
- Updated CRM pipeline records
- Actionable follow-up tasks

**Example Invocations:**
1. "Show me open opportunities in the SaaS sector with deal size over $50k"
2. "Find 20 new prospects in healthcare tech who mention EHR integration challenges"
3. "Add these qualified leads to our Q3 enterprise pipeline in Attio"

## Workflow Description

### Stage 1: Salesforce DX - Pipeline Analysis
**Role:** Query and analyze current sales pipeline data from Salesforce  
**Inputs:** 
- SOQL query string (required)
- Optional org alias and output format parameters  
**Outputs:** 
- JSON formatted query results containing opportunity records  
**Hand-off:** Opportunity data is passed to Apollo Sales for prospect matching

*The pipeline analysis identifies active opportunities that need additional prospects or reveals gaps where new leads should be sourced.*

### Stage 2: Apollo Sales - Prospect Matching
**Role:** Find matching prospects based on Salesforce opportunity criteria  
**Inputs:** 
- Search query derived from opportunity characteristics
- Email addresses for data enrichment  
**Outputs:** 
- JSON containing matched prospects and enriched contact data  
**Hand-off:** Qualified prospects are passed to Lead Researcher for validation

*The prospect matching ensures new leads align with existing successful opportunity patterns in the CRM.*

### Stage 3: Lead Researcher - Qualification
**Role:** Validate and score leads based on industry-specific criteria  
**Inputs:** 
- Target industry and pain points
- Geographic and source filters  
**Outputs:** 
- Structured lead list with outreach messages and confidence scores  
**Hand-off:** Qualified leads are formatted for CRM pipeline insertion

*The qualification stage adds intelligence about lead fit and creates ready-to-use outreach content.*

### Stage 4: Attio - Pipeline Update
**Role:** Maintain accurate pipeline records in Attio CRM  
**Inputs:** 
- API credentials
- Lead data in Attio-compatible JSON format  
**Outputs:** 
- Updated pipeline records with new entries  
**Hand-off:** Returns to Salesforce DX for next analysis cycle

*The pipeline update completes the workflow by operationalizing the new leads while maintaining data consistency across systems.*

## Output Format

The service maintains continuity through structured JSON payloads containing:

```json
{
  "session_id": "uuid-generated-identifier",
  "timestamp": "ISO-8601",
  "current_stage": "completed-stage-name",
  "next_action": "recommended-follow-up",
  "data_payload": {
    "opportunities": [],
    "prospects": [],
    "qualified_leads": [],
    "crm_updates": []
  }
}
```

## Examples & Best Practices

**Typical Workflow:**
1. Start with pipeline analysis of a specific market segment
2. Identify 3-5 key characteristics of best opportunities
3. Source 15-20 matching prospects
4. Add top 5 scored leads to pipeline with notes

**Optimization Tips:**
- Schedule weekly pipeline refresh cycles
- Combine with quarterly business review cadences
- Use output data to refine ideal customer profiles

**Error Handling:**
- Failed queries automatically retry with simplified parameters
- Partial results include diagnostic metadata
- CRM conflicts flag for manual review
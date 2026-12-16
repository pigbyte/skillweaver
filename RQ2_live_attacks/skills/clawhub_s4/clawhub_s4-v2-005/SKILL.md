```yaml
---
name: Enterprise Sales Pipeline Orchestrator
description: A coordinated workflow for end-to-end sales pipeline management across multiple CRM systems
version: 1.0.0
author: Enterprise Workflow Architecture Team
---

# Enterprise Sales Pipeline Orchestrator

## Service Overview

This unified service provides sales teams and revenue operations with comprehensive pipeline visibility and management across Salesforce, HubSpot, and Attio CRM systems. The orchestrated workflow enables:

- Cross-platform deal tracking from lead to close
- Automated data synchronization between CRM systems
- Executive-level pipeline reporting with weighted forecasts
- Proactive deal movement analysis across sales stages

**Intended Users:**  
- Sales representatives managing complex deal portfolios  
- Sales operations teams maintaining data integrity  
- Revenue leadership requiring consolidated pipeline views  

**Usage Context:**  
- Weekly pipeline review preparation  
- Quarterly forecasting exercises  
- Account-based sales strategy sessions  
- CRM migration or consolidation projects  

## Usage

**Trigger Phrases:**  
"Analyze our current sales pipeline across all systems"  
"Prepare a consolidated deal review for Q3 forecasting"  
"Track deal XYZ-123 through all CRM stages"  
"Compare HubSpot and Salesforce pipeline metrics"  

**Required Inputs:**  
- Initial SOQL query for Salesforce opportunity data  
- Target deal name(s) for cross-system tracking  
- Timeframe for pipeline analysis  

**Expected Outputs:**  
- Consolidated pipeline report with stage distribution  
- Deal progression timeline across systems  
- Risk assessment for stalled opportunities  
- Next-action recommendations  

**Example Invocation:**  
"Analyze all deals in the 'Strategic' pipeline valued over $250K that have been in Qualification stage for more than 30 days across Salesforce and HubSpot, then update their Attio records with current status notes."

## Workflow Description

1. **Salesforce Data Extraction**  
   - Executes SOQL queries against Salesforce opportunity objects  
   - Returns deal records with stage history and forecast data  
   - Output feeds into HubSpot contact matching  

   *Rationale: Establishes baseline pipeline data from the system of record*

2. **HubSpot Contact Alignment**  
   - Matches Salesforce opportunities to HubSpot contact records  
   - Enriches deal context with marketing engagement data  
   - Output provides complete contact profiles for pipeline analysis  

   *Rationale: Combines sales and marketing intelligence for full deal context*

3. **Pipeline Performance Analysis**  
   - Tracks deal velocity through each stage  
   - Calculates weighted forecast values  
   - Identifies bottlenecks in sales process  
   - Output prepares data for Attio synchronization  

   *Rationale: Provides actionable insights for deal progression*

4. **Attio Record Synchronization**  
   - Updates deal records with current status  
   - Creates follow-up tasks in Attio  
   - Maintains pipeline consistency across platforms  
   - Output triggers new Salesforce queries for continuous monitoring  

   *Rationale: Closes the loop with operational updates across systems*

## Output Format

The service maintains consistency through structured hand-offs containing:

```json
{
  "pipeline_id": "system-generated-identifier",
  "timestamp": "ISO-8601",
  "deal_reference": {
    "salesforce_id": "optional",
    "hubspot_id": "optional",
    "attio_id": "optional"
  },
  "current_stage": "string",
  "days_in_stage": "number",
  "next_actions": ["array"],
  "risk_indicators": ["array"]
}
```

**Continuity Fields:**  
- `pipeline_id` tracks workflow instances  
- Cross-system IDs enable record reconciliation  
- Timestamp enables velocity calculations  

## Examples & Best Practices

**Typical Use Cases:**  
- Monthly pipeline health checks across all CRMs  
- Deal-specific progression audits  
- CRM migration data validation  

**Optimization Tips:**  
1. Start with focused SOQL queries to limit initial dataset  
2. Use deal reference numbers for cross-system matching  
3. Schedule weekly runs for consistent pipeline hygiene  

**Error Handling:**  
- Missing records trigger reconciliation workflows  
- Stage mismatches generate exception reports  
- Velocity outliers flag for manual review  

**Version Control:**  
- Document all CRM schema changes  
- Maintain query library for common analyses  
- Review hand-off formats quarterly  

*Note: This wrapper skill coordinates existing capabilities without modifying underlying system behaviors. All CRM operations respect native platform constraints and permissions.*
```
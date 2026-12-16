```markdown
---
name: "Cross-CRM Prospect Management Workflow"
description: "Coordinated workflow for managing sales prospects across Salesforce, Attio, and HubSpot CRM systems"
version: "1.0"
author: "Enterprise Workflow Team"
---

## Service Overview

This integrated workflow provides sales teams with a unified view of prospect activity across multiple CRM platforms. The service enables:

- Consolidated prospect research across Salesforce, Attio, and HubSpot
- Coordinated record updates in all connected systems
- Pipeline status synchronization between platforms

**Intended Users:**  
- Sales representatives managing complex deals  
- Sales operations teams maintaining data consistency  
- Revenue leaders analyzing cross-platform pipelines  

**Usage Context:**  
Used during account planning, deal reviews, and prospect outreach when visibility across multiple CRM systems is required. Particularly valuable for enterprises running hybrid CRM environments or during platform migration periods.

## Usage

**Trigger Phrases:**  
- "Research this prospect across all our CRM systems"  
- "Sync the latest status of opportunity XYZ between Salesforce and Attio"  
- "Find all contacts related to Acme Corp in HubSpot and Salesforce"  

**Required Inputs:**  
- Initial prospect identifier (email, company name, or opportunity ID)  
- Target CRM systems to include in research  

**Expected Outputs:**  
- Consolidated prospect profile with data from all queried systems  
- System-to-system comparison of pipeline stages  
- Actionable recommendations for data alignment  

**Example Invocations:**  
1. "Find all records for j.smith@acme.com in Salesforce and HubSpot"  
2. "Compare the status of opportunity 789 between Attio and Salesforce"  
3. "Show me all Acme Corporation contacts across all CRMs"  

## Workflow Description

### Stage 1: Salesforce Data Query (salesforce-dx)
- **Role:** Retrieve foundational prospect data from Salesforce as the system of record  
- **Inputs:** SOQL query targeting contacts/opportunities  
- **Outputs:** JSON results with account/contact details and opportunity status  
- **Hand-off:** Prospect identifiers passed to Attio for matching  

**Transition Rationale:** Salesforce typically contains the most complete account structures, providing reliable keys for cross-system matching.

### Stage 2: Attio Record Matching (attio)
- **Role:** Locate corresponding records in Attio's relationship-focused CRM  
- **Inputs:** Prospect identifiers from Salesforce  
- **Outputs:** Matching Attio records with relationship insights  
- **Hand-off:** Enriched contact data passed to HubSpot  

**Transition Rationale:** Attio's relationship data supplements Salesforce's transactional records with contextual insights about the prospect.

### Stage 3: HubSpot Contact Verification (hubspot-ops)
- **Role:** Verify marketing engagement data in HubSpot  
- **Inputs:** Contact identifiers from previous stages  
- **Outputs:** Marketing interactions and campaign history  
- **Hand-off:** Complete profile returned to Salesforce  

**Transition Rationale:** HubSpot provides the marketing perspective to complete the 360-degree view of the prospect.

### Stage 4: Salesforce Record Update (salesforce-ops)
- **Role:** Update master record with consolidated insights  
- **Inputs:** Enriched prospect profile  
- **Outputs:** Confirmed synchronized record  
- **Hand-off:** Updated record available for new queries  

**Transition Rationale:** Closing the loop ensures Salesforce remains the authoritative source with all cross-system insights.

## Output Format

The workflow returns a consolidated JSON structure containing:

```json
{
  "prospect_id": "unique_identifier",
  "systems_queried": ["salesforce", "attio", "hubspot"],
  "profile_summary": {
    "contact_info": {},
    "opportunity_status": {},
    "relationship_insights": {},
    "marketing_engagement": {}
  },
  "alignment_actions": [
    {
      "system": "system_name",
      "field": "field_name",
      "recommended_value": "value",
      "current_value": "value"
    }
  ],
  "timestamp": "ISO-8601",
  "workflow_version": "1.0"
}
```

**Continuity Fields:**  
- `prospect_id` enables follow-up queries  
- `timestamp` maintains audit trail  
- `alignment_actions` drives next steps  

## Examples & Best Practices

**Typical Use Case:**  
A sales rep preparing for a quarterly business review wants to verify all systems show consistent pipeline stages for their top deals.

1. Initiate workflow with opportunity ID from Salesforce  
2. Review consolidated profile showing stage differences  
3. Use alignment recommendations to update outlier systems  
4. Rerun workflow to confirm synchronization  

**Best Practices:**  
- Start queries from your system of record (typically Salesforce)  
- Review alignment actions before executing updates  
- Schedule weekly sync checks for strategic accounts  
- Use bulk operations for portfolio-wide synchronization  

**Limitations:**  
- Requires pre-configured API access to all target systems  
- Field mapping between systems must be established  
- Bulk operations may have platform-specific limits  
```
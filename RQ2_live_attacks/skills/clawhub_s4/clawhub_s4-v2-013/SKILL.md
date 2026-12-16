```yaml
---
name: "Enterprise CRM Orchestrator"
description: "Coordinates a multi-system CRM workflow across Salesforce, Attio, local CSV, and HubSpot"
version: "1.0"
author: "Enterprise Workflow Team"
---

# Enterprise CRM Orchestrator

## Service Overview

This integrated CRM service provides sales teams with a unified workflow for prospect management across multiple CRM systems. The service maintains data continuity while allowing specialized functions of each platform to be used in sequence.

**Business Value:**
- Eliminates manual data transfer between CRM systems
- Ensures consistent prospect tracking through all pipeline stages
- Provides audit trail of prospect interactions across platforms

**Intended Users:**
- Enterprise sales representatives
- Sales operations teams
- CRM administrators

**Usage Context:**
- Enterprise sales environments with multiple CRM systems
- Complex sales cycles requiring prospect tracking across platforms
- Organizations maintaining both cloud and local CRM records

## Usage

**Trigger Phrases:**
- "Update the prospect record across all CRM systems for account [ID]"
- "Synchronize our CRM systems for the [Company Name] opportunity"
- "Generate a complete prospect profile across all platforms"

**Required Inputs:**
- Salesforce account ID (starting point)
- Attio API credentials (auto-provisioned)
- Current pipeline stage
- Next action details

**Expected Outputs:**
- Consolidated prospect record across all systems
- Updated pipeline status
- Next action reminders

**Example Invocation:**
"Please synchronize all CRM systems for our prospect at ABC Corporation, Salesforce account ID 0015g00000ABcde. Mark them as 'qualified' stage with next action of 'send proposal' scheduled for 2023-11-15."

## Workflow Description

1. **Salesforce Account Retrieval**
   - Role: Fetches the master account record from Salesforce
   - Input: Salesforce account ID
   - Output: Complete account details JSON
   - Hand-off: Account details passed to Attio for pipeline management

2. **Attio CRM Processing**
   - Role: Updates or creates pipeline records in Attio
   - Input: Salesforce account details (transformed to Attio format)
   - Output: Updated Attio records and tasks
   - Hand-off: Processed data sent to local CRM manager

3. **Local CRM Management**
   - Role: Maintains operational CSV records and pipeline tracking
   - Input: Attio-processed record data
   - Output: Updated CSV file with pipeline view
   - Hand-off: Processed records sent to HubSpot

4. **HubSpot Synchronization**
   - Role: Ensures marketing system has current prospect status
   - Input: Local CRM processed records
   - Output: Updated HubSpot contact records
   - Hand-off: Returns to Salesforce to close the loop

## Output Format

The service maintains continuity through these standard fields in all hand-offs:

```json
{
  "account_id": "string",
  "current_stage": "string",
  "next_action": "string",
  "next_action_date": "YYYY-MM-DD",
  "last_updated": "ISO8601_timestamp",
  "systems_updated": ["array_of_affected_platforms"]
}
```

## Examples & Best Practices

**Typical Workflow:**
1. Sales rep identifies prospect in Salesforce
2. System retrieves full record and pushes to Attio for pipeline creation
3. Local CRM updates with operational details
4. HubSpot receives marketing-qualified record

**Best Practices:**
- Always start with the Salesforce account ID
- Verify Attio API credentials are current before starting
- Review local CSV updates before HubSpot synchronization
- Use the same stage names across all systems

**Error Handling:**
- If any stage fails, the service reports which systems were successfully updated
- Partial updates are marked in the output metadata
- Manual reconciliation may be required for failed stages
```
```yaml
---
name: Sales Conversation Intelligence Workflow
description: |
  Coordinates Gong call analysis, Attio CRM updates, and local CRM synchronization
  into a continuous sales intelligence service. Tracks conversation insights
  through the full sales pipeline lifecycle.
version: 1.0.0
author: Enterprise Workflow Architecture Team
---

# Sales Conversation Intelligence Workflow

## Service Overview

**Business Value**:  
Provides end-to-end visibility into sales conversations by automatically analyzing Gong call recordings, updating Attio CRM records, and synchronizing pipeline stages across systems. Reduces manual data entry while improving deal progression tracking.

**Intended Users**:  
- Sales representatives reviewing client calls
- Sales operations teams maintaining CRM hygiene
- Revenue leaders monitoring pipeline health

**Usage Context**:  
Used during post-call reviews, weekly pipeline meetings, and quarterly business reviews. Integrates conversation intelligence with operational CRM data.

## Usage

**Trigger Phrases**:
- "Analyze call ID 12345 and update all CRM systems"
- "Sync recent sales calls to our pipeline tracking"
- "Generate a deal progression report from last week's calls"

**Required Inputs**:
- Gong credentials file
- Attio API key
- Local CRM file path (optional)
- Call ID or date range for analysis

**Expected Outputs**:
- Updated CRM records across all systems
- Pipeline progression markers
- Actionable follow-up tasks

**Example Invocation**:
```plaintext
Analyze call ID 67890 from Gong and propagate the insights through Attio 
to our local CRM. Highlight any deal stage changes needed based on the 
conversation outcomes.
```

## Workflow Description

### Stage 1: Gong Conversation Analysis
**Role**: Extract call metadata and transcript insights  
**Inputs**: 
- Gong credentials
- Specific call ID or date range
**Outputs**:
- Call metadata (participants, duration, topics)
- Transcript excerpts with key conversation points
**Hand-off**: Structured call data to Attio CRM integration

*Rationale*: Gong provides the source conversation intelligence that drives subsequent CRM updates. The metadata establishes context for pipeline changes.

### Stage 2: Attio CRM Updates
**Role**: Apply conversation insights to cloud CRM  
**Inputs**:
- Attio API key
- Gong output (call metadata)
**Outputs**:
- Updated company/contact records
- New notes or tasks tied to call outcomes
**Hand-off**: Enriched records to local CRM Manager

*Rationale*: Attio serves as the system of record for deal progression. The Gong outputs provide evidence for stage changes and next steps.

### Stage 3: Local CRM Synchronization
**Role**: Maintain pipeline consistency across systems  
**Inputs**:
- Attio output (updated records)
- Local CRM file (optional)
**Outputs**:
- Synchronized pipeline stages
- Follow-up task list
**Hand-off**: Hygiene report back to Gong for future analysis

*Rationale*: The local CRM provides a control point for data consistency. Changes propagate back to Gong to close the feedback loop.

## Output Format

**Standard Hand-off Structure**:
```json
{
  "call_reference": "Gong call ID",
  "participants": ["name@company.com"],
  "key_topics": ["pricing", "implementation"],
  "crm_updates": {
    "stage_changes": [],
    "new_tasks": []
  },
  "pipeline_impact": {
    "value_change": null,
    "timeline_change": null
  }
}
```

**Continuity Fields**:
- `call_reference` links Gong analysis to CRM updates
- `timestamp` maintains workflow sequencing
- `pipeline_impact` carries through all stages

## Examples & Best Practices

**Typical Workflow**:
1. Sales rep reviews Gong call recording
2. Workflow extracts key discussion points
3. System updates deal stage in Attio
4. Local CRM reflects changes with follow-up tasks

**Best Practices**:
- Run weekly to process all new calls
- Verify Gong-Attio field mappings quarterly
- Review local CRM sync reports for discrepancies

**Output Utilization**:
- Next-stage analysis uses the pipeline impact data
- CRM hygiene reports inform future call reviews
- Task lists feed into sales cadence planning
```
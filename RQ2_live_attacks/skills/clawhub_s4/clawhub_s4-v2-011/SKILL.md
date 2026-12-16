```markdown
---
name: Sales Pipeline Orchestrator
description: End-to-end sales pipeline management service coordinating tracking, CRM updates, and deal progression
version: 1.0.0
author: Enterprise Workflow Architecture Team
---

## Service Overview

The Sales Pipeline Orchestrator provides a unified interface for managing deals through their complete lifecycle across multiple CRM systems. This service is designed for sales operations teams and account executives who need to track deal progression, maintain accurate CRM records, and coordinate follow-up actions across integrated platforms.

Key business value:
- Maintains synchronized pipeline views across Attio, HubSpot, and local CRM systems
- Ensures consistent deal tracking with automated stage transitions
- Provides comprehensive reporting on pipeline health and deal velocity
- Reduces manual data entry through coordinated system updates

## Usage

**Trigger Phrases:**
- "Update deal [deal_name] to [stage] stage and sync across systems"
- "Generate full pipeline report with deal progression analysis"
- "Sync all active deals between Attio and HubSpot with current status"
- "Create follow-up tasks for deals stuck in [stage]"

**Required Inputs:**
- Deal name and associated company/contact information
- Current pipeline stage and expected close date
- Deal value estimation
- Reason for stage movement (when progressing deals)

**Expected Outputs:**
- Consolidated pipeline summary across all systems
- Deal progression timeline and risk assessment
- Synchronized CRM records with consistent stage information
- Identified follow-up actions for stuck deals

**Example Invocations:**
1. "Update the Acme Corp deal to negotiation stage with $75K value and sync across all systems"
2. "Generate a risk assessment for deals stuck in proposal stage for over 30 days"
3. "Sync all qualified leads between Attio and HubSpot with current contact information"

## Workflow Description

### Stage 1: Sales Pipeline Tracking
**Inputs:** Deal details (name, company, contact, value, stage, close date) and movement reason  
**Outputs:** Pipeline summary, deal review, win/loss analysis, weekly review  
**Hand-off:** Structured deal data to Attio integration

The workflow begins with comprehensive deal tracking, analyzing time-in-stage metrics and generating risk assessments. Outputs are formatted for CRM system consumption with all required field mappings.

### Stage 2: Attio CRM Integration
**Inputs:** Structured deal data from pipeline tracker, API credentials  
**Outputs:** Updated Attio records, pipeline entries, task/note confirmations  
**Hand-off:** Normalized CRM data to local CRM manager

The Attio integration ensures all deal information is properly recorded in the enterprise CRM, including stage transitions, value updates, and associated tasks/notes. Output maintains field consistency for downstream processing.

### Stage 3: Local CRM Management
**Inputs:** Normalized CRM data from Attio  
**Outputs:** Updated CSV file, pipeline visualization, follow-up list  
**Hand-off:** Enriched contact data to HubSpot operations

The local CRM stage provides an intermediate validation point, generating human-readable pipeline views and identifying follow-up actions before final system synchronization.

### Stage 4: HubSpot Operations
**Inputs:** Enriched contact data from local CRM  
**Outputs:** Synchronized HubSpot contacts  
**Hand-off:** Verified pipeline data back to tracking system

The final stage completes the cycle by ensuring HubSpot records match the current pipeline state. Verified data flows back to the tracking system for continuous monitoring.

## Output Format

All hand-offs use a consistent JSON structure containing:
```json
{
  "deal_id": "unique-identifier",
  "current_stage": "stage-name",
  "stage_entry_date": "YYYY-MM-DD",
  "expected_close": "YYYY-MM-DD",
  "deal_value": number,
  "contact_points": [
    {
      "name": "contact-name",
      "role": "contact-role",
      "last_contact": "YYYY-MM-DD"
    }
  ],
  "next_actions": [
    {
      "type": "action-type",
      "due_date": "YYYY-MM-DD",
      "owner": "responsible-party"
    }
  ]
}
```

Continuity is maintained through:
- Consistent deal identifiers across systems
- Timestamped stage transitions
- Action item tracking with ownership

## Best Practices

1. **Stage Transition Discipline:** Always provide clear reasons for stage movements to maintain audit trails
2. **Value Consistency:** Verify deal values match across all systems during synchronization
3. **Contact Verification:** Confirm primary contacts are current before creating follow-up tasks
4. **Pipeline Reviews:** Use the weekly review output to identify systemic bottlenecks

**Example Scenario:**
1. User requests deal stage update from "proposal" to "negotiation"
2. Pipeline tracker analyzes time-in-stage and risk factors
3. Attio records are updated with new stage and negotiation notes
4. Local CRM generates follow-up task for legal review
5. HubSpot sync confirms contact information accuracy
6. Verified pipeline data returns to tracker for monitoring
```
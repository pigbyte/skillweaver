```yaml
---
name: Sales Lifecycle Orchestrator
description: Coordinates deal tracking, support coordination, lead enrichment, and CRM operations as one continuous sales workflow
version: 1.0.0
author: Enterprise Workflow Architecture Team
---

# Service Overview
This unified sales service manages the complete customer lifecycle by orchestrating pipeline tracking, support coordination, prospect research, and CRM operations. Sales teams use this workflow to:
- Maintain deal momentum through pipeline stages
- Connect support issues to sales opportunities
- Enrich prospect data during deal progression
- Synchronize operations across sales tools

The service is designed for:
- Account executives managing complex deals
- Sales operations coordinating cross-functional workflows
- Customer success teams aligning support with sales

# Usage
**Trigger Phrases:**
- "Track this deal through our sales process"
- "Coordinate support for this sales opportunity"
- "Update our pipeline with new prospect data"

**Required Inputs:**
- Deal name, company, and contact information
- Current pipeline stage and expected close date
- Support ticket reference (when applicable)
- Prospect research parameters (when applicable)

**Expected Outputs:**
- Consolidated sales lifecycle report
- Support coordination confirmation
- Data-enriched pipeline updates

**Example Invocation:**
"Track the Acme Corp deal valued at $250K currently in Qualification stage with expected close June 30. The support ticket is #FD-4821 and we need to research their VP of Engineering."

# Workflow Description
## Stage 1: Pipeline Tracking
**Inputs:** Deal metadata including name, value, stage, and close date  
**Processing:**  
- Monitors deal progression through pipeline stages
- Identifies bottlenecks and forecasting risks
- Generates pipeline analytics and deal reviews

**Outputs to Support Coordination:**  
Pipeline context and deal-specific support requirements

*Rationale:* The pipeline summary provides necessary context for support teams to understand the commercial importance of the ticket.

## Stage 2: Support Coordination
**Inputs:** Support ticket ID and pipeline context  
**Processing:**  
- Retrieves relevant support ticket details
- Associates ticket with sales opportunity
- Ensures proper support workflow routing

**Outputs to Lead Research:**  
Support case details and contact enrichment requirements

*Rationale:* Support interactions reveal additional contacts and organizational insights valuable for sales progression.

## Stage 3: Lead Research
**Inputs:** Support-derived contact information  
**Processing:**  
- Enriches contact and company data
- Identifies additional stakeholders
- Validates organizational structure

**Outputs to CRM Operations:**  
Verified contact records and relationship mapping

*Rationale:* Enriched data ensures CRM records reflect current organizational knowledge for ongoing deal management.

## Stage 4: CRM Operations
**Inputs:** Enhanced contact records  
**Processing:**  
- Updates deal and contact records
- Synchronizes across sales systems
- Maintains data integrity

**Outputs to Pipeline Tracking:**  
Refreshed pipeline view with updated contacts

*Rationale:* Completed loop ensures pipeline tracking reflects the most current information for accurate forecasting.

# Output Format
All hand-offs maintain this structure:
```json
{
  "transaction_id": "auto-generated-uuid",
  "timestamp": "ISO-8601",
  "business_context": {
    "deal_reference": "string",
    "current_stage": "string",
    "priority": "high|medium|low"
  },
  "task_payload": {
    // Stage-specific data elements
  }
}
```

# Examples & Best Practices
**Typical Workflow:**
1. AE initiates deal tracking with basic parameters
2. Support coordination auto-triggers when tickets are referenced
3. System suggests relevant prospect research
4. CRM updates propagate back to pipeline view

**Optimization Tips:**
- Reference support tickets by number when available
- Schedule pipeline reviews after CRM syncs
- Use enriched data to update deal risk assessments

**Continuity Management:**
The transaction ID ensures all stages reference the same business context while allowing parallel processing of different workflow aspects.
```yaml
---
name: CRM Integration Workflow
description: Unified sales and support pipeline management across multiple CRM platforms
version: 1.0.0
author: Enterprise Workflow Architect
---

# CRM Integration Workflow

## Service Overview

This workflow provides a continuous business process for managing customer relationships across multiple CRM platforms, from initial contact through support resolution. It synchronizes operations between local CRM tracking, HubSpot CRM, Freshdesk support tickets, and Attio pipeline management.

**Business Value:**
- Maintains consistent customer data across sales and support touchpoints
- Automates hand-offs between prospecting, deal management, and support operations
- Provides end-to-end visibility of customer interactions

**Intended Users:**
- Sales representatives managing prospect pipelines
- Customer success teams coordinating support cases
- Operations staff maintaining CRM data hygiene

**Usage Context:**
- Daily sales pipeline reviews
- Support ticket escalations
- Customer onboarding workflows
- Cross-system data synchronization

## Usage

**Trigger Phrases:**
- "Update our CRM records for this customer interaction"
- "Synchronize the sales pipeline across all systems"
- "Create support follow-up tasks for this deal"
- "Generate a consolidated customer activity report"

**Required Inputs:**
- Customer/company identification (name, email, or company)
- Current pipeline stage
- Last/next interaction details
- Support ticket references (when applicable)

**Expected Outputs:**
- Updated CRM records across all systems
- Consolidated customer activity timeline
- Next action items for sales/support teams

**Example Invocations:**
1. "Create a new pipeline entry for Acme Corp with next follow-up scheduled"
2. "Update all systems with the latest negotiation details for deal #12345"
3. "Generate support readiness tasks for all deals moving to closed-won"

## Workflow Description

1. **CRM Manager (Stage 1)**
   - Role: Maintains local CRM records and pipeline tracking
   - Inputs: Customer details, pipeline stage, interaction history
   - Outputs: Updated CSV file, pipeline visualization
   - Hand-off: Customer records to HubSpot integration
   - Continuity: Ensures all downstream systems start with consistent base data

2. **HubSpot Operations (Stage 2)**
   - Role: Synchronizes data with HubSpot CRM
   - Inputs: Customer records from Stage 1
   - Outputs: Verified HubSpot contact records
   - Hand-off: Customer records to support system
   - Continuity: Maintains marketing/sales alignment in HubSpot

3. **Freshdesk Support (Stage 3)**
   - Role: Manages support ticket lifecycle
   - Inputs: Customer records with support context
   - Outputs: Updated ticket status and notes
   - Hand-off: Support outcomes to Attio CRM
   - Continuity: Preserves support history for account management

4. **Attio Integration (Stage 4)**
   - Role: Updates pipeline and task management
   - Inputs: Consolidated customer/support data
   - Outputs: Pipeline updates, follow-up tasks
   - Hand-off: Next actions back to CRM Manager
   - Continuity: Closes the loop with actionable next steps

## Output Format

The workflow maintains consistency through these hand-off structures:

**Common Fields:**
- customer_id: Cross-system identifier
- last_updated: Timestamp of most recent change
- current_stage: Pipeline progression marker
- next_action: Consolidated follow-up task

**Stage-Specific Additions:**
1. CRM Manager → HubSpot:
   - contact_match_key: Email/company for record linking
   - pipeline_health: Deal velocity indicators

2. HubSpot → Freshdesk:
   - support_tier: Priority based on deal value
   - product_context: Relevant purchased products

3. Freshdesk → Attio:
   - resolution_summary: Support case outcomes
   - customer_sentiment: Support interaction analysis

4. Attio → CRM Manager:
   - follow_up_task: Specific next action details
   - pipeline_adjustment: Recommended stage changes

## Examples and Best Practices

**Typical Workflow:**
1. Sales rep updates local CRM with new meeting notes
2. System propagates changes to HubSpot deal record
3. Support team checks Freshdesk for related tickets
4. Attio generates onboarding tasks for won deals
5. CRM Manager receives consolidated next steps

**Best Practices:**
- Always verify customer matches across systems
- Maintain consistent pipeline stage nomenclature
- Schedule bulk synchronizations during off-hours
- Review hand-off outputs for data completeness
- Use the workflow's built-in continuity checks

**Error Handling:**
- Mismatched records trigger verification prompts
- Failed API calls automatically retry with backoff
- Partial updates maintain transaction integrity
- Data conflicts flag for manual resolution
```
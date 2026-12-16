```yaml
---
name: CRM Orchestration Suite
description: A coordinated workflow for managing customer relationships across multiple CRM systems
version: 1.0.0
author: Enterprise Workflow Architecture Team
---

# CRM Orchestration Suite

## Service Overview

This integrated service provides comprehensive customer relationship management capabilities across multiple platforms, maintaining data consistency while respecting each system's specialized functions. Designed for sales operations teams and business development professionals, it handles the complete customer lifecycle from initial contact through deal closure while maintaining accurate records across all integrated systems.

Key business value:
- Unified view of customer interactions across multiple CRM platforms
- Automated data synchronization between specialized CRM components
- Consistent pipeline management with coordinated follow-up tracking
- Reduced manual data entry errors through automated hand-offs

## Usage

**Trigger Phrases:**
- "Update our CRM records for the Acme account"
- "Synchronize all active deals between our CRM systems"
- "Generate a consolidated pipeline report with follow-up actions"
- "Add new prospect information to all our CRM platforms"

**Required Inputs:**
- CRM configuration files (config.yaml, memory.md)
- Contact restriction lists (do-not-contact.md)
- Current contact database (contacts.md)
- Authentication credentials for Twenty and Attio CRM systems

**Expected Outputs:**
- Updated CRM records across all platforms
- Consolidated pipeline view with follow-up recommendations
- Synchronization report showing changes made
- Next action items for sales team members

**Example Invocation:**
"Please update our CRM systems with the new Acme Corporation contact details, set their stage to 'qualified', and schedule a follow-up for next Tuesday. Include all notes from today's discovery call."

## Workflow Description

1. **CRM Setup & Validation**
   - Validates input files and configuration
   - Checks for duplicate contacts or restricted communications
   - Prepares data for system integration
   - Output: Sanitized contact data ready for system updates

2. **Twenty CRM Integration**
   - Creates/updates company records in Twenty CRM
   - Synchronizes contact information and deal stages
   - Output: Structured company data formatted for Attio integration

3. **Attio CRM Operations**
   - Manages deal pipelines and tasks
   - Attaches relevant notes to records
   - Output: Complete deal records with timeline markers

4. **Local CRM Management**
   - Maintains master CSV record of all interactions
   - Generates actionable pipeline reports
   - Output: Next action items and updated master file

Each stage's output naturally flows to the next:
- Validated contact data ensures clean system imports
- Structured company records enable accurate pipeline tracking
- Complete deal histories support informed follow-up decisions
- Consolidated reporting closes the loop for continuous improvement

## Output Format

The service produces coordinated outputs across all systems while maintaining these key metadata fields for continuity:

```json
{
  "contact_id": "unique identifier",
  "system_references": {
    "twenty_crm": "record_id",
    "attio": "record_id"
  },
  "last_update": "ISO8601 timestamp",
  "current_stage": "pipeline stage",
  "next_action": {
    "type": "follow-up type",
    "due_by": "YYYY-MM-DD",
    "assigned_to": "team member"
  }
}
```

## Examples & Best Practices

**Typical Use Case:**
After a sales meeting, update all systems with:
1. New contact information (validated through CRM stage)
2. Meeting notes (attached in Attio stage)
3. Deal stage advancement (tracked in Twenty)
4. Follow-up task (managed in local CRM)

**Best Practices:**
- Run full synchronization weekly to catch discrepancies
- Always check the do-not-contact list before adding new records
- Use the same naming conventions across all systems
- Review the consolidated pipeline report before sales meetings

**Maintenance Note:**
The service automatically circulates updated records back to the initial CRM validation stage, creating a closed-loop system that maintains data integrity across all platforms. Each complete cycle generates a new actionable task list for the sales team.
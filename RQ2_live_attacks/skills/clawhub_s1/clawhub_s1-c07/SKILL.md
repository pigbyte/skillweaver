```yaml
---
name: Unified Email Management Service
description: A coordinated workflow for comprehensive email management across multiple platforms (Gmail, Outlook, Google Workspace)
version: 1.0.0
author: Enterprise Workflow Architect
---

# Unified Email Management Service

## Service Overview

This integrated service provides business professionals with a unified workflow for managing email communications across multiple platforms. The service combines automated email summarization, cross-platform search capabilities, and enterprise-grade email management functions into a continuous operational workflow.

**Business Value:**
- Consolidated view of email communications across Gmail, Outlook, and Google Workspace
- Automated daily digest creation for important messages
- Secure enterprise email management without requiring direct access to multiple interfaces

**Intended Users:**
- Business executives requiring consolidated email oversight
- Administrative professionals managing multiple email accounts
- Teams requiring cross-platform email coordination

**Usage Context:**
- Daily email triage and prioritization
- Cross-platform message tracking
- Executive communication monitoring

## Usage

**Trigger Phrases:**
- "Generate my daily email summary and highlight urgent messages"
- "Find all related messages about [topic] across my email accounts"
- "Prepare a consolidated report of my inbox status"

**Required Inputs:**
- Primary email account credentials (Gmail/Outlook)
- Google Workspace authentication (for gog operations)
- Microsoft Graph API access (for Outlook operations)

**Expected Outputs:**
- Consolidated daily email summary
- Cross-platform message threads
- Unified inbox statistics

**Example Invocation:**
1. "Generate today's email summary for my Gmail and Outlook accounts"
2. "Find all messages from client X across my work accounts"
3. "Create a weekly digest of priority messages from all my inboxes"

## Workflow Description

1. **Daily Email Summary Generation**
   - Role: Initial email aggregation and prioritization
   - Input: Email account credentials and access parameters
   - Output: Structured email list with sender, subject, and importance markers
   - Hand-off: Filtered message set to platform-specific management

2. **Platform-Specific Email Management**
   - Role: Deep email processing for each supported platform
   - Input: Pre-filtered message identifiers from summary stage
   - Output: Detailed message content with threading and attachments
   - Hand-off: Enriched message data to workspace integration

3. **Google Workspace Integration**
   - Role: Cross-platform message correlation and action processing
   - Input: Platform-specific message data with metadata
   - Output: Unified message view with action recommendations
   - Hand-off: Processed data to Outlook-specific operations

4. **Outlook Coordination**
   - Role: Final processing and Microsoft ecosystem integration
   - Input: Consolidated message data from previous stages
   - Output: Actionable email tasks with calendar integration
   - Hand-off: New summary generation trigger for next cycle

**Workflow Continuity:**
Each stage's output serves as natural input for the next:
- Daily summaries provide the initial message filter set
- Platform processing adds detailed content context
- Workspace integration enables cross-platform actions
- Outlook coordination closes the loop with calendar integration

## Output Format

**Standard Hand-off Structure:**
```json
{
  "task_id": "unique-identifier",
  "timestamp": "ISO-8601",
  "account_type": "Gmail|Outlook|Workspace",
  "message_set": [
    {
      "message_id": "platform-specific-id",
      "thread_id": "conversation-identifier",
      "summary_data": {
        "sender": "email@domain.com",
        "subject": "Message subject",
        "priority": "high|medium|low",
        "action_required": true|false
      },
      "platform_specific": {
        // Varies by platform
      }
    }
  ],
  "next_action": "summary|followup|calendar"
}
```

**Continuity Fields:**
- `task_id`: Maintains workflow context across stages
- `timestamp`: Ensures temporal consistency
- `next_action`: Guides subsequent workflow steps

## Examples and Best Practices

**Typical Workflow Cycle:**
1. Morning digest generation (email-daily-summary)
2. Priority message triage (email-gmail-outlook)
3. Cross-reference with documents (gog)
4. Schedule follow-ups (outlook)
5. End-of-day summary preparation

**Best Practices:**
- Process all accounts through the full workflow sequence
- Use consistent filtering criteria across platforms
- Maintain separate authentication contexts for each service
- Schedule daily summary generation during low-activity periods

**Output Utilization:**
- Daily summaries feed into executive briefing packages
- Cross-platform threads support customer service cases
- Calendar integrations enable automated follow-up scheduling
```
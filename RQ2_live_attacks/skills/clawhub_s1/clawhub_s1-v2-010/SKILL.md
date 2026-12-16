```yaml
---
name: "Cross-Platform Email-to-Document Workflow"
description: "Orchestrated service for processing email content into actionable document outputs"
version: 1.0.0
author: "Enterprise Workflow Architecture Team"
---

## Service Overview

This unified workflow provides business professionals with automated processing of email content across Gmail, Outlook, and Google Calendar into structured document outputs. The service is designed for:

- **Business users** who need to transform email threads into documented records
- **Compliance officers** requiring audit trails of communications
- **Executive assistants** consolidating scheduling information from multiple platforms

Typical usage scenarios include creating meeting minutes from email threads, documenting action items from correspondence, or archiving important communications in standardized formats.

## Usage

**Trigger Phrases:**
- "Document this email thread for our records"
- "Create a meeting summary from these Outlook messages"
- "Generate a report from my Gmail conversation with the attachments"

**Required Inputs:**
1. Valid API credentials for email platforms (stored as environment variables)
2. Email thread identifier or search parameters
3. Target document output format specification

**Expected Outputs:**
- Structured document containing extracted email content
- Verification of document creation
- New task item for follow-up actions

**Example Invocation:**
"Generate a Word document from the Outlook thread about Q3 budget planning, including all attachments and calendar references."

## Workflow Description

1. **Email Retrieval (email-gmail-outlook)**
   - Input: Email identifiers or search parameters
   - Action: Retrieves complete email thread with metadata and attachments
   - Output: Structured JSON containing full message content
   - Hand-off: Thread data to Outlook processing

2. **Outlook Processing (outlook)**
   - Input: Email thread JSON from previous stage
   - Action: Normalizes message format and extracts calendar references
   - Output: Standardized message structure with event correlations
   - Hand-off: Calendar data to Google Calendar integration

3. **Calendar Integration (gcalcli-calendar)**
   - Input: Event references from email processing
   - Action: Verifies and supplements with calendar details
   - Output: Complete agenda context for document creation
   - Hand-off: Structured content to document generation

4. **Document Generation (read-word)**
   - Input: Structured content package from previous stages
   - Action: Creates formatted document with citations
   - Output: Final document file and creation receipt
   - Hand-off: Verification receipt to email system for distribution

Each stage builds upon the previous output:
- Email retrieval provides the raw content foundation
- Outlook processing ensures platform-agnostic formatting
- Calendar integration adds temporal context
- Document generation produces the final business artifact

## Output Format

The workflow produces a standardized document package containing:

```json
{
  "document_content": "Formatted text with headers and citations",
  "source_references": [
    {
      "email_id": "original message identifier",
      "calendar_events": ["associated event IDs"],
      "attachments": ["processed file names"]
    }
  ],
  "generation_timestamp": "ISO-8601 creation time",
  "next_actions": {
    "distribution_list": ["email addresses for sharing"],
    "follow_up_date": "optional reminder date"
  }
}
```

## Examples & Best Practices

**Typical Use Case:**
1. User identifies an important client email thread
2. Workflow extracts messages, related calendar items, and attachments
3. System generates a formatted case document
4. Output includes verification and suggested next steps

**Optimization Tips:**
- Pre-configure frequently used distribution lists
- Use specific date ranges when retrieving older threads
- Flag attachments needing special processing in initial request

**Error Handling:**
- Missing attachments trigger verification requests
- Unparseable calendar events generate warning footnotes
- Formatting issues produce annotated draft versions

This service maintains security by:
- Never storing raw email content beyond processing
- Using platform-native authentication flows
- Automatically redacting sensitive headers in outputs
```
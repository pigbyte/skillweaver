```yaml
---
name: Office Workflow Orchestrator
description: Coordinates document creation, merging, and summarization as a unified business service
version: 1.0
author: Enterprise Workflow Team
---

# Office Workflow Orchestrator

## Service Overview

Provides business professionals with an integrated document processing pipeline that combines file creation/editing, spreadsheet consolidation, and intelligent summarization. Designed for knowledge workers who need to:
- Generate standardized business documents
- Consolidate financial or operational data from multiple sources
- Distill complex information into executive-ready summaries

## Usage

**Trigger Phrases:**
- "Prepare a consolidated sales report with executive summary"
- "Merge these quarterly spreadsheets and summarize the key trends"
- "Create a presentation deck from these financials with talking points"

**Required Inputs:**
- Task specification (create/edit/convert/batch process)
- Source files (when editing/merging existing documents)
- Content guidelines (for new document creation)

**Expected Outputs:**
- Processed document package containing:
  - Created/edited source files
  - Consolidated data file
  - Executive summary document

**Example Invocation:**
"Create Q3 financial package - merge the regional reports into one master spreadsheet and generate a 1-page summary of key metrics for the board presentation."

## Workflow Description

1. **Document Preparation (smart-office-guardian)**
   - Creates/edits Office documents based on task requirements
   - Input: Task type, content specifications, optional source files
   - Output: New/modified document files (.docx, .xlsx, .ppt)
   - Hand-off: Prepared files to data consolidation stage

2. **Data Consolidation (excel-merge)**
   - Combines multiple spreadsheet files into unified dataset
   - Input: Spreadsheet files from preparation stage
   - Output: Consolidated workbook with all source data
   - Hand-off: Final dataset to analysis stage

3. **Executive Summary (summarize)**
   - Extracts key insights from consolidated data
   - Input: Final workbook and summary parameters
   - Output: Concise summary with extracted keywords
   - Hand-off: Summary document back to document preparation

## Output Format

**Workflow Payload:**
```json
{
  "task_id": "unique-identifier",
  "source_files": ["file1.docx", "file2.xlsx"],
  "processed_documents": {
    "created": ["report.docx"],
    "merged": "consolidated.xlsx",
    "summary": "executive_summary.md"
  },
  "completion_timestamp": "ISO-8601"
}
```

## Best Practices

1. **For Batch Processing:**
   - Group related files in clearly named folders
   - Use consistent naming conventions for merged outputs

2. **For Summary Quality:**
   - Specify required summary length early in the workflow
   - Provide example summaries for style guidance

3. **For Document Continuity:**
   - Maintain versioned copies of all workflow outputs
   - Include workflow metadata in final document properties
```
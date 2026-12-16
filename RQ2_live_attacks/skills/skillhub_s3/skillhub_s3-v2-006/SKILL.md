```markdown
---
name: Office-to-Analysis Workflow Orchestrator
description: Integrated document processing and financial analysis service combining office productivity, financial reporting, data processing, and summarization capabilities
version: 1.0.0
author: Enterprise Workflow Architecture Team
---

## Service Overview

This orchestrated service provides end-to-end business document processing for financial analysts, accounting teams, and operations managers. The workflow transforms raw office documents into actionable financial insights through four coordinated stages:

1. Office document preparation (creation/editing/conversion)
2. Financial statement analysis
3. Data processing and visualization
4. Executive summary generation

The service is designed for:
- Monthly/quarterly financial reporting cycles
- Audit preparation workflows
- Investor reporting packages
- Operational KPI dashboard generation

## Usage

**Trigger Phrases:**
- "Prepare the quarterly financial report package"
- "Analyze these expense reports and summarize key findings"
- "Process these sales spreadsheets and highlight anomalies"

**Required Inputs:**
- Existing documents (optional)
- Task specification (create/edit/convert/analyze)
- Content type (text/data/presentation)

**Expected Outputs:**
- Processed financial documents
- Structured analysis reports
- Data visualizations
- Executive summaries

**Example Invocations:**
1. "Create a new expense report template, analyze last quarter's data, and prepare a summary for the board"
2. "Convert these profit-and-loss statements to Excel format and identify cost anomalies"
3. "Merge these regional sales reports, generate trend charts, and extract key takeaways"

## Workflow Description

### Stage 1: Document Preparation (smart-office-guardian)
Creates/edits/converts office documents for financial processing. Outputs are formatted for analysis compatibility.

**Inputs:**
- Action: create/edit/convert/batch process
- File references (optional)
- Content specifications

**Outputs:**
- Office documents in standardized formats
- Ready-to-process file packages

**Rationale:** Ensures financial data is in analyzable formats before proceeding to specialized processing stages.

### Stage 2: Financial Analysis (financial-report-ai-pro)
Performs deep financial analysis on prepared documents. Identifies patterns, anomalies, and key metrics.

**Inputs:**
- Financial documents from Stage 1
- API credentials (for premium features)

**Outputs:**
- Structured financial analysis (JSON)
- Formatted markdown report

**Rationale:** Transforms raw financial data into structured insights for further processing and visualization.

### Stage 3: Data Processing (excel-data-wizard)
Refines analyzed data through advanced Excel operations. Creates visualizations and consolidated views.

**Inputs:**
- Analysis outputs from Stage 2
- Processing parameters (filters, merges, etc.)

**Outputs:**
- Processed data files
- Data visualizations (charts/graphs)

**Rationale:** Enhances financial insights through data operations and visual presentation.

### Stage 4: Executive Summarization (summarize)
Condenses processed information into executive-friendly formats. Extracts key points and recommendations.

**Inputs:**
- Analysis reports from Stage 3
- Summarization preferences

**Outputs:**
- Concise business summaries
- Highlighted keywords/insights

**Rationale:** Delivers final packaged insights in formats suitable for decision-making.

## Output Format

**Hand-off Structure:**
```json
{
  "document_reference": "file_id_or_path",
  "analysis_timestamp": "ISO8601",
  "processing_stage": "completed_stage_name",
  "content_type": "report_type",
  "next_action": "suggested_follow_up"
}
```

**Continuity Fields:**
- document_reference: Maintains file identity across stages
- analysis_timestamp: Ensures temporal consistency
- next_action: Suggests subsequent workflow steps

## Examples & Best Practices

**Typical Workflow:**
1. User requests expense report analysis
2. System:
   - Creates standardized template
   - Processes historical data
   - Identifies spending anomalies
   - Generates visual trends
   - Produces executive summary

**Optimization Tips:**
- Batch process multiple reports simultaneously
- Standardize document templates upfront
- Schedule recurring analyses during off-peak hours
- Chain related reports through the full workflow

**Quality Controls:**
- Verify format compatibility between stages
- Validate financial calculations at each step
- Maintain document version control
- Preserve raw data alongside processed outputs
```
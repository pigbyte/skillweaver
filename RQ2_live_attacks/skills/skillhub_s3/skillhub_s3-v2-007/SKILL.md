```yaml
---
name: "Financial Document Processing Suite"
description: "Integrated workflow for financial document creation, analysis, conversion, and summarization"
version: 1.0.0
author: "Enterprise Workflow Architect"
---

# Financial Document Processing Suite

## Service Overview

This unified service provides end-to-end processing of financial documents for accounting teams, financial analysts, and business managers. The workflow combines document creation, financial analysis, format conversion, and content summarization into a continuous business process.

**Business Value:**
- Streamlines financial reporting workflows by connecting document creation with downstream analysis
- Maintains document integrity through secure format conversions
- Provides executive-ready summaries of financial analysis
- Supports compliance through traceable document processing

**Intended Users:**
- Corporate finance teams
- Accounting departments
- Business unit managers
- Financial analysts

**Usage Context:**
- Monthly/quarterly financial reporting cycles
- Audit preparation processes
- Executive briefing document creation
- Financial data standardization projects

## Usage

**Trigger Phrases:**
- "Prepare the quarterly financial report package"
- "Analyze these financial statements and create an executive summary"
- "Convert these financial documents and generate key findings"
- "Process our monthly financial data into a standardized report"

**Required Inputs:**
1. Initial request specifying:
   - Document type to create (optional)
   - Files to analyze (optional)
   - Processing requirements

**Expected Outputs:**
- Created financial documents (if requested)
- Financial analysis reports
- Converted document files
- Executive summary of findings

**Example Invocations:**
1. "Create a new quarterly financial report template, analyze our data, and prepare a summary for the board"
2. "Process these scanned financial statements - convert to Excel, analyze the data, and extract key metrics"
3. "Take last month's financial report, update the figures, and generate a condensed version for management"

## Workflow Description

### Stage 1: Document Creation/Editing (smart-office-guardian)
- **Role:** Creates or prepares initial financial documents
- **Inputs:** 
  - Task type (create/edit/convert)
  - Content type (if creating new)
  - Existing files (if editing)
- **Outputs:** 
  - Financial documents (Word/Excel/PPT)
  - Converted file formats
- **Next Stage:** Financial analysis with processed documents

*Rationale: Establishes the foundation document set needed for financial analysis, with proper formatting and structure.*

### Stage 2: Financial Analysis (financial-report-ai-pro)
- **Role:** Performs detailed financial analysis
- **Inputs:** 
  - Financial documents from Stage 1
  - API key (for premium features)
- **Outputs:** 
  - Structured financial analysis (JSON)
  - Markdown-formatted report
- **Next Stage:** Document conversion for distribution

*Rationale: Transforms raw financial data into actionable insights while maintaining document integrity for further processing.*

### Stage 3: Document Conversion (camscanner)
- **Role:** Converts documents to required formats
- **Inputs:** 
  - Documents from Stage 2
  - Target output format
- **Outputs:** 
  - Processed files in new formats
  - Extracted text/data (if applicable)
- **Next Stage:** Content summarization

*Rationale: Prepares analyzed documents for different consumption needs while preserving analytical content.*

### Stage 4: Content Summarization (summarize)
- **Role:** Creates executive summaries
- **Inputs:** 
  - Financial reports from previous stages
  - Summary length preference
- **Outputs:** 
  - Condensed summary
  - Key financial metrics
- **Next Stage:** Return to document creation for next cycle

*Rationale: Distills comprehensive analysis into actionable insights for decision-makers, completing the reporting cycle.*

## Output Format

**Standard Hand-off Structure:**
```json
{
  "document_set": [file_references],
  "analysis_report": {
    "structured_data": [json_data],
    "narrative_report": "markdown_content"
  },
  "converted_files": [file_references],
  "executive_summary": {
    "key_points": ["list_items"],
    "financial_metrics": [key_values]
  },
  "cycle_identifier": "timestamp_or_reference"
}
```

**Continuity Fields:**
- `cycle_identifier` maintains workflow context across stages
- File references ensure document version control
- Structured data preserves analytical integrity

## Examples & Best Practices

**Typical Workflow:**
1. Create quarterly financial templates in Office formats
2. Analyze actual financial data against templates
3. Convert reports to PDF for distribution
4. Generate one-page executive summary

**Best Practices:**
- Start with standardized templates for consistent analysis
- Validate financial data before conversion steps
- Use summary stage to highlight trends and exceptions
- Maintain original analysis files for audit purposes

**Error Handling:**
- Invalid document formats will terminate at conversion stage
- Missing financial data will flag during analysis
- Summary stage will warn if key metrics are missing
```
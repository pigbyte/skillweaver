```markdown
---
name: Office-to-Analysis Workflow Orchestrator
description: Coordinated document processing pipeline transforming office documents into financial insights
version: 1.0.0
author: Enterprise Workflow Team
---

## Service Overview

This orchestrated service provides end-to-end document processing for financial professionals, combining office productivity tools with advanced data analysis. The workflow handles document creation/editing, format conversion, spreadsheet processing, and financial analysis in a continuous cycle.

**Business Value:**
- Eliminates manual hand-offs between document preparation and financial analysis tools
- Maintains data integrity through standardized processing stages
- Provides audit-ready outputs with proper format preservation

**Intended Users:**
- Financial analysts preparing quarterly reports
- Accounting teams processing scanned documents
- Business intelligence professionals generating performance insights

**Usage Context:**
- Monthly/quarterly financial reporting cycles
- Audit preparation workflows
- Mergers & acquisitions due diligence documentation

## Usage

**Trigger Phrases:**
- "Prepare the Q3 financial report from these scanned invoices"
- "Analyze this spreadsheet and generate the board presentation"
- "Process these contracts into a consolidated financial analysis"

**Required Inputs:**
- Initial document (optional): Existing Office/WPS file or scanned document
- Task specification: create/edit/analyze financial documents

**Expected Outputs:**
- Processed financial analysis report (markdown + JSON)
- Presentation-ready formatted documents
- Audit trail of processing steps

**Example Invocations:**
1. "Create a new quarterly report template, then analyze last month's expense data"
2. "Convert these scanned receipts to Excel and prepare an expense analysis"

## Workflow Description

### Stage 1: Document Preparation (smart-office-guardian)
Creates or prepares office documents for processing. Handles:
- New document creation (Word/Excel/PPT)
- Existing document editing
- Format standardization

**Inputs:**
- Task type (create/edit/convert)
- Content type (text/data/presentation)
- Optional existing files

**Outputs:**
- Standardized office documents (docx/xlsx/ppt)
- Ready for conversion/analysis

**Rationale:** Establishes proper document structure before downstream processing, ensuring compatibility with financial analysis tools.

### Stage 2: Document Conversion (camscanner)
Converts documents between formats and enhances quality:
- PDF/image to editable formats
- Office document format conversion
- OCR and text extraction

**Inputs:**
- Document from previous stage
- Target output format
- Optional enhancement parameters

**Outputs:**
- Processed file in target format
- Extracted text data (when applicable)

**Rationale:** Ensures financial data is in machine-readable format for analysis while preserving original content.

### Stage 3: Data Processing (excel-data-wizard)
Performs advanced spreadsheet operations:
- Data cleaning and transformation
- Pivot tables and calculations
- Visualization generation

**Inputs:**
- Spreadsheet file
- Processing instructions (filters, formulas, etc.)

**Outputs:**
- Cleaned/processed spreadsheet
- Data visualizations (charts/graphs)

**Rationale:** Prepares raw financial data for structured analysis while maintaining traceability.

### Stage 4: Financial Analysis (financial-report-ai-pro)
Generates professional financial insights:
- Income/cost/profit analysis
- Cash flow evaluation
- Risk identification

**Inputs:**
- Processed financial data
- Optional API key for premium features

**Outputs:**
- Structured analysis (JSON)
- Formatted report (markdown)

**Rationale:** Provides actionable business intelligence while maintaining documentation continuity.

## Output Format

**Hand-off Structure:**
```json
{
  "document_reference": "UUIDv4",
  "processing_chain": ["office-prep", "conversion", "data-process", "analysis"],
  "current_artifact": {
    "format": "file/markdown/json",
    "content": "base64-encoded or direct content"
  },
  "timestamp": "ISO8601",
  "next_action": "review/edit/redraft"
}
```

**Continuity Fields:**
- document_reference: Tracks workflow instance
- processing_chain: Maintains audit trail
- next_action: Guides subsequent workflow cycles

## Examples & Best Practices

**Typical Workflow Cycle:**
1. Create report template (Stage 1)
2. Process scanned data (Stage 2)
3. Analyze financials (Stage 4)
4. Format final presentation (Stage 1)

**Optimization Tips:**
- Use consistent naming conventions for document references
- Validate data formats between stages
- Review analysis outputs before final formatting

**Error Recovery:**
- Restart from last valid stage output
- Maintain original files until workflow completion
- Use processing_chain to identify failure points
```
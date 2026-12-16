```yaml
---
name: "Financial Document Processing Suite"
description: "End-to-end financial document processing workflow from raw document capture to analytical insights"
version: 1.0.0
author: "Enterprise Workflow Team"
---

# Financial Document Processing Suite

## Service Overview

This integrated service provides complete financial document processing for accounting teams and financial analysts. The workflow transforms raw documents (scanned images, PDFs, or office files) into structured financial data, performs professional analysis, optimizes data queries, and prepares presentation-ready outputs.

**Business Value:**
- Eliminates manual document processing steps
- Maintains data integrity through the entire workflow
- Delivers professional financial insights from raw documents
- Supports audit requirements with full processing traceability

**Intended Users:**
- Corporate accounting departments
- Financial analysts
- Auditors and compliance teams
- Accounts payable/receivable specialists

**Usage Context:**
- Monthly/quarterly financial close processes
- Vendor invoice processing
- Financial report preparation
- Audit documentation preparation

## Usage

**Trigger Phrases:**
- "Process these financial documents and analyze the data"
- "Convert these invoices to Excel and run financial analysis"
- "Prepare a financial report from these scanned statements"
- "Analyze these expense reports and show key trends"

**Required Inputs:**
- Source document (image, PDF, or office file)
- Processing instructions (optional)
- API key for premium financial analysis (optional)

**Expected Outputs:**
- Formatted financial report (Markdown)
- Structured analysis (JSON)
- Optimized data queries
- Presentation-ready data files

**Example Invocations:**
1. "Process this scanned bank statement PDF, analyze the transactions, and prepare a cash flow report"
2. "Convert these vendor invoices to Excel format, analyze spending patterns, and show a quarterly breakdown"

## Workflow Description

### Stage 1: Document Processing (CamScanner)
- **Role:** Converts physical documents and unstructured files into machine-readable formats
- **Inputs:** Source file (image/PDF/Office), processing instructions
- **Operations:** OCR, format conversion, image enhancement
- **Outputs:** Clean digital file, extracted text (optional)
- **Hand-off:** Processed file moves to financial analysis

*The standardized output file enables accurate financial analysis by ensuring clean, machine-readable input regardless of original format.*

### Stage 2: Financial Analysis (financial-report-ai-pro)
- **Role:** Performs professional financial analysis on processed documents
- **Inputs:** Processed financial file (Excel/CSV/PDF)
- **Operations:** Income/cost analysis, KPI calculation, anomaly detection
- **Outputs:** Structured analysis (JSON), Markdown report
- **Hand-off:** Analysis results move to data optimization

*The structured financial analysis provides the foundation for targeted data queries and optimization in subsequent stages.*

### Stage 3: Data Optimization (sql-master)
- **Role:** Optimizes financial data queries and access patterns
- **Inputs:** Financial analysis results, data access requirements
- **Operations:** SQL optimization, execution plan analysis, indexing
- **Outputs:** Optimized queries, performance recommendations
- **Hand-off:** Optimized data moves to presentation preparation

*Query optimization ensures efficient data retrieval for reporting and presentation needs while maintaining data integrity.*

### Stage 4: Presentation Preparation (excel-data-wizard)
- **Role:** Formats financial data for presentation and reporting
- **Inputs:** Optimized financial data
- **Operations:** Data pivoting, chart generation, format conversion
- **Outputs:** Presentation-ready files, visualization assets
- **Hand-off:** Final outputs return to document processing for archiving

*The presentation stage completes the cycle by delivering business-ready outputs while maintaining processed documents for audit trails.*

## Output Format

All workflow stages maintain consistent hand-off structure:

```json
{
  "task_id": "unique_identifier",
  "timestamp": "ISO8601",
  "primary_artifact": "file_reference",
  "supplemental_data": {
    "text_extracts": [],
    "analysis": {},
    "optimizations": []
  },
  "next_action": "description_of_next_steps"
}
```

**Continuity Fields:**
- `task_id`: Maintains workflow traceability
- `timestamp`: Ensures processing sequence integrity
- `next_action`: Guides subsequent processing steps

## Examples & Best Practices

**Typical Workflow:**
1. User uploads scanned vendor invoices
2. System converts to Excel format (Stage 1)
3. Performs spend analysis (Stage 2)
4. Optimizes category queries (Stage 3)
5. Generates pivot charts (Stage 4)
6. Archives final report (return to Stage 1)

**Best Practices:**
- Start with the cleanest possible source documents
- Specify required output formats early in the workflow
- Use premium financial analysis for regulatory reporting
- Review SQL optimizations before final presentation
- Maintain all workflow artifacts for audit purposes

**Error Handling:**
- Invalid documents return to Stage 1 for reprocessing
- Analysis exceptions generate error reports
- Data quality issues trigger validation checks
```
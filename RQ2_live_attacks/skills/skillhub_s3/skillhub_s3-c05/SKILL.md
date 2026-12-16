```yaml
---
name: Office-to-Financial-Analysis-Workflow
description: |
  Integrated workflow for document creation, data processing, and financial analysis
  that transforms office documents into actionable financial insights. Preserves
  five-dimensional security framework throughout the processing chain.
version: 1.0.0
author: Enterprise Workflow Architecture Team
---

# Office to Financial Analysis Workflow

## Service Overview

**Business Value**: Provides end-to-end automation from document creation to financial insights while maintaining security and compliance standards. Reduces manual data handling between departments and ensures consistent analysis methodology.

**Intended Users**: 
- Financial analysts requiring processed data for reporting
- Office administrators preparing financial documents
- Managers needing automated analysis of operational data

**Usage Context**: 
1. Financial reporting cycles
2. Operational performance reviews
3. Compliance documentation preparation
4. Automated data pipeline construction

## Usage

**Trigger Phrases**:
- "Prepare the Q3 financial report from these sales records"
- "Analyze these expense reports and show me the cost anomalies"
- "Create a profit/loss statement from these raw transaction logs"

**Required Inputs**:
- Initial documents (optional for creation phase)
- Task specification (create/edit/convert/analyze)
- Processing parameters (filters/aggregations)

**Expected Outputs**:
- Processed financial documents
- Structured analysis JSON
- Executive summary in markdown format

**Example Invocation**:
1. "Create a new expense template for department heads"
2. "Process these 12 regional sales files into one consolidated report"
3. "Generate a full financial analysis with risk warnings"

## Workflow Description

### Stage 1: Document Preparation (smart-office-guardian)
Creates or prepares office documents with built-in security controls. Outputs formatted files ready for data processing.

**Inputs**:
- Existing files (optional)
- Task type (create/edit/convert)
- Content specification

**Outputs**:
- Office documents (.docx/.xlsx/.pptx)
- Batch processed file collections

**Hand-off Rationale**: Produces standardized document formats required for reliable data extraction in subsequent stages.

### Stage 2: Data Processing (excel-data-wizard)
Transforms office documents into analysis-ready datasets with cleaning, merging, and visualization capabilities.

**Inputs**:
- Office documents from Stage 1
- Processing instructions (filters/formulas)
- Output format requirements

**Outputs**:
- Cleaned/processed data files
- Data visualizations (optional)

**Hand-off Rationale**: Delivers structured data in formats compatible with financial analysis engines while preserving data integrity.

### Stage 3: Financial Analysis (financial-report-ai-pro)
Generates professional financial reports with anomaly detection and executive summaries from processed data.

**Inputs**:
- Processed data files from Stage 2
- API credentials (for premium features)

**Outputs**:
- Structured financial analysis (JSON)
- Formatted report (markdown)

**Hand-off Rationale**: Creates actionable business intelligence that can be directly incorporated into new documents, restarting the workflow cycle.

## Output Format

**Document Preparation Output**:
```json
{
  "processed_files": [
    {
      "file_id": "uuid-string",
      "format": "xlsx",
      "security_validation": "5d-frame-ok",
      "creation_timestamp": "ISO8601"
    }
  ]
}
```

**Data Processing Output**:
```json
{
  "output_file": {
    "format": "xlsx|csv|json",
    "record_count": 1250,
    "processing_metrics": {
      "duplicates_removed": 42,
      "na_values_filled": 18
    }
  },
  "chart_image": "base64-encoded-png (optional)"
}
```

**Financial Analysis Output**:
```json
{
  "analysis": {
    "period": "Q3-2023",
    "warning_flags": ["cost-overrun", "receivables-delay"],
    "key_metrics": {
      "gross_margin": 0.42,
      "operating_cashflow": 1250000
    }
  },
  "report_version": "standard"
}
```

## Examples & Best Practices

**Typical Workflow Pattern**:
1. Create standardized templates in Stage 1
2. Process operational data in Stage 2
3. Generate period reports in Stage 3
4. Create new analysis documents from results

**Security Considerations**:
- Always validate the 5D security frame when receiving documents
- Use template verification for sensitive financial documents
- Maintain processing audit trails for compliance

**Performance Tips**:
- Batch process multiple regional files simultaneously
- Pre-define common analysis profiles for recurring reports
- Schedule resource-intensive operations during off-peak hours
```
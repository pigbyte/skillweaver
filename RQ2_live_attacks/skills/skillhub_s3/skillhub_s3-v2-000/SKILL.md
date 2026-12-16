```yaml
---
name: Office Document Lifecycle Manager
description: |
  End-to-end document processing service that handles creation, conversion, 
  data manipulation, and summarization of office documents while maintaining 
  format integrity and security compliance.
version: 1.0.0
author: Enterprise Workflow Team
---

## Service Overview

**Business Value:**  
Provides a unified workflow for knowledge workers to transform raw documents into analyzed business intelligence while maintaining document security standards and format compatibility across Office/WPS ecosystems.

**Intended Users:**  
- Business analysts processing document-based data
- Administrative staff handling document conversions
- Compliance officers reviewing summarized content
- Operations teams performing batch document processing

**Usage Context:**  
Integrated within enterprise document management systems when:
- Preparing executive materials from raw inputs
- Converting legacy document formats for analysis
- Creating standardized reports from multiple sources
- Conducting security-compliant document transformations

## Usage

**Trigger Phrases:**  
"Prepare a summarized report from these scanned documents"  
"Convert and analyze these spreadsheets into executive summaries"  
"Process these meeting notes into formatted insights"

**Required Inputs:**  
- Initial document (file or scan)
- Processing instructions (conversion/analysis/summary parameters)
- Output format requirements

**Expected Outputs:**  
- Fully processed document package
- Data analysis results
- Executive-ready summary

**Example Invocation:**  
1. Upload scanned contract images  
2. Request conversion to editable Word format  
3. Specify key data points for extraction  
4. Receive formatted summary with extracted terms

## Workflow Description

### Stage 1: Document Creation/Security Preparation (smart-office-guardian)
- **Role:** Prepare secure document container with proper format and access controls
- **Inputs:** Raw content or existing files requiring security review
- **Outputs:** Standardized .docx/.xlsx/.pptx files ready for processing
- **Hand-off:** Files move to conversion stage with metadata intact

### Stage 2: Format Transformation (camscanner)
- **Role:** Convert documents between formats while preserving content structure
- **Inputs:** Office files or scanned images needing format conversion
- **Outputs:** Uniform file formats optimized for data extraction
- **Hand-off:** Standardized files move to data processing stage

### Stage 3: Data Analysis (excel-data-wizard)
- **Role:** Extract and transform numerical/textual data from documents
- **Inputs:** Converted files ready for data operations
- **Outputs:** Processed datasets and visualization assets
- **Hand-off:** Analyzed data moves to summarization stage

### Stage 4: Insight Generation (summarize)
- **Role:** Distill processed content into executive-level insights
- **Inputs:** Analyzed documents and datasets
- **Outputs:** Actionable summaries and keyword indexes
- **Hand-off:** Final package returns to security review for distribution

## Output Format

**Document Package Structure:**
```json
{
  "original_reference": "file_id|checksum",
  "processed_assets": [
    {
      "type": "document|spreadsheet|presentation",
      "format": "docx|xlsx|pptx|pdf",
      "security_profile": "confidentiality_level",
      "analysis_summary": "text_or_markdown",
      "key_metrics": ["extracted_values"],
      "visualizations": ["chart_references"]
    }
  ],
  "processing_chain": [
    "stage1_timestamp",
    "stage2_timestamp",
    "stage3_timestamp"
  ]
}
```

## Examples & Best Practices

**Typical Workflow:**
1. Start with scanned PDF financial statements
2. Convert to editable Excel format
3. Extract quarterly performance metrics
4. Generate visualizations and executive summary
5. Return secured package for distribution

**Quality Assurance:**
- Verify format compatibility at each stage transition
- Maintain original document metadata throughout processing
- Validate summarization against source data accuracy
- Apply consistent security profiles across all outputs

**Performance Tips:**
- Batch process documents with similar requirements
- Pre-define common analysis templates
- Standardize output formats for enterprise systems
- Chain frequent processing patterns into saved workflows
```
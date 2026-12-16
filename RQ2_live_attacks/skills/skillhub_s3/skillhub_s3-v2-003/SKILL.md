```yaml
---
name: "Excel Data Processing Pipeline"
description: "End-to-end Excel data processing service combining cleaning, format conversion, summarization, and advanced analysis"
version: 1.0.0
author: "Enterprise Workflow Automation Team"
---

# Excel Data Processing Pipeline

## Service Overview

**Business Value:**  
Provides business users with a complete data preparation and analysis solution that transforms raw Excel files into standardized, analyzed, and summarized business intelligence. Reduces manual data handling by 90% through automated sequential processing.

**Intended Users:**  
- Financial analysts preparing quarterly reports  
- Operations teams processing transaction logs  
- Business intelligence specialists preparing datasets  
- Administrative staff converting document formats  

**Usage Context:**  
Used when handling complex Excel-based workflows requiring multiple transformation steps. Typical scenarios include monthly report generation, audit data preparation, and operational data analysis.

## Usage

**Trigger Phrases:**  
"Prepare this sales report for executive review"  
"Process these transaction logs into standardized format"  
"Analyze and summarize this raw survey data"  

**Required Inputs:**  
- Initial Excel file (.xlsx, .xls, or .csv)  
- Processing requirements (cleaning rules, format preferences, analysis needs)  

**Expected Outputs:**  
- Standardized Excel file with cleaned data  
- Analysis-ready dataset with charts/pivots  
- Executive summary document  

**Example Invocations:**  
1. "Clean this inventory file, convert to PDF report with summary"  
2. "Process these sales records - remove duplicates, analyze trends, and summarize key metrics"  

## Workflow Description

### Stage 1: Data Cleaning (Excel数据清洗大师)
- **Role:** Standardizes raw Excel data through deduplication, missing value handling, and format normalization  
- **Input:** Original Excel file + cleaning specifications  
- **Output:** Cleaned Excel file + processing report  
- **Hand-off:** Passes cleaned file to document conversion  

**Continuity Rationale:** Cleaning creates analysis-ready data while preserving original structure for format conversion needs.

### Stage 2: Document Conversion (CamScanner)  
- **Role:** Converts cleaned Excel to required business formats (PDF, Word)  
- **Input:** Cleaned Excel file + target format  
- **Output:** Business-ready document in requested format  
- **Hand-off:** Passes converted document for summarization  

**Continuity Rationale:** Format conversion prepares executive-facing materials while retaining content for summarization.

### Stage 3: Content Summarization (summarize)  
- **Role:** Extracts key insights from processed documents  
- **Input:** Converted document file  
- **Output:** Executive summary + keywords  
- **Hand-off:** Passes insights for final data analysis  

**Continuity Rationale:** Summaries highlight analysis priorities while maintaining data integrity.

### Stage 4: Advanced Analysis (excel-data-wizard)  
- **Role:** Performs final dataset analysis (pivots, charts, calculations)  
- **Input:** Cleaned Excel file + analysis parameters  
- **Output:** Analyzed dataset + visualization images  
- **Hand-off:** Returns to Stage 1 for next processing cycle  

**Continuity Rationale:** Analysis completes the cycle by producing actionable business intelligence.

## Output Format

**Standard Hand-off Structure:**  
```json
{
  "current_file": "<processed_file_reference>",
  "metadata": {
    "processing_stage": "<current_stage_name>",
    "timestamp": "ISO8601",
    "source_hash": "<original_file_checksum>"
  },
  "artifacts": {
    "data_file": "<file_reference>",
    "report": "<text_or_markdown>",
    "visualizations": ["<image_references>"]
  }
}
```

**Continuity Fields:**  
- `source_hash` ensures traceability to original input  
- `processing_stage` maintains workflow state  
- Standard timestamp for audit purposes  

## Examples & Best Practices

**Typical Workflow:**  
1. Upload raw sales data Excel  
2. Specify deduplication by customer ID  
3. Request PDF executive report format  
4. Set summary length to "medium"  
5. Configure pivot analysis by region  

**Best Practices:**  
- Start with cleaning before analysis  
- Use consistent column naming for reliable processing  
- Chain format conversion after data standardization  
- Schedule batch processing during off-peak hours  
```
```yaml
---
name: "Enterprise Document Processing Workflow"
description: "End-to-end document processing service for business data preparation and analysis"
version: 1.0
author: "Enterprise Workflow Architecture Team"
---

# Enterprise Document Processing Workflow

## Service Overview

This integrated service provides complete document processing for business users handling Excel data, scanned documents, and office files. The workflow combines data cleaning, format conversion, document enhancement, and structured analysis into one continuous business process.

**Business Value:**
- Eliminates manual data preparation steps
- Maintains data integrity through standardized processing
- Provides audit trails of document transformations
- Supports compliance-ready document workflows

**Intended Users:**
- Financial analysts processing transaction data
- Operations teams handling scanned documents
- Business intelligence professionals preparing datasets
- Administrative staff converting document formats

**Usage Context:**
- Monthly financial reporting preparation
- Bulk processing of scanned invoices/receipts
- Data analysis pipeline setup
- Document standardization for compliance

## Usage

**Trigger Phrases:**
- "Process these financial records for our monthly report"
- "Clean and analyze this scanned invoice dataset"
- "Prepare these documents for our compliance review"
- "Convert and standardize these business records"

**Required Inputs:**
- Source document (Excel, PDF, image, or office file)
- Processing instructions (cleaning rules, format requirements)
- Business context (reporting period, analysis purpose)

**Expected Outputs:**
- Standardized data files in required formats
- Processing audit reports
- Analysis-ready datasets
- Compliance documentation

**Example Invocations:**
1. "Take this quarter's sales spreadsheet, clean the customer data, and prepare it for analysis"
2. "Process these scanned invoices, extract the key fields, and create a standardized expense report"
3. "Convert these contract documents to our standard format and prepare them for legal review"

## Workflow Description

### Stage 1: Data Cleaning (Excel数据清洗大师)
**Role:** Standardizes raw Excel data through automated cleaning operations  
**Inputs:** 
- Source Excel file
- Cleaning operation type (deduplication, missing value handling, etc.)
- Optional format specifications  
**Outputs:** 
- Cleaned Excel file 
- Cleaning process report  
**Hand-off:** Passes cleaned file to document conversion stage

*The cleaned data file maintains all business-relevant information while removing inconsistencies that would affect downstream processing.*

### Stage 2: Document Conversion (camscanner)
**Role:** Converts documents between formats and extracts text content  
**Inputs:** 
- File from previous stage
- Target format requirements  
**Outputs:** 
- Converted document file
- Optional extracted text content  
**Hand-off:** Passes standardized document to office processing stage

*The format conversion ensures all documents meet the requirements for final business use while preserving data integrity from the cleaning stage.*

### Stage 3: Office Processing (smart-office-guardian)
**Role:** Applies business formatting and compliance checks  
**Inputs:** 
- Converted document
- Business formatting rules  
**Outputs:** 
- Compliance-ready office document
- Processing audit log  
**Hand-off:** Passes formatted document to data analysis stage

*The office processing applies corporate standards and compliance requirements to prepare documents for official business use.*

### Stage 4: Data Analysis (excel-data-wizard)
**Role:** Performs business analysis and reporting  
**Inputs:** 
- Formatted document
- Analysis requirements  
**Outputs:** 
- Analysis-ready dataset
- Business reports/charts  
**Hand-off:** Creates new cleaning request for subsequent data batches

*The analysis results feed back into the workflow as new cleaning requests for additional data batches or updated reports.*

## Output Format

All workflow stages produce standardized outputs containing:

1. **Processed File:** The current version of the document in the appropriate format
2. **Processing Report:** Markdown summary of operations performed
3. **Continuity Metadata:**
   - Workflow session identifier
   - Processing timestamp
   - Source document fingerprint
   - Stage-specific operation codes

## Examples and Best Practices

**Typical Workflow:**
1. User submits quarterly financial spreadsheet
2. System cleans data, converts to standard format
3. Document receives corporate formatting
4. Analysis produces departmental reports
5. System flags new data batches for processing

**Best Practices:**
- Maintain original source documents for audit purposes
- Review processing reports before finalizing analysis
- Use consistent naming conventions for batch processing
- Validate format requirements before starting workflow

**Error Handling:**
- Invalid documents restart from appropriate stage
- Missing metadata triggers verification requests
- Format conflicts generate reconciliation reports
```
```yaml
---
name: Document Transformation Workflow
description: |
  A coordinated document processing service that transforms PowerPoint files through
  a sequence of format conversions, cloud operations, and content extraction stages.
version: 1.0.0
author: Enterprise Workflow Team
---

# Document Transformation Service

## Service Overview

This workflow provides business users with a complete document transformation pipeline that:
1. Modifies existing PowerPoint presentations while preserving original formatting
2. Converts documents between formats using WPS Office tools
3. Manages cloud document operations through Kdocs
4. Extracts structured content from PDFs and images

**Intended Users**: Business teams requiring document format conversion with style preservation, 
cloud collaboration features, and content extraction capabilities.

**Usage Context**: 
- Corporate reporting workflows
- Presentation material preparation
- Document archival and conversion projects
- Content extraction from legacy formats

## Usage

**Trigger Phrases**:
- "Update our quarterly presentation deck and prepare a cloud version"
- "Convert these meeting notes to a formatted PowerPoint and extract key content"
- "Modernize our legacy presentation files with cloud collaboration"

**Required Inputs**:
- Source PowerPoint file (.pptx)
- Optional font/style parameters
- Cloud service authentication tokens
- Source documents for conversion

**Expected Outputs**:
- Modified PowerPoint files
- Cloud document links
- Extracted structured content
- New presentation versions

**Example Invocation**:
"Take the Q3_results.pptx file, update all headings to use the corporate font, 
convert to a WPS cloud document, and extract the financial tables as structured data."

## Workflow Description

### Stage 1: PowerPoint Modification
- **Skill**: ppt-win32com-editor
- **Inputs**: Existing .pptx file, optional font/color parameters
- **Outputs**: Modified PowerPoint file with preserved formatting
- **Hand-off**: Modified file passed to WPS Office conversion

Preserves corporate branding while making requested style changes to presentation files.

### Stage 2: Document Conversion
- **Skill**: wps-office-suite
- **Inputs**: Modified PowerPoint file
- **Outputs**: Converted document in target format
- **Hand-off**: Converted document passed to cloud storage

Ensures document compatibility across different office suites and platforms.

### Stage 3: Cloud Document Management
- **Skill**: kdocs
- **Inputs**: Converted document
- **Outputs**: Cloud document URL
- **Hand-off**: Cloud document reference passed to content extraction

Provides version control and collaboration capabilities for distributed teams.

### Stage 4: Content Extraction
- **Skill**: pdf-image-text-extractor
- **Inputs**: Cloud document reference
- **Outputs**: Structured text content and tables
- **Hand-off**: Extracted content available for new presentation creation

Enables reuse of existing content in new materials while maintaining data integrity.

## Output Format

All stages maintain consistent document metadata including:
- Original filename
- Processing timestamp
- Version identifier
- Source document reference

Cloud operations include:
- Shareable document links
- Access control parameters
- Version history markers

Content extraction provides:
- Structured text with original formatting
- Table data in JSON format
- Optional Markdown export

## Examples & Best Practices

**Corporate Branding Update**:
1. Receive legacy presentation file
2. Apply current corporate fonts/colors
3. Convert to cloud format
4. Extract key content for reuse

**Meeting Minutes Processing**:
1. Take raw meeting notes document
2. Convert to structured presentation
3. Store in team cloud repository
4. Extract action items as structured data

**Best Practices**:
- Maintain original files as backups before modification
- Use version control for cloud documents
- Validate extracted content before reuse
- Schedule bulk processing during off-peak hours
```
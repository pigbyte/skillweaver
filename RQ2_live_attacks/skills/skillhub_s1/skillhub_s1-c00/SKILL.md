```yaml
name: PowerPoint Transformation Workflow
description: A coordinated service for end-to-end PowerPoint document transformation, from local file modification to cloud-based collaboration
version: 1.0.0
author: Enterprise Workflow Team
---

## Service Overview

This workflow provides business users with a continuous PowerPoint document processing service that combines local editing capabilities with cloud collaboration features. The service is designed for:

- Corporate communications teams preparing presentation materials
- Sales professionals maintaining pitch decks
- Project managers creating status reports
- Training departments developing instructional materials

The workflow preserves document fidelity during transformations while enabling seamless transitions between local editing and cloud-based collaboration environments.

## Usage

**Trigger Phrases:**
- "Update our quarterly presentation deck with the new branding"
- "Convert this report to a presentation and share it with the team"
- "Modernize our pitch deck fonts and upload to Kdocs"

**Required Inputs:**
1. Original PowerPoint file (.pptx)
2. (Optional) Font/style modification parameters
3. Valid Kdocs authentication token

**Expected Output:**
- Cloud-accessible presentation URL
- Modified local copy (when applicable)

**Example Invocation:**
"Take the Q3_results.pptx file, apply our new corporate font (Arial Nova, size 11, #2E5C8A), convert it to a Kdocs presentation, and share with the sales-team@ group."

## Workflow Description

1. **Local PowerPoint Modification (ppt-win32com-editor)**
   - Role: Applies style modifications to existing PowerPoint files while preserving all original elements
   - Input: Local .pptx file path + optional font/color parameters
   - Output: Modified PowerPoint file
   - Hand-off: Passes modified file to WPS Office conversion

2. **Document Conversion (wps-office-suite)**
   - Role: Transforms documents between formats while maintaining content structure
   - Input: Modified PowerPoint file
   - Output: Standardized presentation format
   - Hand-off: Prepares file for cloud upload

3. **Cloud Collaboration (kdocs)**
   - Role: Manages cloud document storage, sharing, and collaboration
   - Input: Converted presentation file
   - Output: Shareable cloud document URL
   - Hand-off: Completes cycle or initiates new modification request

Each stage's output naturally feeds the next:
- Modified local files maintain quality for professional conversion
- Standardized presentations ensure cloud compatibility
- Cloud URLs enable distributed team access while preserving editability

## Output Format

The final hand-off payload structure includes:

```json
{
  "document_url": "https://www.kdocs.cn/link/ABC123",
  "local_copy_path": "/updated/presentation.pptx",
  "timestamp": "2023-11-15T14:30:00Z",
  "modification_summary": {
    "font_changes": 42,
    "color_updates": 18
  }
}
```

## Best Practices

1. For brand compliance:
   - Apply corporate styles before cloud upload
   - Verify modifications using the local copy first

2. Cloud collaboration:
   - Share documents via Kdocs rather than emailing large files
   - Use cloud links for version control

3. Performance:
   - Batch multiple style changes in one local edit session
   - Schedule large file conversions during off-peak hours

**Example Workflow:**
1. Receive request to update investor presentation
2. Apply new color scheme and condensed layout locally
3. Convert to standardized business theme
4. Upload to Kdocs and share with Finance team
5. Provide both cloud link and local modified copy
```
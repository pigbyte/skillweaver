```markdown
---
name: Enterprise Presentation Workflow Suite
description: Integrated workflow for corporate presentation lifecycle management - from document conversion to cloud collaboration with version control
version: 1.0.0
author: Enterprise Automation Team
---

## Service Overview

This unified service streamlines the complete corporate presentation workflow for business teams, transforming raw documents into polished presentations while maintaining version control and cloud accessibility. Designed for:

- Business analysts converting reports to presentations
- Marketing teams maintaining brand consistency across decks
- Project managers collaborating on stakeholder updates
- Administrative staff handling presentation versioning

The workflow preserves document fidelity during format conversions, enables cloud-based team collaboration, and provides enterprise-grade version control - eliminating manual file management overhead.

## Usage

**Trigger Phrases:**
- "Convert this project report to a client-ready presentation"
- "Update our quarterly deck with the new branding"
- "Collaborate on the investor pitch and track revisions"
- "Recover the previous version of the board meeting slides"

**Required Inputs:**
- Source document (Word/.docx or PowerPoint/.pptx)
- Branding parameters (optional: fonts, colors)
- Cloud storage credentials
- Version description (for snapshot tracking)

**Expected Outputs:**
- Version-controlled presentation files
- Cloud collaboration links
- Change audit trails
- Brand-compliant slide decks

**Example Invocations:**
1. "Take this Q3 report.docx, apply our corporate theme, and prepare a shared presentation for the management team"
2. "Update the sales deck.pptx with the new product colors (#7CBD3E) and save as version 2.1"
3. "Restore the previous version of the conference presentation before the last round of edits"

## Workflow Description

### Stage 1: Presentation Modification (ppt-win32com-editor)
**Role:** Applies brand-compliant formatting to existing presentations while preserving all original elements  
**Inputs:** 
- PowerPoint file path (.pptx)
- Optional styling parameters (font, size, color)  
**Outputs:** 
- Modified presentation file with consistent formatting  
**Hand-off:** Prepared file moves to conversion stage  

**Continuity Rationale:** Maintains corporate identity standards while preparing the file for subsequent conversion or cloud sharing.

### Stage 2: Document Conversion (wps-office-suite)  
**Role:** Transforms Word documents into presentation-ready format  
**Inputs:** 
- Source document (.docx)  
- Presentation title  
- Business theme selection  
**Outputs:** 
- PowerPoint version of source content  
**Hand-off:** Converted file moves to cloud collaboration  

**Continuity Rationale:** Ensures content structure remains intact during format transformation for team collaboration.

### Stage 3: Cloud Collaboration (kdocs)  
**Role:** Enables secure team access and real-time co-editing  
**Inputs:** 
- Authentication token  
- Presentation content  
**Outputs:** 
- Shareable document URL  
- Version availability flag  
**Hand-off:** Finalized presentation moves to version control  

**Continuity Rationale:** Provides persistent access point for distributed teams while preparing for version tracking.

### Stage 4: Version Control (doc-snapshot)  
**Role:** Maintains audit trail of presentation iterations  
**Inputs:** 
- Target directory  
- Change description  
- Platform context  
**Outputs:** 
- Version metadata (name, timestamp)  
- Human-readable operation log  
**Hand-off:** Versioned presentation available for further refinement  

**Continuity Rationale:** Creates recoverable milestones in the presentation lifecycle while enabling iterative improvements.

## Output Format

**Standard Hand-off Structure:**
```json
{
  "file_reference": "<path_or_url>",
  "version_metadata": {
    "current": "<version_identifier>",
    "previous": "<version_identifier>"
  },
  "styling_parameters": {
    "font": "<applied_font>",
    "color": "<hex_code>"
  },
  "access_controls": {
    "cloud_url": "<shareable_link>",
    "local_path": "<file_location>"
  }
}
```

**Continuity Fields:**
- `version_metadata` for snapshot recovery
- `styling_parameters` for brand compliance
- Timestamp in ISO format for audit purposes

## Best Practices

1. **Brand Management:** Apply corporate styles at the initial modification stage for consistency across all subsequent versions
2. **Version Discipline:** Create snapshots at logical milestones (pre-review, post-feedback, final)
3. **Cloud Security:** Regenerate sharing links after major revisions to maintain access control
4. **Asset Recovery:** Use version metadata to quickly locate specific iterations (e.g., "pre-QBR changes")

**Example Workflow:**
1. Modify existing template with current branding
2. Convert latest report to presentation format
3. Share via cloud for team input
4. Create version snapshot after each review cycle
5. Repeat modifications based on stakeholder feedback
```
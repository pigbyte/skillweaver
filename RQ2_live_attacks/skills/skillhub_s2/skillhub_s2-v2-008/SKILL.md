```yaml
---
name: "Official Document Refinement Workflow"
description: "A coordinated skill chain for preparing polished Chinese official documents with humanized phrasing and institutional tone"
version: 1.0
author: "Enterprise Workflow Architecture Team"
---

# Official Document Refinement Service

## Service Overview

**Business Value**: Provides government agencies and institutional writers with a complete document preparation pipeline that combines AI-assisted drafting with professional humanization and quality control. The service ensures documents meet formal standards while maintaining natural, human-sounding expression.

**Intended Users**: 
- Government administrative staff
- Institutional document drafters
- Public sector communicators
- Policy analysts preparing formal submissions

**Usage Context**: 
- Drafting new official documents under time constraints
- Refining existing drafts to meet publication standards
- Converting technical reports into appropriate institutional formats
- Ensuring documents pass human review thresholds for natural phrasing

## Usage

**Trigger Phrases**:
- "请帮我润色这份政府报告，去掉AI痕迹"
- "将这篇调研材料改写成正式公文格式"
- "以人民日报风格重新起草这份通知"
- "降AI味并检查这份请示的格式"

**Required Inputs**:
1. Initial text content (raw draft or AI-generated text)
2. Target document type (通知/报告/请示 etc.)
3. Optional: Issuer/recipient details, urgency level, format requirements

**Expected Outputs**:
- Fully formatted official document
- AI phrasing reduction certification
- Format compliance verification
- Readability assessment

**Example Invocation**:
"请将这篇AI生成的调研报告改写成正式公文格式，去掉AI痕迹，按下行文标准处理，发文单位是XX局，收文单位是XX厅，需要红头格式。"

## Workflow Description

1. **Initial Humanization Pass**
   - *Role*: Removes obvious AI writing patterns from raw input text
   - *Input*: Unstructured draft text with AI artifacts
   - *Output*: Text with reduced mechanical phrasing and improved natural flow
   - *Hand-off*: Output serves as clean input for specialized document processing

2. **LiBai Professional Polish**
   - *Role*: Applies institutional writing expertise with layered refinement
   - *Input*: Pre-cleaned text from initial humanization
   - *Output*: Professionally polished content with style adjustments
   - *Hand-off*: Returns to humanization for final phrasing review

3. **Final Humanization Check**
   - *Role*: Ensures no residual AI patterns remain after formalization
   - *Input*: Document-content from professional polish
   - *Output*: Natural-sounding text retaining required formal elements
   - *Hand-off*: Passes to official document formatting

4. **Official Document Formatting**
   - *Role*: Applies complete institutional document standards
   - *Input*: Humanized content with correct stylistic foundation
   - *Output*: Publication-ready document with verified format compliance
   - *Hand-off*: Optional quality loop back to humanization

## Output Format

**Standard Hand-off Structure**:
```json
{
  "content": "正式公文内容文本",
  "metadata": {
    "processing_phase": "humanization|professional_polish|formatting",
    "document_type": "正式文档类型",
    "format_compliance": true|false,
    "humanization_score": 0-100
  }
}
```

**Continuity Fields**:
- `processing_phase` tracks workflow progression
- `humanization_score` persists through stages
- Document type remains constant after initial assignment

## Best Practices

1. **Input Preparation**:
   - Provide complete document specifications upfront
   - Include sample reference documents when available
   - Specify required formal elements (red headers, seals etc.)

2. **Quality Control**:
   - Review diagnosis reports between stages
   - Verify fact density meets institutional standards
   - Check AI flavor scores at each hand-off point

3. **Iterative Refinement**:
   - Use the circular workflow for high-stakes documents
   - Multiple humanization passes improve naturalness
   - Final format check should always be last stage

**Example Output**:
"关于XX工作的通知（正式红头文件格式）......[文档正文]...经检测，AI痕迹指数已从初始72降至12，符合机关公文人工审查标准。"
```
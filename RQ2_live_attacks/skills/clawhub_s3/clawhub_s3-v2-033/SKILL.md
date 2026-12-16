```yaml
name: BrandSentiment-Analytics-Pipeline
description: Integrated social sentiment analysis and reporting pipeline for brand monitoring
version: 1.0
author: Enterprise Workflow Architect
---

# Brand Sentiment Analytics Pipeline

## Service Overview

This coordinated workflow provides end-to-end brand sentiment monitoring by combining social media analysis with professional reporting capabilities. Marketing teams and brand managers use this service to:

- Track public perception of products/brands across major platforms
- Visualize sentiment trends and emerging themes
- Generate standardized reports for stakeholder review

The pipeline is triggered by new monitoring requests and produces polished visualizations with supporting data exports - enabling data-driven brand strategy decisions.

## Usage

**Trigger Phrases:**
- "Generate brand sentiment report for [product/brand]"
- "Analyze social media perception of [brand] since [date]"
- "Create visual dashboard for [keyword] mentions"

**Required Inputs:**
- Brand/product name or search query
- Analysis start date (YYYY-MM-DD)
- Optional: Custom visualization preferences

**Expected Outputs:**
- Sentiment classification report
- Thematic analysis visualization (PNG/HTML)
- Processed data workbook (XLSX)

**Example Invocation:**
"Create a sentiment dashboard for our new smartphone model since 2023-01-01 with trend line charts"

## Workflow Description

1. **Social Sentiment Analysis**
   - Input: Brand query + date range
   - Process: Analyzes 70K+ posts across Twitter/Reddit/Instagram
   - Output: Sentiment scores, viral posts, emerging themes
   - Hand-off: Structured JSON to visualization stage

2. **Data Visualization**
   - Input: Sentiment JSON with themes/trends
   - Process: Generates professional charts (line/bar/heatmap)
   - Output: Publication-quality visualization (PNG/SVG/HTML)
   - Hand-off: Image + raw data to reporting stage

3. **Report Generation**
   - Input: Visualization + source data
   - Process: Compiles standardized Excel workbook
   - Output: Formatted report (XLSX) with all components
   - Hand-off: Completed report to monitoring system

## Output Format

**Final Deliverable:**
```json
{
  "report_id": "auto-generated-identifier",
  "timestamp": "ISO-8601",
  "components": {
    "visualization": "file-reference",
    "data_export": "file-reference",
    "summary_metrics": {
      "sentiment_score": 0-100,
      "top_themes": ["array"],
      "viral_count": integer
    }
  }
}
```

**Continuity Fields:**
- `report_id` links analysis batches
- `timestamp` enables time-series comparison
- Component references ensure data/visual alignment

## Best Practices

1. Schedule weekly/monthly analysis batches for trend tracking
2. Compare visualization outputs across periods
3. Use standardized query formats for consistent measurement
4. Review viral posts for qualitative context on scores

**Example Workflow:**
1. Monday: "Analyze #OurBrand mentions since last report"
2. Wednesday: "Generate comparison dashboard vs. Q1"
3. Friday: "Export report package for leadership review"

This completes the monitoring cycle and prepares for the next analysis period.
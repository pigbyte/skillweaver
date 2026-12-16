```yaml
name: Market Intelligence Workflow
description: Integrated financial analysis service combining asset screening, macroeconomic research, dashboard generation, and social sentiment tracking
version: 1.0.0
author: Enterprise Workflow Team
```

# Market Intelligence Workflow

## Service Overview

This workflow provides institutional investors and research analysts with a comprehensive market intelligence service that combines quantitative asset screening with macroeconomic context and qualitative social sentiment analysis. The service delivers:

1. Cross-asset screening across global markets
2. Relevant macroeconomic indicator analysis
3. Automated Excel dashboard generation
4. Brand/product sentiment tracking

Intended for investment teams, research departments, and strategy groups who need to systematically monitor market conditions while maintaining audit-ready analysis documentation.

## Usage

**Trigger Phrases:**
- "Run a complete market analysis for [sector/region/asset class]"
- "Update the weekly investment dashboard with current market conditions"
- "Perform full due diligence on [market segment] including macro context and sentiment"

**Required Inputs:**
- Initial asset screening parameters (asset type, screening criteria)
- Macroeconomic query (specific indicators to analyze)
- Dashboard configuration (weekly period definition, KPI requirements)
- Social media monitoring keywords

**Expected Outputs:**
- Refreshable Excel dashboard with Power Query integration
- Documented asset screening results
- Time-series macroeconomic data
- Brand sentiment analysis report

**Example Invocation:**
"Analyze Chinese EV stocks with P/E < 20, compare with relevant macro indicators, and incorporate social sentiment into next week's dashboard update."

## Workflow Description

### Stage 1: Asset Screening (mx-stocks-screener)
- **Input:** Natural language asset screening query and asset type selection
- **Process:** Screens A-shares, ETFs, bonds, HK/US stocks using technical, fundamental, and sentiment indicators
- **Output:** CSV of qualified assets with metadata and row count
- **Hand-off:** Selected assets passed to macroeconomic analysis with screening timestamp

### Stage 2: Macro Context (mx-macro-data)
- **Input:** Asset screening results and macroeconomic query
- **Process:** Retrieves relevant economic indicators matching screened assets' sectors/regions
- **Output:** Time-series macroeconomic data files with descriptions
- **Hand-off:** Combined asset and macro data prepared for dashboard integration

### Stage 3: Dashboard Generation (excel-weekly-dashboard)
- **Input:** Asset screening results and macroeconomic data files
- **Process:** Designs refreshable Excel workbook with Power Query integration
- **Output:** Structured dashboard with validation rules and refresh documentation
- **Hand-off:** Dashboard specification with embedded data connections

### Stage 4: Sentiment Analysis (social-sentiment)
- **Input:** Dashboard specification and asset names/keywords
- **Process:** Analyzes social media sentiment for screened assets
- **Output:** Sentiment classification and viral post analysis
- **Hand-off:** Completed analysis ready for next screening cycle or dashboard update

## Output Format

**Continuity Fields:**
- `analysis_timestamp`: ISO 8601 timestamp of initial screening
- `dashboard_version`: Incremental version number for tracking updates
- `asset_basket_id`: Unique identifier for screened asset group

**Payload Structure:**
```json
{
  "assets": "path/to/screened_assets.csv",
  "macro_context": "path/to/macro_data.zip",
  "dashboard_spec": "path/to/workbook_spec.md",
  "sentiment_report": {
    "score": 72,
    "trending_themes": ["battery_technology", "export_tariffs"],
    "continuation_flag": "next_screening_date"
  }
}
```

## Examples & Best Practices

**Weekly Analysis Routine:**
1. Monday: Run initial asset screening
2. Tuesday: Augment with macroeconomic indicators
3. Wednesday: Generate dashboard draft
4. Thursday: Incorporate social sentiment
5. Friday: Finalize and distribute dashboard

**Configuration Tips:**
- Maintain consistent weekly period definitions
- Store dashboard specs in version control
- Use screening timestamps to align macro data periods
- Flag unusual sentiment shifts for immediate review

**Error Handling:**
- Failed asset screens trigger macro analysis pause
- Dashboard validation errors halt sentiment analysis
- Continuation flags ensure workflow resumption points
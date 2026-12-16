```yaml
---
name: "Global Asset Research Workflow"
description: "Integrated workflow for screening, analyzing, and processing global investment assets"
version: "1.0.0"
author: "Enterprise Workflow Architect"
---

# Global Asset Research Workflow

## Service Overview

This coordinated workflow provides financial analysts and portfolio managers with an end-to-end solution for asset research, from initial screening through advanced analysis and data processing. The service combines market screening capabilities with interactive dashboard generation, financial modeling, and SQL-based data analysis.

**Business Value:**
- Accelerates investment research cycles by combining multiple analytical steps
- Enables cross-market asset comparison with standardized outputs
- Provides audit-ready documentation of research methodology

**Intended Users:**
- Equity research analysts
- Portfolio managers
- Quantitative investment teams
- Risk management professionals

**Usage Context:**
- Morning market scanning routines
- Portfolio rebalancing research
- Investment committee preparation
- Strategy backtesting workflows

## Usage

**Trigger Phrases:**
- "Research undervalued technology stocks in US markets"
- "Analyze high dividend ETFs with low volatility"
- "Screen Chinese A-shares with strong fundamentals and create valuation models"

**Required Inputs:**
- Asset class specification (A股/港股/美股/基金/etc.)
- Screening criteria (technical/fundamental/sentiment factors)
- Analysis depth requirements (basic screening/full valuation models)

**Expected Outputs:**
- Filtered asset lists (CSV)
- Interactive research dashboards (HTML)
- Financial analysis reports (PDF/Excel)
- Processed datasets (Parquet/JSON)

**Example Invocations:**
1. "Screen US tech stocks with P/E < 20 and positive earnings growth, then build DCF models for the top 10 candidates"
2. "Find Chinese healthcare sector stocks with RSI < 30 and analyze their balance sheet strength"
3. "Identify high-yield Asian REITs and compare their leverage ratios"

## Workflow Description

### Stage 1: Asset Screening (mx-stocks-screener)
**Role:** Filters global investment assets based on multidimensional criteria  
**Inputs:** 
- Natural language query specifying screening parameters
- Asset class selection (e.g., A股, 港股, 美股)
- Optional output directory for results  
**Outputs:**
- CSV file of matching assets
- Data description document
- Record count validation  
**Hand-off:** Screening results packaged for dashboard visualization

*Rationale: The standardized CSV output maintains all screening metadata while providing a clean interface for dashboard construction.*

### Stage 2: Dashboard Generation (dashboard-web-app-cellcog)
**Role:** Creates interactive visualization of screening results  
**Inputs:**
- Screener output CSV
- Visualization requirements (as natural language prompt)
- Task tracking label  
**Outputs:**
- HTML dashboard with filtering capabilities
- Summary statistics visualization  
**Hand-off:** Dashboard reference with embedded analysis capabilities

*Rationale: The dashboard serves as both an analytical tool and documentation of the screening methodology before deeper analysis.*

### Stage 3: Financial Analysis (stock-analysis-cellcog)
**Role:** Performs detailed valuation and fundamental analysis  
**Inputs:**
- Screened asset list
- Analysis type specification (DCF/comparables/etc.)
- Output format requirements  
**Outputs:**
- Interactive valuation models
- PDF research reports
- Excel financial models  
**Hand-off:** Analysis artifacts ready for data processing

*Rationale: The analysis outputs provide the quantitative foundation for portfolio decisions while maintaining traceability to original screening criteria.*

### Stage 4: Data Processing (duckdb-en)
**Role:** Performs SQL-based data transformation and format conversion  
**Inputs:**
- Analysis output files
- Processing requirements (SQL queries/conversion specs)  
**Outputs:**
- Standardized datasets (Parquet/JSON)
- Query results for strategy testing
- Schema documentation  
**Hand-off:** Processed data ready for new screening cycles or portfolio systems

*Rationale: Data processing closes the loop by preparing analysis outputs for operational use or subsequent research iterations.*

## Output Format

**Workflow Payload Structure:**
```json
{
  "research_cycle_id": "uuid-generated-identifier",
  "screening_parameters": {
    "asset_class": "string",
    "criteria": "string",
    "timestamp": "ISO-8601"
  },
  "artifacts": {
    "screened_assets": "path/to/csv",
    "dashboard": "url-or-reference",
    "analysis_report": "path/to/pdf",
    "processed_data": "path/to/output"
  },
  "continuity": {
    "next_screening_parameters": "object",
    "pending_analysis": "string"
  }
}
```

**Continuity Fields:**
- `research_cycle_id`: Correlates all workflow stages
- `timestamp`: Documents analysis timing
- `next_screening_parameters`: Preserves modified criteria for follow-up

## Examples & Best Practices

**Typical Workflow:**
1. Screen for undervalued consumer staples stocks
2. Visualize valuation metrics distribution
3. Build comparable company analysis models
4. Export valuation data to portfolio system

**Optimization Tips:**
- Chain related screening criteria (e.g., "Follow up yesterday's tech screen with profitability analysis")
- Use dashboard filters to subset analysis scope
- Schedule processing jobs during off-hours for large datasets

**Quality Checks:**
- Verify screening CSV row counts match expectations
- Validate dashboard interactive elements
- Spot-check analysis model inputs against source data
```
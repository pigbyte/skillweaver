```yaml
name: Financial Data Analysis Pipeline
description: Integrated workflow for macroeconomic and investment data processing, analysis, and reporting
version: 1.0.0
author: Enterprise Workflow Architect
```

## Service Overview

This coordinated service provides end-to-end financial data processing for research analysts, portfolio managers, and market strategists. The workflow combines raw data processing, macroeconomic indicator retrieval, SQL-based analysis, and investment screening into one continuous business service. Users benefit from automated data transformation between specialized financial analysis stages without manual file handling.

### Business Value
- Eliminates manual data hand-offs between financial analysis tools
- Maintains data lineage from raw processing through investment decision support
- Standardizes outputs for compliance-ready research documentation

### Intended Users
- Financial research teams
- Quantitative analysts
- Portfolio construction specialists
- Market risk analysts

### Usage Context
- Daily market data processing routines
- Portfolio rebalancing preparation
- Macroeconomic indicator monitoring
- Cross-asset strategy development

## Usage

**Trigger Phrases:**
- "Process this market data file and screen for momentum stocks"
- "Analyze these economic indicators and identify correlated assets"
- "Prepare this investment dataset for our quarterly review"

**Required Inputs:**
1. Initial data file (CSV/TSV/JSON)
2. East Money API credentials (environment variable)
3. Processing instructions (natural language or SQL)

**Expected Outputs:**
- Processed datasets in standardized formats
- Screening results with full metadata
- Analysis-ready SQL exports

**Example Invocations:**
1. "Take this client holdings file, join it with macroeconomic indicators, and screen for rebalancing candidates"
2. "Process these trade records through our standard analysis pipeline and flag outlier transactions"

## Workflow Description

### Stage 1: Data Preparation (csv-pipeline)
- **Role:** Standardizes incoming financial data for downstream analysis
- **Inputs:** Raw data file + processing instructions
- **Outputs:** Cleaned dataset + summary statistics
- **Hand-off:** Processed file moves to macroeconomic analysis

*The cleaned output provides structured input for macroeconomic queries, ensuring consistent field formatting and complete records.*

### Stage 2: Macroeconomic Context (mx-macro-data)
- **Role:** Enhances datasets with relevant economic indicators
- **Inputs:** Natural language query for economic metrics
- **Outputs:** Time-series economic data + metadata
- **Hand-off:** Combined dataset moves to SQL analysis

*The economic context enables richer correlation analysis and strategy backtesting in subsequent stages.*

### Stage 3: Analytical Processing (sql-toolkit)
- **Role:** Performs quantitative analysis on enriched datasets
- **Inputs:** SQL queries or schema operations
- **Outputs:** Analysis results + optimized exports
- **Hand-off:** Screener-ready dataset with analysis tags

*The SQL-processed data contains derived metrics and flags for efficient screening operations.*

### Stage 4: Investment Screening (mx-stocks-screener)
- **Role:** Identifies actionable investment candidates
- **Inputs:** Screening criteria + asset class focus
- **Outputs:** Qualified securities + selection rationale
- **Hand-off:** Final report returns to data pipeline

*The screened results provide the basis for new data processing requests, completing the analysis cycle.*

## Output Format

All stages maintain consistent hand-off structure:
```json
{
  "data_file": "path/to/processed.csv",
  "metadata_file": "path/to/description.txt",
  "analysis_timestamp": "ISO8601",
  "processing_chain": ["stage1", "stage2", "stage3", "stage4"]
}
```

**Continuity Fields:**
- `analysis_timestamp` for version control
- `processing_chain` for audit trails

## Examples & Best Practices

**Typical Workflow:**
1. Start with transaction records (CSV)
2. Augment with relevant economic indicators
3. Calculate portfolio analytics in SQL
4. Screen for rebalancing opportunities
5. Return optimized candidate list

**Data Quality Practices:**
- Verify economic indicator frequencies match investment horizons
- Maintain consistent date formats across stages
- Document all screening criteria in metadata

**Error Recovery:**
- Restart from any stage using persisted files
- Validate hand-offs with metadata checks
- Archive complete analysis chains for audit
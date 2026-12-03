# Manufacturing Production Data Analysis

A beginner-friendly data analytics project that analyzes **synthetic** manufacturing production data using Python, Pandas and Matplotlib.

> **Disclaimer:** The dataset is entirely synthetic (computer-generated). It is NOT actual data from Skyworks Semiconductor or any other company. Product names are generic examples used only for practice.

## Objective
Understand production output, quality pass/fail performance, product performance, machine-level failures, shift-wise output and production trends.

## Technologies
Python | Pandas | Matplotlib | CSV | VS Code

## Project Structure
```
Manufacturing_Production_Analysis/
    data/production_data.csv          <- 300 synthetic records
    analysis/production_analysis.py   <- full analysis script
    visualizations/                   <- charts are saved here
    README.md
    requirements.txt
```

## Dataset Columns
| Column | Description |
|---|---|
| Date | Production date (Jan 2025, 30 days) |
| Product | Product type (5 products) |
| Machine | Machine ID (M-101 to M-105) |
| Shift | Morning / Afternoon / Night |
| Units_Produced | Total units made (always > 0) |
| Units_Passed | Units that passed quality check |
| Units_Failed | Units that failed (Passed + Failed = Produced) |

## What the Script Does
1. Loads the CSV and inspects it (shape, types, missing values, duplicates, statistics)
2. Cleans the data (date conversion, duplicates, missing values, extra spaces)
3. Validates the data (Produced > 0, Passed + Failed = Produced)
4. Calculates total produced, passed, failed, pass % and failure %
5. Analyzes production by product, machine failures, shift output and daily trend
6. Saves 4 charts to the `visualizations/` folder

## Key Results (from the synthetic data)
- Total produced: **146,001** | Passed: **138,347** | Failed: **7,654**
- Quality pass rate: **94.76%** | Failure rate: **5.24%**
- Highest-volume product: **Power Amplifier**; highest failure rate: **Front-End Module (8.18%)**
- Machine with highest failure rate: **M-105 (7.20%)**
- **Night shift** has the highest failure rate (6.56%); Morning shift produces the most units

## Charts
- `production_by_product.png`
- `failures_by_machine.png`
- `daily_production_trend.png`
- `production_by_shift.png`

## How to Run (Windows PowerShell, inside VS Code)
```powershell
cd Manufacturing_Production_Analysis
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python analysis\production_analysis.py
```
If activation is blocked, run once: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`

## Possible Future Improvements
- Add a monthly summary and a failure-rate-by-product chart
- Add more months of data
- Export summary tables to Excel

## Skills Demonstrated
Data loading, inspection, cleaning, validation, groupby aggregation, KPI calculation, data visualization, documentation.

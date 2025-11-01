# Project 2: Online Retail Weekly Revenue Forecasting

## Overview

This project analyzes and forecasts weekly revenue for an e-commerce online retail business using the UCI Online Retail dataset. It performs transaction cleaning, temporal aggregation, and applies time-series forecasting models.

## Data Sources

- **Primary data**: `./data/OnlineRetail.xlsx` (locally stored in this project folder)
- **Backup source**: UCI Online Retail dataset (automatic download if needed)
- **Resource reference**: `../resources/OnlineRetail_TimeSeries/`

## Key Files

- `online_retail_analysis.ipynb` — Full Jupyter Notebook with data cleaning, EDA, and forecasting
- `online_retail_analysis.py` — Executable Python script (our implementation)
- `data/OnlineRetail.xlsx` — Local copy of the transaction data

## Outputs

All outputs are saved to `../outputs/`:
- `sample_online_weekly.csv` — Aggregated weekly revenue time-series
- `online_retail_forecast.png` — Visualization of historical data and forecast

## Quick Start

### Run via Jupyter Notebook
```bash
jupyter notebook online_retail_analysis.ipynb
```

### Run via Python Script
```bash
cd ../..
python project_2_online_retail/online_retail_analysis.py
```

## Key Methodology

1. **Data Cleaning**: Handle missing values, remove returns, parse transaction dates
2. **Temporal Aggregation**: Group transactions into weekly revenue totals
3. **Outlier Detection**: Identify and handle unusual transaction patterns
4. **Time-Series Forecasting**: Fit Prophet or SARIMAX models to weekly data
5. **Validation**: Evaluate forecast accuracy on holdout period

## Dependencies

- pandas, numpy
- matplotlib
- openpyxl (for Excel file reading)
- statsmodels, prophet (optional for advanced models)

## Output Description

- **sample_online_weekly.csv**: Contains columns `ds` (week start date) and `y` (weekly revenue)
- **online_retail_forecast.png**: Visualization showing historical weekly trend and forecast

## Data Handling Notes

- If `OnlineRetail.xlsx` is missing, the script attempts automatic download from UCI
- If download fails, the script can synthesize demo data from Project 1 output
- The data may be large; parsing may take several seconds on first run
- Script is robust to network failures and gracefully falls back to demo mode

## Notes

- This project is **independent** and can be run without Project 1
- Transactions are filtered to positive quantities and invoice amounts
- Weekly aggregation aligns to ISO week boundaries for consistency
- The holdout period for validation is the last 4 weeks of data

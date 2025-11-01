# Project 1: Rossmann Store Sales Forecasting

## Overview

This project analyzes and forecasts daily sales for Rossmann pharmacy stores using time-series methods (Prophet/SARIMAX). It serves as the foundational dataset for Project 3 (Google Trends correlation analysis).

## Data Sources

- **Training data**: `../resources/time-series-prophet/train.csv` (historical sales records)
- **Store metadata**: `../resources/time-series-prophet/store.csv` (store features)
- **Test data**: `../resources/time-series-prophet/test.csv` (for validation)

## Key Files

- `rossmann_analysis.ipynb` — Full Jupyter Notebook with EDA, modeling, and visualizations
- `rossmann_analysis.py` — Executable Python script (our implementation)

## Outputs

All outputs are saved to `../outputs/`:
- `sample_daily_sales.csv` — Aggregated daily sales across all stores
- `rossmann_forecast.png` — Time-series forecast visualization

## Quick Start

### Run via Jupyter Notebook
```bash
jupyter notebook rossmann_analysis.ipynb
```

### Run via Python Script
```bash
cd ../..
python project_1_rossmann/rossmann_analysis.py
```

## Key Methodology

1. **Data Aggregation**: Aggregate transaction-level sales to daily totals
2. **Time-Series Modeling**: Fit Prophet or SARIMAX models to historical data
3. **Forecasting**: Generate 30-day forecast with confidence intervals
4. **Validation**: Evaluate model performance using holdout set (last 30 days)

## Dependencies

- pandas, numpy
- matplotlib
- statsmodels, prophet (optional for advanced models)

## Output Description

- **sample_daily_sales.csv**: Contains columns `ds` (date) and `y` (total sales), used as input for Project 3
- **rossmann_forecast.png**: Visualization showing historical trend and forecast with confidence bands

## Notes

- This project must be run **first** as Project 3 depends on its output
- If Prophet is not installed, the script automatically falls back to SARIMAX
- Forecast accuracy is evaluated on a simple holdout set (last 30 days of training data)

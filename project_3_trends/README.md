# Project 3: Google Trends and Sales Correlation Analysis

## Overview

This project investigates the correlation between Google Trends search interest and retail sales volume. It assesses whether search trends can serve as a predictive signal for future sales and applies multivariate time-series modeling.

## Data Sources

- **Sales data**: From Project 1 (`../outputs/sample_daily_sales.csv`) — aggregated Rossmann store sales
- **Trends data**: Google Trends search interest or synthesized demo data
- **Resource reference**: `../resources/GT_retail_trends_shallow/` (example notebooks and templates)

## Key Files

- `trends_analysis.ipynb` — Full Jupyter Notebook with correlation analysis, regression models, and visualizations
- `trends_analysis.py` — Unified multi-mode Python script (our implementation)

## Outputs

All outputs are saved to `../outputs/`:
- `combined_sales_trend_air_fryer.csv` — Merged daily sales and trends data
- `trends_sales_correlation.png` — Scatter plot with regression line
- `trends_regression_forecast.png` — Time-series forecast comparison
- `trends_correlation_summary.csv` — Correlation statistics table

## Quick Start

### Run via Jupyter Notebook
```bash
jupyter notebook trends_analysis.ipynb
```

### Run via Python Script (Three Execution Modes)

The script supports three modes depending on your environment and data availability:

#### Mode 1: Simple (Minimal Dependencies)
```bash
cd ../..
python project_3_trends/trends_analysis.py --mode simple
```
- **Features**: No external APIs, lowest dependency footprint
- **Dependencies**: pandas, numpy only
- **Output**: Merged CSV + Pearson correlation coefficient + simple linear regression
- **Use case**: Quick demo, offline environments, minimal setup

#### Mode 2: Offline (Complete Modeling, No Internet Required) ★ Default
```bash
cd ../..
python project_3_trends/trends_analysis.py --mode offline
```
or simply:
```bash
python project_3_trends/trends_analysis.py
```
- **Features**: Full SARIMAX modeling with synthesized trends data
- **Dependencies**: pandas, numpy, statsmodels, scipy, matplotlib
- **Output**: Merged CSV + SARIMAX forecast evaluation (MAE/RMSE)
- **Use case**: Complete analysis, offline environments, reproducible experiments

#### Mode 3: Online (Real Google Trends Data)
```bash
cd ../..
python project_3_trends/trends_analysis.py --mode online
```
- **Features**: Real-time Google Trends API integration
- **Dependencies**: pandas, numpy, statsmodels, scipy, matplotlib, pytrends
- **Output**: Merged CSV + SARIMAX with real trend data
- **Use case**: Production analysis, live trend monitoring, real data demonstration
- **Note**: Falls back to offline mode if API calls fail

## Key Methodology

1. **Trend-Sales Alignment**: Merge Google Trends interest with daily sales volume
2. **Correlation Analysis**: Compute Pearson and Spearman correlations
3. **Lag Analysis**: Test different lag windows (1-4 weeks) to capture lead-lag effects
4. **Regression Modeling**: Fit linear regression with trends as predictors
5. **Time-Series Forecasting**: Integrate trends as exogenous variables in SARIMAX
6. **Model Evaluation**: Assess forecast accuracy using MAE/RMSE metrics

## Dependencies

### Minimal Setup (Simple mode)
```bash
pip install pandas numpy
```

### Standard Setup (Offline mode — Recommended)
```bash
pip install pandas numpy scipy scikit-learn statsmodels matplotlib
```

### Full Setup (Online mode)
```bash
pip install pandas numpy scipy scikit-learn statsmodels matplotlib pytrends
```

## Usage Examples

### Quick Correlation Check (Simple Mode)
```bash
python project_3_trends/trends_analysis.py --mode simple --keyword "smart home"
```

### Complete Analysis with SARIMAX (Offline Mode — Recommended)
```bash
python project_3_trends/trends_analysis.py --mode offline
```

### Real Google Trends Data (Online Mode)
```bash
python project_3_trends/trends_analysis.py --mode online --keyword "air fryer"
```

## Key Insights

1. **Moderate Correlation**: Single-keyword search trends typically explain 10-30% of sales variance (weak to moderate)
2. **Lead-Lag Effect**: Search interest may **lead** sales by 1-3 weeks (users search before purchase)
3. **Multi-Keyword Advantage**: Combining related keywords (e.g., "sale", "discount", "new product") significantly improves predictive power
4. **ARIMA Integration**: Using trends as exogenous variables in SARIMAX/Prophet can improve short-term forecast accuracy

## Troubleshooting

| Issue | Solution |
|-------|----------|
| `FileNotFoundError: sample_daily_sales.csv not found` | Run `python project_1_rossmann/rossmann_analysis.py` first |
| `ModuleNotFoundError: statsmodels` | Install: `pip install statsmodels` |
| `ModuleNotFoundError: pytrends` | Only needed for `--mode online`; install: `pip install pytrends` |
| Google Trends API timeout | Network issue; use `--mode offline` with synthetic data |

## Next Steps / Future Enhancements

1. **Lag Optimization**: Test lags 1-8 weeks, identify optimal correlation windows
2. **Multi-Keyword Aggregation**: Combine related keywords (promotions, sales, discounts) as composite signal
3. **Non-Linear Modeling**: Explore Random Forest / XGBoost for trend-sales relationships
4. **Real-Time Monitoring**: Build automated pipeline for daily trend fetching and sales forecasting

## Dependencies on Other Projects

- **Requires Project 1**: This project depends on `sample_daily_sales.csv` from Project 1
- **Independent from Project 2**: Project 2 (Online Retail) is not required

## Related Documentation

- **Project 1**: Rossmann Sales Forecasting (`../project_1_rossmann/`)
- **Project 2**: Online Retail Revenue Forecasting (`../project_2_online_retail/`)
- **Complete Report**: See `../FINAL_REPORT.md` (English) or `../FINAL_REPORT_CN.md` (中文)

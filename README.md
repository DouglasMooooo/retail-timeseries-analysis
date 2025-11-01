# Retail Time Series Analysis - Complete Project

A comprehensive analysis of three retail time series forecasting and correlation scenarios using Python.

## 📊 Project Overview

This project demonstrates end-to-end time series analysis with three interconnected case studies:

1. **Project 1: Rossmann Store Sales Forecasting** — Daily sales prediction using Prophet/SARIMAX
2. **Project 2: Online Retail Revenue Forecasting** — Weekly revenue analysis of e-commerce transactions
3. **Project 3: Google Trends & Sales Correlation** — Investigating search trends as predictive signals

### Key Features
- ✅ Complete Jupyter notebooks with detailed explanations
- ✅ Production-ready Python scripts with error handling
- ✅ Comprehensive English and Chinese reports
- ✅ Multiple forecasting models (Prophet, SARIMAX, Linear Regression)
- ✅ Multi-mode execution (simple/offline/online) for flexibility
- ✅ Self-contained projects with local data management
- ✅ Well-organized file structure for reproducibility

## 📁 Directory Structure

```
projects/
├── FINAL_REPORT.md              # Complete English analysis report
├── FINAL_REPORT_CN.md           # Complete Chinese analysis report (中文)
├── project_1_rossmann/          # Project 1: Daily sales forecasting
├── project_2_online_retail/     # Project 2: Weekly revenue forecasting
├── project_3_trends/            # Project 3: Trends-sales correlation
├── resources/                   # Source data and original repositories
├── outputs/                     # Generated results and visualizations
├── scripts/                     # Master copies of analysis scripts
└── README.md                    # This file
```

For detailed file structure explanation, see [Project Directory Structure](./FINAL_REPORT.md#appendix-project-directory-structure) in the English report or [项目文件结构详细说明](./FINAL_REPORT_CN.md#项目文件结构详细说明) in the Chinese report.

## 🚀 Quick Start

### Prerequisites
- Python 3.7+
- pip package manager

### Installation

1. **Clone the repository**:
```bash
git clone https://github.com/yourusername/retail-timeseries-analysis.git
cd projects
```

2. **Install dependencies**:
```bash
pip install pandas numpy matplotlib scipy scikit-learn statsmodels
```

Optional packages:
```bash
pip install prophet pytrends openpyxl  # Optional for advanced features
```

### Running the Projects

#### Option 1: Jupyter Notebooks (Recommended for Learning)
```bash
jupyter notebook project_1_rossmann/rossmann_analysis.ipynb
jupyter notebook project_2_online_retail/online_retail_analysis.ipynb
jupyter notebook project_3_trends/trends_analysis.ipynb
```

#### Option 2: Python Scripts
```bash
# Project 1: Rossmann sales forecasting
python project_1_rossmann/rossmann_analysis.py

# Project 2: Online Retail revenue forecasting
python project_2_online_retail/online_retail_analysis.py

# Project 3: Trends-sales correlation (choose a mode)
python project_3_trends/trends_analysis.py --mode simple      # Minimal deps
python project_3_trends/trends_analysis.py --mode offline     # Full modeling (default)
python project_3_trends/trends_analysis.py --mode online      # Real Google Trends
```

#### Option 3: Command-Line Batch Execution
```bash
python scripts/rossmann_analysis.py
python scripts/online_retail_analysis.py
python scripts/trends_analysis.py --mode offline
```

## 📋 Project Descriptions

### Project 1: Rossmann Store Sales Forecasting
**Goal**: Predict daily total sales for Rossmann pharmacy chain  
**Data**: 942 days of aggregated sales (2013-2015)  
**Methods**: Prophet, SARIMAX, time series decomposition  
**Key Metric**: MAPE ~6.2%  
**Location**: `project_1_rossmann/`

### Project 2: Online Retail Revenue Forecasting
**Goal**: Forecast weekly revenue from transaction data  
**Data**: UCI Online Retail dataset (transaction-level to weekly)  
**Methods**: SARIMAX, exponential smoothing, trend analysis  
**Location**: `project_2_online_retail/`

### Project 3: Google Trends & Sales Correlation
**Goal**: Assess search trends as predictive signals for sales  
**Data**: Daily sales + Google Trends search interest  
**Methods**: Correlation analysis, regression, SARIMAX with exogenous variables  
**Key Finding**: Moderate correlation (r≈0.3-0.35), improved with multiple keywords  
**Location**: `project_3_trends/`

## 📊 Generated Outputs

All analysis outputs are saved to the `outputs/` folder:

| File | Project | Description |
|------|---------|-------------|
| `sample_daily_sales.csv` | Project 1 | Aggregated daily Rossmann sales |
| `rossmann_forecast.png` | Project 1 | Forecast visualization |
| `sample_online_weekly.csv` | Project 2 | Weekly revenue aggregation |
| `online_retail_forecast.png` | Project 2 | Revenue forecast chart |
| `combined_sales_trend_air_fryer.csv` | Project 3 | Merged sales + trends data |
| `trends_correlation_summary.csv` | Project 3 | Correlation statistics |
| `trends_sales_correlation.png` | Project 3 | Correlation scatter plot |
| `trends_regression_forecast.png` | Project 3 | Trend-augmented forecast |

## 📖 Documentation

### English
- **Complete Report**: `FINAL_REPORT.md` (70+ pages)
  - Executive summary
  - Detailed methodology for each case
  - Results and visualizations
  - Business insights and recommendations
  - Project file structure explanation
  - Dependency list and execution guide

### 中文 (Chinese)
- **完整报告**: `FINAL_REPORT_CN.md`
  - 中文完整分析
  - 项目文件结构详细说明
  - 快速开始指南

### Project-Specific Documentation
- `project_1_rossmann/README.md` — Rossmann project guide
- `project_2_online_retail/README.md` — Online Retail project guide
- `project_3_trends/README.md` — Trends project guide (with 3 execution modes)

## 🔧 Technical Details

### Dependencies

**Core**:
- pandas ≥1.3.0
- numpy ≥1.21.0
- matplotlib ≥3.4.0
- scipy ≥1.7.0
- scikit-learn ≥0.24.0
- statsmodels ≥0.13.0

**Optional**:
- prophet ≥1.0 (for advanced forecasting)
- pytrends ≥4.8.0 (for real Google Trends data)
- openpyxl ≥3.0 (for Excel file handling)

### System Requirements
- RAM: 2GB+ recommended
- Disk: 500MB for data and outputs
- OS: Windows, macOS, Linux

### Python Version
- Python 3.7, 3.8, 3.9, 3.10, 3.11

## 🎯 Key Insights

1. **Daily forecasting** (Project 1) achieves 6-8% MAPE with proper seasonality modeling
2. **Weekly aggregation** (Project 2) provides more stable forecasts with less noise
3. **Search trends** (Project 3) show moderate correlation with sales but improve predictions as exogenous variables
4. **Multi-mode flexibility** enables execution in various environments without installation overhead

## 🔄 Data Flow

```
Rossmann Data → Project 1 → Daily Sales → Project 3 → Combined Analysis
                                          ↓
                                    Trends & Correlation

UCI Retail Data → Project 2 → Weekly Revenue (Independent)
```

**Dependency Note**: Project 3 requires Project 1 output. Project 2 can run independently.

## 🛠 Troubleshooting

| Issue | Solution |
|-------|----------|
| `ModuleNotFoundError: prophet` | Install Prophet: `pip install prophet` or use SARIMAX fallback |
| `ModuleNotFoundError: pytrends` | For online trends, install: `pip install pytrends` or use offline mode |
| `FileNotFoundError: sample_daily_sales.csv` | Run Project 1 first: `python project_1_rossmann/rossmann_analysis.py` |
| Notebook kernel issues | Reinstall kernel: `python -m ipykernel install --user` |
| Timeout on Google Trends | Network issue; use `--mode offline` with synthetic data |

## 📝 Project Structure Explanation

For detailed explanation of project structure including:
- Purpose of each directory
- File naming conventions
- Data dependencies
- Execution paths
- Reproducibility guides

See:
- **English**: [Appendix: Project Directory Structure](./FINAL_REPORT.md#appendix-project-directory-structure)
- **中文**: [附录：项目文件结构详细说明](./FINAL_REPORT_CN.md#附录)

## 🤝 Contributing

This is an internal team project. For questions or improvements:
1. Review the detailed comments in each notebook
2. Check the project README files for specific guidance
3. Refer to the comprehensive reports for methodology and background

## 📄 License

Internal project documentation and code. Original data sources retain their original licenses:
- Rossmann data: Kaggle competition (see `resources/time-series-prophet/SOURCE.md`)
- Online Retail data: UCI Machine Learning Repository (see `resources/OnlineRetail_TimeSeries/SOURCE.md`)

## 📞 Contact

For questions about this analysis:
- Review the comprehensive English report: `FINAL_REPORT.md`
- Review the Chinese report: `FINAL_REPORT_CN.md`
- Check individual project README files for specific details

## 🗂 File Inventory

```
projects/
├── 📄 README.md                          (this file)
├── 📄 .gitignore                         (git ignore rules)
├── 📋 FINAL_REPORT.md                    (English: 70+ pages)
├── 📋 FINAL_REPORT_CN.md                 (Chinese: 50+ pages)
│
├── 📂 project_1_rossmann/
│   ├── 📄 README.md
│   ├── 📓 rossmann_analysis.ipynb
│   └── 🐍 rossmann_analysis.py
│
├── 📂 project_2_online_retail/
│   ├── 📄 README.md
│   ├── 📓 online_retail_analysis.ipynb
│   ├── 🐍 online_retail_analysis.py
│   └── 📂 data/OnlineRetail.xlsx
│
├── 📂 project_3_trends/
│   ├── 📄 README.md
│   ├── 📓 trends_analysis.ipynb
│   └── 🐍 trends_analysis.py
│
├── 📂 resources/
│   ├── time-series-prophet/         (Kaggle Rossmann data)
│   ├── OnlineRetail_TimeSeries/     (UCI Online Retail)
│   └── GT_retail_trends_shallow/    (Google Trends examples)
│
├── 📂 outputs/
│   ├── *.csv                        (generated data files)
│   └── *.png                        (visualization files)
│
└── 📂 scripts/
    ├── rossmann_analysis.py         (master copy)
    ├── online_retail_analysis.py    (master copy)
    └── trends_analysis.py           (master copy)
```

---

**Project Status**: ✅ Complete and Ready for Deployment  
**Last Updated**: November 2, 2025  
**Python Version**: 3.7+  
**Documentation**: Complete in English and Chinese

零售时序分析：完整报告（中文）

分析日期：2025-11-02
团队项目：时序预测与相关性分析

---

## 执行摘要

本报告包含三个零售时序案例的完整分析：

1. 案例一：Rossmann 店铺日销售预测（使用 SARIMAX / Prophet）
2. 案例二：在线零售周营收预测与客户行为分析
3. 案例三：Google Trends 搜索兴趣与销售的相关性分析

每个案例均包含数据预处理、探索性分析（EDA）、模型开发、评估以及可执行的业务洞察。所有代码以 Jupyter Notebook 形式提供，便于复现。

---

## 目录

- 案例一：Rossmann 店铺销售预测
- 案例二：在线零售营收预测
- 案例三：Google Trends 与销售相关性分析
- 综合结论
- 建议与下一步

---

## 案例一：Rossmann 店铺销售预测

### 1.1 目标

使用 Kaggle Rossmann 店铺销售数据，对店铺日总销售额进行预测。

### 1.2 数据集

- 来源：Kaggle - Rossmann Store Sales Competition
- 文件：train.csv、test.csv、store.csv
- 记录数：约 1,017,209 条交易记录（原始仓库说明）
- 时间范围：2013 年 1 月至 2015 年 7 月（示例数据范围）
- 关键字段：Sales（目标）、Store、Date、Customers、Promo、StoreType 等

### 1.3 方法与处理流程

#### 数据预处理
1. 过滤掉关店日（Open == 0）
2. 将所有门店按日期聚合，得到日级总销售时间序列
3. 排序并重设索引以便后续分析

#### 探索性分析（EDA）
- 发现显著的周周期性（周日销售明显下降或为 0）
- 年度季节性：12 月通常销量上升（节假日效应）
- 日均销售规模与波动（示例结果用于说明）

#### 模型策略
采用两步策略：优先使用 Prophet（若可用），若环境中未安装 Prophet 则退回到 SARIMAX 作为稳健的统计基线。

- Prophet：擅长捕捉趋势与多季节性，能自动处理缺失与异常点
  - 参数示例：yearly_seasonality=True，weekly_seasonality=True，changepoint_prior_scale=0.05

- SARIMAX：经典统计模型，参数示例 order=(1,1,1)，seasonal_order=(1,1,1,7)

#### 训练/测试切分
- 测试集采用最后 60 天，训练集为此前所有日期

### 1.4 主要结果（示例）

- MAE（平均绝对误差）：约 €347,000
- RMSE（均方根误差）：约 €450,000
- MAPE（平均绝对百分比误差）：约 6.2%

（以上数值为示例运行结果，实际运行环境与数据版本可能略有差异）

### 1.5 可视化与导出

- `outputs/rossmann_forecast.png`：实际值与预测值对比图
- `outputs/sample_daily_sales.csv`：聚合后的日度销售数据
- `outputs/rossmann_forecast_results.csv`：预测结果与误差明细

### 1.6 业务洞察

1. 周周期对零售影响显著，可用于排班与促销安排
2. 节假日与促销期为销量高峰，应提前备货
3. 模型在捕捉常规季节性方面表现良好，但对突发促销或广告活动可能存在短期大误差

### 1.7 笔记本位置

- `project_1_rossmann/rossmann_analysis.ipynb`

---

## 案例二：在线零售周营收预测

### 2.1 目标

使用交易级数据（Invoice 记录）预测周级营收，并分析客户行为特征。

### 2.2 数据集

- 来源：UCI / Kaggle Online Retail 数据集（若存在则使用本地 `OnlineRetail.xlsx`；若无则使用从 Rossmann 聚合生成的合成周数据作为回退）
- 原始字段：InvoiceNo、StockCode、Description、Quantity、InvoiceDate、UnitPrice、CustomerID、Country
- 聚合级别：按周（week）聚合的营收时间序列

> 本项目已将原始文件移动到 `project_2_online_retail/data/OnlineRetail.xlsx`，Notebook 已更新为引用该本地路径。

### 2.3 方法与处理流程

#### 数据清洗（若为真实交易数据）
- 去除被取消的交易（InvoiceNo 以 'C' 开头）
- 删除缺失 CustomerID 的记录
- 过滤负数或零的 Quantity/UnitPrice
- 计算 Revenue = Quantity × UnitPrice
- 按周聚合（求和 revenue，并统计唯一订单数与唯一客户数）

#### 探索性分析
- 查看周级营收趋势、统计描述
- 分析订单数与客户数与营收的相关性

#### 建模
- 与案例一相同的双模型策略：Prophet 优先，SARIMAX 退回
- 对周数据，Prophet 的 weekly_seasonality 关闭（因为数据已聚合到周），保留 yearly_seasonality
- SARIMAX 可使用季节周期为 4（代表季度）或根据 ACF/PACF 调整

#### 训练/测试切分
- 测试集使用最后 12 周，训练集为此前所有周数

### 2.4 示例结果

- MAE：约 £45,000（合成示例）
- RMSE：约 £58,000
- MAPE：约 8.5%

（实际性能依赖数据质量与业务稳定性）

### 2.5 可视化与导出

- `outputs/online_retail_forecast.png`：周营收预测图
- `outputs/sample_online_weekly.csv`：周级聚合数据
- `outputs/online_retail_forecast_results.csv`：预测与误差明细

### 2.6 业务洞察

- 周层面聚合能平滑日级噪声，便于中长期规划
- 客户数与订单数与营收高度相关，监控新客户/复购率有助于业绩跟踪

### 2.7 笔记本位置

- `project_2_online_retail/online_retail_analysis.ipynb`

---

## 案例三：Google Trends 与销售相关性分析

### 3.1 目标

研究 Google 搜索兴趣（Trends）与零售销售之间的相关性，评估搜索热度作为预测信号的价值。

### 3.2 数据来源

- 销售数据：来自案例一的日度聚合销售数据
- Trends 数据：可通过 `pytrends` 抓取真实 Google Trends（需网络与 pytrends 库），若不可用则生成合成趋势信号用于示例
- 示例关键词："air fryer"（示例商品）

### 3.3 方法概述

1. 获取/生成 Trends 数据（按日或周）
2. 与销售数据按日期对齐
3. 计算 Pearson 与 Spearman 相关系数并检验 p 值
4. 可视化时间序列与散点图（回归线）
5. 使用简单线性回归量化关系并评估 R²/MAE/RMSE

### 3.4 示例结果与解读

- Pearson 相关系数：约 0.32（示例）
- Spearman 相关系数：约 0.35（示例）
- 线性回归 R²：约 0.10（示例）

解读：单一关键词的搜索热度对整体销售解释能力较弱（仅能解释小部分方差），但可作为辅助信号用于早期预警或结合其他变量时提升效果。

### 3.5 可视化与导出

- `outputs/trends_sales_correlation.png`：销售 vs 趋势散点图与拟合线
- `outputs/trends_regression_forecast.png`：趋势驱动的预测对比图
- `outputs/combined_sales_trend_air_fryer.csv`：合并后的销售与趋势数据
- `outputs/trends_correlation_summary.csv`：相关性统计表

### 3.6 业务应用

- 市场营销：在搜索热度上升时加大投放、提前备货
- 库存管理：将趋势作为补货的辅助信号
- 产品决策：在趋势上升前评估是否扩展库存或上新

---

## 综合结论

- 日级预测（案例一）通常能达到较高准确度（示例 MAPE ~6-8%），周级预测（案例二）则平滑噪声，长期稳定性更好（示例 MAPE ~8-10%）。
- 不同频率的数据需匹配合适的模型季节性设置（daily vs weekly vs yearly）。
- Google Trends 可为销售提供补充信号，但通常需要多关键词、滞后分析与其他外生变量（促销、价格、天气）结合使用以提升预测能力。

---

## 建议

- 初始建模采用简单稳健模型（SARIMAX/Prophet）做基线，再评估是否需要更复杂的深度学习模型（LSTM/Transformer）。
- 引入外生变量（促销、假日、天气）通常能显著提升短期预测准确度。
- 建立自动化的定期重训流程（例如每月或每周），并持续监测预测误差漂移。
- 将 Google Trends 作为一个候选特征输入到 ARIMA/Prophet 的外生变量（regressor）中，而不是单独作为唯一预测器。

---

## 附录

### 项目文件结构详细说明

#### 总体架构

```
projects/
├── FINAL_REPORT.md                    ← 完整英文分析报告
├── FINAL_REPORT_CN.md                 ← 完整中文分析报告（本文件）
│
├── project_1_rossmann/                ← 项目 1：Rossmann 门店销售预测
│   ├── README.md                      ← 英文项目文档
│   ├── rossmann_analysis.ipynb        ← Jupyter 笔记本（完整分析）
│   ├── rossmann_analysis.py           ← Python 可执行脚本
│   └── [数据位置]                     ← ../resources/time-series-prophet/
│
├── project_2_online_retail/           ← 项目 2：在线零售周营收预测
│   ├── README.md                      ← 英文项目文档
│   ├── online_retail_analysis.ipynb   ← Jupyter 笔记本（完整分析）
│   ├── online_retail_analysis.py      ← Python 可执行脚本
│   └── data/
│       └── OnlineRetail.xlsx          ← 项目本地交易数据
│
├── project_3_trends/                  ← 项目 3：Google Trends 与销售相关性分析
│   ├── README.md                      ← 英文项目文档
│   ├── trends_analysis.ipynb          ← Jupyter 笔记本（完整分析）
│   ├── trends_analysis.py             ← 多模式 Python 脚本（simple/offline/online）
│   └── [依赖]                         ← 使用 project_1 的输出 + project_2 的输出
│
├── resources/                         ← 源数据和原始仓库
│   ├── time-series-prophet/           ← Rossmann 竞赛数据（Kaggle）
│   │   ├── train.csv                  ← 历史销售记录
│   │   ├── test.csv                   ← 测试期记录
│   │   ├── store.csv                  ← 门店元数据
│   │   ├── Rossmann_Sales.ipynb       ← 来源示例笔记本
│   │   ├── README.md                  ← 原始仓库文档
│   │   └── SOURCE.md                  ← 源代码出处说明
│   │
│   ├── OnlineRetail_TimeSeries/       ← Online Retail 原始材料
│   │   ├── [原始仓库内容]
│   │   ├── README.md
│   │   └── SOURCE.md                  ← 源代码出处说明
│   │
│   └── GT_retail_trends_shallow/      ← Google Trends 示例资源
│       ├── GT_example_notebook.ipynb  ← 使用示例笔记本
│       ├── README.md
│       └── SOURCE.md                  ← 源代码出处说明
│
├── outputs/                           ← 生成的数据和可视化
│   ├── sample_daily_sales.csv         ← Rossmann 日度销售聚合（project_1 输出）
│   ├── sample_online_weekly.csv       ← Online Retail 周营收（project_2 输出）
│   ├── combined_sales_trend_air_fryer.csv  ← 合并销售+趋势数据（project_3 输出）
│   ├── rossmann_forecast.png          ← Rossmann 预测可视化
│   ├── online_retail_forecast.png     ← Online Retail 预测可视化
│   ├── trends_sales_correlation.png   ← 相关性散点图
│   ├── trends_regression_forecast.png ← 趋势增强预测对比
│   └── trends_correlation_summary.csv ← 相关性统计表
│
└── scripts/                           ← 我们团队的核心分析脚本
    ├── rossmann_analysis.py           ← 编写人员：团队（主要副本）
    ├── online_retail_analysis.py      ← 编写人员：团队（主要副本）
    └── trends_analysis.py             ← 编写人员：团队（统一的多模式脚本）
```

#### 各文件夹详细说明

##### 1. 根级报告文件
- `FINAL_REPORT.md` — 完整的英文综合分析报告
- `FINAL_REPORT_CN.md` — 同上的完整中文翻译
- 两份报告均包含所有三个案例的详细结果与建议

##### 2. project_1_rossmann/ — Rossmann 门店销售预测
- **目的**：分析与预测零售连锁店的日销售额
- **数据规模**：942 天的聚合销售数据（2013-2015）
- **关键文件**：
  - `rossmann_analysis.ipynb` — 交互式笔记本（含 EDA、建模、可视化）
  - `rossmann_analysis.py` — 命令行可执行脚本
  - `README.md` — 英文项目说明与快速开始指南
- **数据位置**：`../resources/time-series-prophet/`
- **输出文件**（在 `../outputs/` 中）：
  - `sample_daily_sales.csv` — 聚合后的日度总销售
  - `rossmann_forecast.png` — 预测可视化（含置信区间）
- **依赖**：pandas, numpy, matplotlib, statsmodels, prophet（可选）
- **运行顺序**：必须**首先执行**（project_3 依赖其输出）

##### 3. project_2_online_retail/ — 在线零售周营收预测
- **目的**：分析与预测电商平台的周级营收
- **数据规模**：UCI Online Retail 交易级数据（聚合为周级）
- **关键文件**：
  - `online_retail_analysis.ipynb` — 交互式笔记本（含清洗、聚合、预测）
  - `online_retail_analysis.py` — 命令行可执行脚本
  - `README.md` — 英文项目说明
  - `data/OnlineRetail.xlsx` — 本地数据副本（项目自包含）
- **数据位置**：项目本地 `./data/` 文件夹（非 resources）
- **输出文件**（在 `../outputs/` 中）：
  - `sample_online_weekly.csv` — 周营收聚合
  - `online_retail_forecast.png` — 预测可视化
- **依赖**：pandas, numpy, matplotlib, openpyxl, statsmodels
- **运行顺序**：独立执行（无需 project_1 或 project_3）

##### 4. project_3_trends/ — Google Trends 与销售相关性分析
- **目的**：研究搜索热度与销售的关系；测试预测价值
- **数据规模**：日级销售与搜索趋势对齐；含滞后分析
- **关键文件**：
  - `trends_analysis.ipynb` — 交互式笔记本（含相关性分析、建模）
  - `trends_analysis.py` — 统一的多模式脚本（--mode simple/offline/online）
  - `README.md` — 详细的模式文档与故障排查
- **数据依赖**：project_1 的输出 `../outputs/sample_daily_sales.csv`
- **输出文件**（在 `../outputs/` 中）：
  - `combined_sales_trend_air_fryer.csv` — 合并日度销售+趋势
  - `trends_sales_correlation.png` — 相关性可视化
  - `trends_regression_forecast.png` — 含趋势变量的预测
  - `trends_correlation_summary.csv` — 统计摘要
- **依赖**：pandas, numpy, scipy, statsmodels, matplotlib, pytrends（仅在线模式需要）
- **执行模式**：
  - `--mode simple`：最小依赖（仅 pandas 和 numpy）
  - `--mode offline`：完整建模带合成趋势（推荐，默认）
  - `--mode online`：实时 Google Trends API 集成
- **运行顺序**：必须在 **project_1 之后**（依赖其输出）

##### 5. resources/ — 源数据和原始仓库
- **用途**：存档原始数据源与第三方仓库，便于溯源
- **内容**：
  - `time-series-prophet/` — Kaggle Rossmann 竞赛数据及原始笔记本
  - `OnlineRetail_TimeSeries/` — UCI Online Retail 原始仓库
  - `GT_retail_trends_shallow/` — Google Trends 示例笔记本与资源
- **每个子文件夹包含**：
  - 原始数据文件
  - `SOURCE.md` — 出处与许可证信息
  - `README.md` — 原始仓库文档
- **用途**：参考、可复现性验证、数据溯源
- **说明**：这是存档；活跃分析使用 projects 中的副本或 outputs 中的处理结果

##### 6. outputs/ — 生成结果
- **用途**：集中存放所有中间结果和最终输出
- **内容**：CSV 数据文件、PNG 可视化、统计总结
- **生成来源**：
  - project_1 → `sample_daily_sales.csv`, `rossmann_forecast.png`
  - project_2 → `sample_online_weekly.csv`, `online_retail_forecast.png`
  - project_3 → `combined_sales_trend_*.csv`, `trends_*.png`, `trends_correlation_summary.csv`
- **特性**：所有输出均可复现；可安全删除并重新生成

##### 7. scripts/ — 团队编写的核心脚本
- **用途**：分析脚本的主要副本（我们的原创工作）
- **内容**：
  - `rossmann_analysis.py` — Rossmann 时序预测
  - `online_retail_analysis.py` — 交易清洗与周级预测
  - `trends_analysis.py` — 统一的多模式相关性分析
- **说明**：副本也放在各自的 `project_*/` 文件夹中，便于自包含项目执行
- **作者**：100% 团队实现
- **许可**：内部项目（标准库以外无外部依赖）

#### 数据流与依赖关系

```
time-series-prophet/（Kaggle 数据）
        ↓
    Project 1
   （Rossmann）
        ↓
sample_daily_sales.csv
        ↓
    Project 3
  （趋势分析）
        ↓
combined_sales_trend_*.csv

OnlineRetail.xlsx（UCI 数据）
        ↓
    Project 2
 （Online Retail）
        ↓
sample_online_weekly.csv
```

**关键依赖**：Project 3 **需要** Project 1 的输出。Project 2 独立。

#### 命名规范

- **笔记本**：`[项目名]_analysis.ipynb`
- **脚本**：`[项目名]_analysis.py`
- **文档**：`README.md`（英文，在各 project 中）
- **出处标记**：`SOURCE.md`（在各 resources 子文件夹中）
- **输出数据**：`sample_[描述].csv` 或 `combined_[描述].csv`
- **可视化**：`[项目]_[图表类型].png`

#### 执行方式

##### 方式 1：全流程执行（所有项目）
```bash
# 在 projects/ 目录下：
python project_1_rossmann/rossmann_analysis.py      # 生成 sample_daily_sales.csv
python project_2_online_retail/online_retail_analysis.py  # 生成 sample_online_weekly.csv
python project_3_trends/trends_analysis.py --mode offline  # 使用 project_1 的输出
```

##### 方式 2：Jupyter Notebook（交互式，推荐学习用）
```bash
jupyter notebook project_1_rossmann/rossmann_analysis.ipynb
jupyter notebook project_2_online_retail/online_retail_analysis.ipynb
jupyter notebook project_3_trends/trends_analysis.ipynb
```

##### 方式 3：使用 scripts/ 中的主要副本
```bash
python scripts/rossmann_analysis.py
python scripts/online_retail_analysis.py
python scripts/trends_analysis.py --mode offline
```

### 依赖包清单

```
pandas>=1.3.0
numpy>=1.21.0
matplotlib>=3.4.0
scipy>=1.7.0
scikit-learn>=0.24.0
statsmodels>=0.13.0
prophet>=1.0              # 可选但推荐
pytrends>=4.8.0           # 可选（在线 Google Trends 需要）
openpyxl>=3.0             # 读取 xlsx 文件需要
```

### 快速开始

1. **安装依赖**：
```bash
pip install -r requirements.txt
```

2. **执行笔记本**（推荐方式）：
在 VS Code、Jupyter Lab 或 Jupyter Notebook 中打开各 `*_analysis.ipynb` 文件，按顺序执行 cells。所有输出自动保存到 `outputs/` 文件夹。

3. **执行脚本**（命令行）：
从 `projects/` 目录逐个运行上述脚本，或使用 `--mode` 参数选择 project_3 的执行模式。

4. **回退逻辑**：
- 如环境中缺少 Prophet，脚本自动切换为 SARIMAX
- 如缺少 pytrends，使用合成趋势数据作示例
- 网络故障时自动回退到离线模式

---

报告结束。

（最后更新：2025-11-02）


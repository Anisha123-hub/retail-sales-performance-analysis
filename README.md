# Retail Sales Performance Analysis

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white) ![pandas](https://img.shields.io/badge/pandas-150458?logo=pandas&logoColor=white) ![Jupyter](https://img.shields.io/badge/Jupyter-F37626?logo=jupyter&logoColor=white) ![Data](https://img.shields.io/badge/Dataset-Synthetic-64748b)

| Total revenue | Total profit | Unique orders |
| :---: | :---: | :---: |
| **£93,858.91** | **£23,931.82** | **220** |

## Project overview

This is a beginner-friendly data analytics portfolio project. It analyses a synthetic retail sales dataset to understand revenue, profit, discount impact, regional performance, category performance, and monthly sales trends.

The project is designed to show core skills required for Graduate / Junior Data Analyst roles:

- Data cleaning
- Data quality checks
- Feature engineering
- Business-question-led analysis
- KPI calculation
- Data visualisation
- Insight writing
- Recommendation writing

## Business questions

1. Which region generates the highest revenue?
2. Which category is most profitable?
3. Are high sales always linked to high profit?
4. Do loss-making orders have higher discounts?
5. Which month had the strongest revenue performance?
6. What should the business investigate next?

## Dataset

The dataset is synthetic and safe to upload publicly on GitHub. It represents retail orders across UK regions and includes fields such as order date, customer segment, region, category, product, price, cost, quantity and discount.

Raw data includes a few realistic data quality issues, such as:

- duplicate rows
- inconsistent text formatting
- missing segment values
- missing city value
- dates stored as text

## Tools used

- Python
- pandas
- matplotlib
- Jupyter Notebook
- CSV files

## Folder structure

```text
retail-sales-analysis-github-ready/
├── data/
│   ├── raw/
│   │   └── retail_sales_raw.csv
│   └── processed/
│       └── retail_sales_cleaned.csv
├── notebooks/
│   └── 01_retail_sales_analysis.ipynb
├── outputs/
│   ├── charts/
│   │   ├── revenue_by_region.png
│   │   ├── profit_by_category.png
│   │   ├── monthly_revenue_trend.png
│   │   └── avg_discount_by_profit_status.png
│   ├── revenue_by_region.csv
│   ├── profit_by_category.csv
│   ├── monthly_revenue_trend.csv
│   ├── discount_by_profit_status.csv
│   └── top_products.csv
├── src/
│   └── run_analysis.py
├── README.md
├── requirements.txt
└── .gitignore
```

## Key findings

- Total revenue: **£93,858.91**
- Total profit: **£23,931.82**
- Total unique orders: **220**
- Average profit margin: **39.1%**
- Loss-making rows/orders: **3**
- Highest revenue region: **London** with **£31,595.84** revenue
- Lowest revenue region: **Scotland** with **£8,589.93** revenue
- Most profitable category: **Electronics** with **£15,275.47** profit
- Lowest profit category: **Office Supplies** with **£997.42** profit
- Strongest revenue month: **2025-01** with **£13,460.31** revenue
- Average discount on loss-making orders: **30.0%** compared with **6.0%** on profitable orders

## Visual analysis

![Revenue by region](outputs/charts/revenue_by_region.png)

![Profit by category](outputs/charts/profit_by_category.png)

![Monthly revenue trend](outputs/charts/monthly_revenue_trend.png)

![Discount by profit status](outputs/charts/avg_discount_by_profit_status.png)

## Recommendations

1. Review discounting strategy, especially where orders are loss-making.
2. Investigate low-profit categories to understand whether the issue is discount, cost, or pricing.
3. Compare regional performance to identify where marketing, stock, or sales support may be needed.
4. Track revenue and profit together because high revenue does not always mean strong business performance.
5. Add more data such as marketing spend, stock availability and return rates for a stronger analysis.

## How to run this project

1. Clone or download this folder.
2. Install the required packages:

```bash
pip install -r requirements.txt
```

3. Open the notebook:

```bash
jupyter notebook notebooks/01_retail_sales_analysis.ipynb
```

4. Run all notebook cells from top to bottom.

You can also run the analysis script:

```bash
python src/run_analysis.py
```

## Portfolio explanation

This project demonstrates how I approach data analysis from a business perspective. I started by checking data quality, cleaned the dataset, created useful calculated fields, analysed revenue and profit performance, and translated the results into practical business recommendations.

## Limitations

This dataset is synthetic and does not include all business factors. A real business analysis would benefit from additional data such as marketing spend, stock availability, returns, customer acquisition cost and customer lifetime value.

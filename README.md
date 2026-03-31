# Sales Data Pipeline & Interactive Dashboard

## Project Summary

This project demonstrates an end-to-end data analysis workflow, including data ingestion, cleaning, transformation, and visualization. Multiple messy sales datasets are processed using Python to generate meaningful business insights and an interactive dashboard.

## Key Features

* Automated processing of multiple CSV files
* Data cleaning and transformation using Pandas
* Handling missing values and duplicate records
* Standardization of inconsistent column formats
* Creation of time-based features (month, year)
* Visual analysis using Matplotlib and Plotly
* Interactive dashboard for business insights

## Tech Stack

* Python
* Pandas
* Matplotlib
* Plotly
* Jupyter Notebook

## Workflow

1. Load raw sales data from multiple files
2. Clean and standardize data
3. Merge datasets into a single structured dataset
4. Perform exploratory data analysis
5. Generate visual insights
6. Export an interactive dashboard

## Insights Generated

* West region recorded the highest overall sales
* Electronics category significantly outperformed other categories
* Sales patterns varied across months, indicating potential trends
* Product-level analysis identified top-performing items

## Dashboard Preview

![Monthly Sales Trend](outputs/screenshots/monthly_sales.png)

![Regional Sales Distribution](outputs/screenshots/region_sales.png)

![Product Performance](outputs/screenshots/product_sales.png)

## How to Execute

Install required libraries:

```bash
pip install -r requirements.txt
```

Run data pipeline:

```bash
python scripts/data_pipeline.py
```

Run analysis notebook:

```bash
notebooks/sales_analysis.ipynb
```

## Project Structure

```
├── data/
│   ├── raw/
│   └── cleaned/
├── notebooks/
├── outputs/
├── scripts/
├── .gitignore
├── README.md
└── requirements.txt
```

## Outputs

* Cleaned dataset for analysis
* Visual charts for insights
* Interactive dashboard (HTML format)

## Resume Highlight

Developed an automated data pipeline using Python and Pandas to clean and integrate multiple datasets, and built an interactive dashboard using Plotly to analyze sales trends and business performance.

<div align="center">

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=700&size=28&pause=1000&color=22C55E&center=true&vCenter=true&width=800&height=70&lines=⚡+Automated+Sales+Data+Pipeline;Multi-Source+Ingestion+·+Auto+Cleaning+·+Live+Dashboard;Python+·+Pandas+·+Plotly+·+Jupyter;West+Region+%231+·+Electronics+Top+Category" alt="Typing SVG" />

<br/>

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=for-the-badge&logo=python&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=for-the-badge&logo=jupyter&logoColor=white)
![HTML](https://img.shields.io/badge/Dashboard-HTML+Export-E34F26?style=for-the-badge&logo=html5&logoColor=white)

[![Stars](https://img.shields.io/github/stars/Reyazgitwork/automated-sales-data-pipeline-dashboard?style=social)](https://github.com/Reyazgitwork/automated-sales-data-pipeline-dashboard/stargazers)
[![Last Commit](https://img.shields.io/github/last-commit/Reyazgitwork/automated-sales-data-pipeline-dashboard?color=22C55E)](https://github.com/Reyazgitwork/automated-sales-data-pipeline-dashboard/commits/main)
![Profile Views](https://komarev.com/ghpvc/?username=Reyazgitwork&label=Profile+Views&color=22C55E&style=flat-square)

</div>

---

## 📌 Project Overview

An **automated, end-to-end sales data pipeline** that ingests multiple messy CSV files, applies standardized cleaning and transformation logic via Python and Pandas, and delivers an **interactive Plotly dashboard** exported as a standalone HTML file — no server required.

Built to mirror real-world sales analytics workflows: raw multi-source data in, clean business insights out.

---

## 🏆 Key Insights

<div align="center">

| 📊 Dimension | 🔍 Finding |
|:---|:---|
| 🏆 **Top Region** | West region recorded the highest overall sales across all periods |
| 📦 **Top Category** | Electronics significantly outperformed all other product categories |
| 📈 **Sales Patterns** | Clear month-over-month variation — seasonal trends identified |
| 🛍️ **Product Level** | Top-performing SKUs identified for prioritized inventory & marketing |
| 🧹 **Data Quality** | Missing values, duplicates & inconsistent column formats auto-resolved |
| 📁 **Pipeline Output** | Cleaned dataset + interactive HTML dashboard generated automatically |

</div>

---

## 🏗️ Pipeline Architecture

```
┌─────────────────────────────────────────────────────────────────────┐
│                        RAW DATA SOURCES                             │
│            Multiple messy CSV files  [ /data/raw/ ]                 │
│        Inconsistent columns · Missing values · Duplicates           │
└────────────────────────────┬────────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────────┐
│              PIPELINE SCRIPT  [ scripts/data_pipeline.py ]          │
│                                                                     │
│  ① Ingest      → Load all CSV files automatically                  │
│  ② Clean       → Handle nulls, remove duplicates, fix formats       │
│  ③ Standardize → Normalize column names, data types, date formats   │
│  ④ Engineer    → Create month, year, quarter time features          │
│  ⑤ Merge       → Combine into single structured master dataset      │
│  ⑥ Export      → Save cleaned CSV to /data/cleaned/                 │
└────────────────────────────┬────────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────────┐
│           ANALYSIS NOTEBOOK  [ notebooks/sales_analysis.ipynb ]     │
│                                                                     │
│  → Exploratory Data Analysis (EDA)                                  │
│  → Regional sales breakdown                                         │
│  → Category performance ranking                                     │
│  → Monthly trend analysis                                           │
│  → Product-level deep dive                                          │
└────────────────────────────┬────────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────────┐
│              INTERACTIVE DASHBOARD  [ outputs/dashboard.html ]      │
│                                                                     │
│   📈 Monthly Sales Trend   🗺️ Regional Distribution                 │
│   🛍️ Product Performance   📦 Category Breakdown                    │
│                                                                     │
│          Powered by Plotly · Exported as standalone HTML            │
└─────────────────────────────────────────────────────────────────────┘
```

---

## ⚙️ Tech Stack

| Tool | Purpose |
|------|---------|
| **Python** | Core pipeline scripting and automation |
| **Pandas** | Data ingestion, cleaning, transformation, merging |
| **Plotly** | Interactive chart generation and HTML dashboard export |
| **Matplotlib** | Static chart generation for reports |
| **Jupyter Notebook** | Exploratory data analysis environment |
| **HTML** | Standalone dashboard output — shareable with no setup |

---

## 🗂️ Project Structure

```
automated-sales-data-pipeline-dashboard/
│
├── data/
│   ├── raw/                        # Original messy CSV source files
│   └── cleaned/                    # Pipeline output — clean master dataset
│
├── notebooks/
│   └── sales_analysis.ipynb        # EDA, visualizations, insight generation
│
├── outputs/
│   ├── dashboard.html              # Interactive Plotly dashboard (standalone)
│   └── screenshots/
│       ├── monthly_sales.png       # Monthly trend chart
│       ├── region_sales.png        # Regional distribution chart
│       └── product_sales.png       # Product performance chart
│
├── scripts/
│   └── data_pipeline.py            # Automated ingestion, cleaning & export
│
├── .gitignore
├── requirements.txt
└── README.md
```

---

## 📊 Dashboard Preview

### 📈 Monthly Sales Trend
[![Monthly Sales Trend](https://github.com/Reyazgitwork/automated-sales-data-pipeline-dashboard/raw/main/outputs/screenshots/monthly_sales.png)](https://github.com/Reyazgitwork/automated-sales-data-pipeline-dashboard/blob/main/outputs/screenshots/monthly_sales.png)

### 🗺️ Regional Sales Distribution
[![Regional Sales](https://github.com/Reyazgitwork/automated-sales-data-pipeline-dashboard/raw/main/outputs/screenshots/region_sales.png)](https://github.com/Reyazgitwork/automated-sales-data-pipeline-dashboard/blob/main/outputs/screenshots/region_sales.png)

### 🛍️ Product Performance
[![Product Performance](https://github.com/Reyazgitwork/automated-sales-data-pipeline-dashboard/raw/main/outputs/screenshots/product_sales.png)](https://github.com/Reyazgitwork/automated-sales-data-pipeline-dashboard/blob/main/outputs/screenshots/product_sales.png)

---

## 🚀 How to Run

### 1. Clone the repository
```bash
git clone https://github.com/Reyazgitwork/automated-sales-data-pipeline-dashboard.git
cd automated-sales-data-pipeline-dashboard
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the automated pipeline
```bash
python scripts/data_pipeline.py
# Output: data/cleaned/cleaned_sales.csv
```

### 4. Run the analysis notebook
```bash
Jupyter Notebook notebooks/sales_analysis.ipynb
```

### 5. Open the interactive dashboard
```bash
# Open in any browser — no server needed,
open outputs/dashboard.html
```

---

## 📦 Pipeline Outputs

| Output | Location | Description |
|--------|----------|-------------|
| Cleaned dataset | `data/cleaned/` | Merged, standardized master CSV |
| Visual charts | `outputs/screenshots/` | Static PNG charts for reporting |
| Interactive dashboard | `outputs/dashboard.html` | Standalone Plotly HTML — open in any browser |

---

## 🤝 Connect

<div align="center">

**Mohammad Reyaz Shaik** — Analytics Engineer

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/mohammad-reyaz-shaik)
[![GitHub](https://img.shields.io/badge/GitHub-Follow-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Reyazgitwork)
[![Portfolio](https://img.shields.io/badge/More_Projects-View_All-22C55E?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Reyazgitwork)

<br/>

<sub>Built with ⚡ Python · 🐼 Pandas · 📊 Plotly · 📓 Jupyter</sub>

</div>

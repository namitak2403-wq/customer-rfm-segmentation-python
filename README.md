<div align="center">

# 🎯 Customer RFM Segmentation & Pareto Analysis (Python)

**Behavioral Customer Segmentation across 1,000 Customers & 23,050 Transactions using Pandas, NumPy, Matplotlib & Seaborn**

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white)](src/rfm_analysis.py)
[![Pandas](https://img.shields.io/badge/Pandas-Data%20Wrangling-150458?style=flat-square&logo=pandas&logoColor=white)](notebooks/rfm_customer_segmentation.ipynb)
[![Seaborn](https://img.shields.io/badge/Seaborn-Visualization-4C72B0?style=flat-square)](assets/01_customer_segment_counts.png)
[![Portfolio](https://img.shields.io/badge/Back%20to%20Profile-namitak2403--wq-181717?style=flat-square&logo=github)](https://github.com/namitak2403-wq)

</div>

---

## 📌 Project Overview

This project segments **1,000 unique retail customers** across **23,050 transaction records** (total spend **₹23,053,199.66**) using **Recency, Frequency, and Monetary (RFM)** scoring. Customers are scored into 1–5 quantiles (`pd.qcut`), grouped into 7 actionable lifecycle segments via regex business rules, and tested against the **80/20 Pareto revenue concentration rule**.

---

## 📊 Key Results & Segment Breakdown

| Segment | Customers | Total Revenue | Revenue Share | Recommended Marketing Action |
| :--- | :---: | :---: | :---: | :--- |
| **Visitors / Others** | 289 | 5,416,380.24 | 23.50% | Personalized onboarding discounts to build repeat habits |
| **Loyal Customer** | 191 | 5,122,606.00 | 22.22% | Loyalty rewards & consistent engagement |
| **Champions** | 127 | 3,725,144.54 | 16.16% | VIP benefits, early access & exclusive offers |
| **Potential Loyalist** | 130 | 3,257,085.87 | 14.13% | Cross-sell & membership incentives to convert to Loyal |
| **At Risk** | 151 | 3,250,819.39 | 14.10% | Urgent re-engagement & targeted win-back reminders |
| **Lost** | 76 | 1,323,163.04 | 5.74% | "We Miss You" reactivation campaigns |
| **Hibernating** | 36 | 958,000.58 | 4.16% | Low-cost seasonal promotions |
| **Total** | **1,000** | **23,053,199.66** | **100.00%** | **Balanced revenue across active & growth cohorts** |

### 💡 Pareto Analysis Discovery
- **Top 20% of customers (`200` buyers)** contribute **`27.03%`** of total revenue (while the remaining 80% contribute `72.97%`).
- Because revenue is broadly distributed rather than heavily concentrated in a tiny VIP tier, **broad retention and mid-funnel conversion** (`Potential Loyalists` + `Visitors`) yield stronger returns than VIP-only targeting.

---

## 📈 Visual Insights

<p align="center">
  <img src="assets/01_customer_segment_counts.png" alt="Count of Customers in Each Segment" width="48%" />
  <img src="assets/02_revenue_contribution_by_segment.png" alt="Revenue Contribution % per Customer Segment" width="48%" />
</p>
<p align="center">
  <img src="assets/03_recency_vs_monetary_segments.png" alt="Recency vs Monetary by Segment Labels" width="48%" />
  <img src="assets/04_pareto_cumulative_revenue.png" alt="Pareto Analysis Cumulative Revenue" width="48%" />
</p>

---

## 🗂️ Repository Structure

```text
customer-rfm-segmentation-python/
├── assets/
│   ├── 01_customer_segment_counts.png
│   ├── 02_revenue_contribution_by_segment.png
│   ├── 03_recency_vs_monetary_segments.png
│   └── 04_pareto_cumulative_revenue.png
├── data/
│   ├── Customer_Master_Data.csv         # 1,000 synthetic customer profiles (9 columns)
│   ├── Customer_Master_Data.xlsx        # Excel copy of master customer data
│   ├── Customer_Transactions.csv        # 23,050 timestamped purchase records
│   └── RFM.xlsx                         # Exported RFM scores & segment labels
├── notebooks/
│   └── rfm_customer_segmentation.ipynb  # Annotated step-by-step notebook
├── src/
│   └── rfm_analysis.py                  # Standalone reproducible Python script
├── requirements.txt
└── README.md
```

---

## 🚀 How to Run Locally

```bash
pip install -r requirements.txt
python src/rfm_analysis.py
```
Or launch [`notebooks/rfm_customer_segmentation.ipynb`](notebooks/rfm_customer_segmentation.ipynb) in Jupyter Notebook / JupyterLab.

---

<div align="center">
  <b>Author:</b> <a href="https://github.com/namitak2403-wq">Namita Kumari</a> · Data Analyst (Fresher) | SQL · Python · Excel · Power BI · Tableau · Gen AI for BI
</div>

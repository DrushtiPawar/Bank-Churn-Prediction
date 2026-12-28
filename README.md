Bank Customer Churn Analysis & Prediction (Python, SQL & Power BI)

Project Overview
An end-to-end customer retention project analyzing bank customer demographics, account balances, and product usage to identify churn drivers and score high-risk customers using machine learning and interactive BI reporting.

Dashboard Preview
![Bank Churn Prediction Dashboard](Bank-churn-prediction-dashboard.png)

Repository Structure
 `clean.py` – Data preprocessing and feature engineering script.
 `churn_analysis.ipynb` – Exploratory Data Analysis (EDA) and churn prediction modeling.
 `Bank_Churn_Scored.csv` – Final dataset enriched with model churn risk scores.
 `Bank Churn Dashboard.pbix` – Interactive Power BI report visualizing churn rates by geography, age group, tenure, and risk segment.

Key Insights & Findings
Overall Churn Rate:** Identified key churn patterns across customer segments, credit score tiers, and account activity status.
High-Risk Demographics:** Highlighted elevated churn risk among specific age brackets, inactive members, and single-product vs. multi-product holders.
Actionable Retention Strategy:** Used model risk scores (`Bank_Churn_Scored.csv`) to segment customers into High, Medium, and Low churn risk tiers for targeted retention campaigns.

Tools & Technologies
Python: Pandas, NumPy, Scikit-Learn (Data Cleaning & Predictive Modeling)
Power BI: DAX Measures, Risk Segmentation, and Executive Dashboard Design

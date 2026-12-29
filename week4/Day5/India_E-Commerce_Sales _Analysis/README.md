# India E-Commerce Sales Analysis
### End-to-End Data Analytics & Machine Learning Capstone Project

**Project Type:** Data Analytics | Business Intelligence | Machine Learning  
**Domain:** E-Commerce / Retail  
**Tools:** Python, SQL, Excel, Power BI, Jupyter Notebook, Scikit-learn, Git & GitHub

---

## 1. Project Overview

The **India E-Commerce Sales Analysis** project focuses on analyzing e-commerce sales data to identify business trends, evaluate sales performance, understand customer purchasing behavior, and generate actionable business insights.

This project follows an end-to-end data analytics workflow, starting from raw data collection and cleaning to exploratory data analysis, statistical analysis, interactive dashboard development, and machine learning.

The main objective is to transform raw e-commerce data into meaningful business insights that can support data-driven decision-making.

## 2. Business Problem

E-commerce businesses generate large amounts of data related to customers, orders, products, sales, employees, and deliveries.

However, without proper analysis, businesses may struggle to understand:

- Which product categories generate the highest revenue?
- Which regions and states contribute the most sales?
- Who are the top-performing employees?
- Which customer segments generate the highest revenue?
- How do discounts affect sales and profitability?
- What is the delivery performance?
- How can businesses improve sales and operational efficiency?

This project analyzes these business questions using data analytics and visualization techniques.

## 3. Project Objectives

1. Clean and preprocess raw e-commerce datasets.
2. Perform Exploratory Data Analysis (EDA).
3. Analyze sales, revenue, profit, and customer behavior.
4. Develop business KPIs using SQL and DAX.
5. Perform statistical analysis and hypothesis testing.
6. Build a four-page interactive Power BI dashboard.
7. Develop a machine learning model to predict net sales.
8. Generate actionable business recommendations.

## 4. Dataset Information

The project uses six related datasets.

| Dataset | Description |
|---|---|
| Customers | Customer demographics and segmentation |
| Orders | Order information and dates |
| Order Details | Product sales, quantity, discounts, GST and COGS |
| Products | Product categories, pricing and inventory |
| Delivery | Delivery partners and delivery performance |
| Sale Employees | Employee details, departments and sales targets |

**Dataset Size:** Approximately 1,001 records per dataset in the initial project data. Actual usable records may vary after cleaning.

## 5. Tools and Technologies

| Tool | Purpose |
|---|---|
| Python | Data processing and analysis |
| Pandas | Data cleaning and manipulation |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| SciPy | Statistical analysis |
| Scikit-learn | Machine learning |
| SQL | Business queries and KPI calculations |
| Excel | Data inspection and analysis |
| Power BI | Interactive dashboards and reporting |
| DAX | Measures and calculated columns |
| Jupyter Notebook | Exploratory analysis |
| Git & GitHub | Version control and project management |

## 6. Project Workflow

The project follows these stages:

1. Data Collection
2. Data Cleaning
3. Data Validation
4. Feature Engineering
5. Exploratory Data Analysis (EDA)
6. SQL Analysis
7. Statistical Analysis
8. Power BI Dashboard Development
9. Machine Learning Model Training
10. Business Insights and Recommendations

## 7. Data Cleaning – Python

Data cleaning is performed using Pandas.

Major cleaning operations include:

- Handling missing values.
- Removing duplicate records.
- Standardizing column names.
- Correcting inconsistent categorical values.
- Standardizing gender and customer segments.
- Validating customer age.
- Converting date columns into appropriate data types.
- Exporting cleaned datasets.

**Python File:** `src/data_cleaning.py`

## 8. Feature Engineering

Feature engineering creates additional variables to improve business analysis and machine learning.

Examples include:

| Dataset | Engineered Features |
|---|---|
| Customers | Age_Group |
| Orders | Order_Year, Order_Month, Order_Quarter |
| Order Details | Profit, Profit_Margin, Discount_Category |
| Products | Stock_Status, Product_Age_Days |
| Delivery | Delivery_Performance |
| Employees | Target_Achievement_Category |

**Python File:** `src/feature_engineering.py`

## 9. SQL Analysis

SQL is used to extract business insights and calculate important performance indicators.

Key analysis areas:

- Total Revenue
- Total Orders
- Total Customers
- Total Products Sold
- Average Order Value
- Sales by Category
- Sales by State and Region
- Top-Selling Products
- Customer Segmentation
- Employee Sales Performance
- Delivery Performance

SQL queries and exported KPI results are used as part of the project analysis.

## 10. Power BI Dashboard

An interactive four-page Power BI dashboard is developed to present business insights.

### Page 1 – Sales Overview

- Total Revenue
- Total Orders
- Total Customers
- Total Products Sold
- Sales by Category
- Sales Trends
- Revenue Analysis

### Page 2 – Product & Customer Analysis

- Product Performance
- Top-Selling Products
- Category and Subcategory Analysis
- Customer Segmentation
- Customer Purchasing Behavior

### Page 3 – Employee & Regional Performance

- Employee Sales Performance
- Top Employee Analysis
- Sales by Region
- Sales by State
- Target Achievement Analysis
- Key Influencers

### Page 4 – Delivery & Operations Analysis

- Total Deliveries
- On-Time Deliveries
- Delayed Deliveries
- Delivery Status Analysis
- Delivery Partner Performance
- Delivery Delay Analysis

**Dashboard Tool:** Microsoft Power BI Desktop

**Interactive Dashboard Link:** [Add your published Power BI link here]

## 11. Statistical Analysis

Statistical methods are used to understand data distributions, relationships, and differences between groups.

Analysis techniques include:

- Descriptive Statistics
- Mean, Median and Standard Deviation
- Probability
- Correlation Analysis
- Regression Analysis
- Hypothesis Testing
- Confidence Intervals
- One-Sample T-test
- Independent Two-Sample T-test
- Paired T-test

**Libraries:** Pandas, NumPy, SciPy, Matplotlib and Seaborn.

## 12. Machine Learning – Sales Prediction

A Random Forest Regression model is developed to predict net sales at the order-detail level.

**Target Variable:** `Net_Sales`

**Selected Features:**
- Quantity
- Unit_Price
- Discount_Percentage
- GST_Rate
- Category
- Sub_Category
- Coupon_Code

### Model Evaluation Metrics

| Metric | Purpose |
|---|---|
| MAE | Mean Absolute Error |
| RMSE | Root Mean Squared Error |
| R² Score | Model explanatory performance |

**Algorithm:** Random Forest Regressor

**Python File:** `src/model_training.py`

Model evaluation results will be documented after executing and validating the training pipeline.

## 13. Business Recommendations

The analysis is intended to support the following business decisions:

1. **Improve Product Performance:** Identify high-performing and low-performing categories to optimize product strategies.

2. **Improve Customer Retention:** Use customer segmentation to develop targeted marketing and retention campaigns.

3. **Optimize Regional Sales:** Identify strong and weak sales regions to improve business expansion strategies.

4. **Improve Employee Performance:** Monitor employee sales performance and target achievement.

5. **Optimize Delivery Operations:** Identify delayed deliveries and evaluate delivery partner performance.

6. **Improve Profitability:** Analyze discount patterns, costs and profit margins to support better pricing decisions.

These recommendations should be finalized using verified dashboard and analysis findings.

## 14. Project Structure

```text
India_E-Commerce_Sales_Analysis/
│
├── data/
│   ├── raw/
│   ├── cleaned_data/
│   └── feature_engineered/
│
├── notebooks/
│   ├── 01_data_cleaning.ipynb
│   ├── 02_eda.ipynb
│   ├── 03_statistics.ipynb
│   └── 04_sales_prediction.ipynb
│
├── src/
│   ├── data_cleaning.py
│   ├── feature_engineering.py
│   └── model_training.py
│
├── sql/
│   └── sales_analysis.sql
│
├── dashboard/
│   └── India_Ecommerce_Sales_Dashboard.pbix
│
├── models/
│
├── reports/
│   ├── model_metrics.json
│   └── sales_predictions.csv
│
├── .gitignore
├── requirements.txt
└── README.md
```

*Adjust filenames and folders to match the actual files in your repository.*

## 15. Installation and Setup

### Step 1 – Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2 – Navigate to the Project

```bash
cd India_E-Commerce_Sales_Analysis
```

### Step 3 – Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4 – Activate the Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 5 – Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6 – Run Data Cleaning

```bash
python src/data_cleaning.py
```

### Step 7 – Run Feature Engineering

```bash
python src/feature_engineering.py
```

### Step 8 – Train the Machine Learning Model

```bash
python src/model_training.py
```

**Note:** Place the required input CSV files inside `data/raw/` before running the data cleaning script. The Power BI dashboard can be opened using Power BI Desktop.

## 16. Git and GitHub Workflow

Git is used to track project development and maintain version history.

```bash
git add .
git commit -m "feat: complete end-to-end e-commerce sales analysis"
git push origin main
```

## 17. Learning Outcomesfeat: complete end-to-end e-commerce sales analysis"

Through this project, I aim to demonstrate practical knowledge of:

- Python programming for data analysis.
- Data cleaning and preprocessing.
- Exploratory Data Analysis.
- SQL queries and business KPIs.
- Statistical analysis and hypothesis testing.
- Power BI dashboard development.
- DAX measures and calculated columns.
- Machine learning and regression.
- Business intelligence and data storytelling.
- Git and GitHub project management.

## 18. Author

**Mohammad Abrar Alam**

B.Tech – Computer Science and Engineering

**GitHub:** [MohammadAbrarAlam](https://github.com/MohammadAbrarAlam)

**LinkedIn:** [abraralam2004](https://www.linkedin.com/in/abraralam2004/)

**Portfolio:** [My Portfolio](https://portfolio-k2kf.onrender.com)

---

## 19. Project Status

**Project:** India E-Commerce Sales Analysis

**Category:** End-to-End Data Analytics Capstone

**Status:** In Development – Update after validating all deliverables.

**Key Technologies:** Python | SQL | Excel | Power BI | Machine Learning

---

#DataAnalytics #Python #SQL #PowerBI #MachineLearning #EDA #BusinessIntelligence #DataAnalyst #ECommerce #CynarisSolutions
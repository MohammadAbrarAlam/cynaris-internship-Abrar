# Week 5 – Day 5: AI-Powered EDA on Indian Business Dataset

**Project:** PandasAI Sales Analysis – Natural Language Data Analysis  
**Organization:** Cynaris Solutions Pvt. Ltd.  
**Program:** Data Analyst Internship  
**Week:** 5  
**Day:** 5  
**Role:** Data Analyst Intern

---

## 1. Introduction

Exploratory Data Analysis (EDA) is an important step in data analytics. It helps analysts understand datasets, identify patterns, detect data quality issues and generate meaningful business insights.

Traditionally, analysts use Python libraries such as Pandas to perform data analysis. However, natural language-based analysis can make working with datasets easier and more interactive.

**PandasAI** is a Python library that allows users to interact with DataFrames using natural language.

In this project, I use Pandas, PandasAI and Google Gemini to perform sales analysis on a sample Indian business dataset.

## 2. What is PandasAI?

**PandasAI** is an AI-powered Python library that enables users to interact with Pandas DataFrames using natural language.

Instead of writing every Pandas operation manually, users can ask questions in simple English.

### Main Features

- Natural language interaction with DataFrames.
- AI-powered data analysis.
- Automatic generation of Python code for analytical tasks.
- Support for different LLM providers.
- Data exploration through conversational questions.
- Chart generation for data visualization.
- Integration with Pandas workflows.

### Example

```python
from pandasai import SmartDataframe

sdf = SmartDataframe(
    df,
    config={"llm": llm}
)

response = sdf.chat(
    "Which product has the highest sales?"
)

print(response)
```

## 3. What is Exploratory Data Analysis (EDA)?

Exploratory Data Analysis is the process of examining and understanding data before performing further analysis.

### Main Objectives

- Understand dataset structure.
- Identify missing values.
- Detect duplicate records.
- Understand data distributions.
- Calculate statistical summaries.
- Identify trends and patterns.
- Generate business insights.

### Common EDA Operations

| Operation | Purpose |
|---|---|
| Shape | Identify rows and columns |
| Head | View the first records |
| Info | Understand column data types |
| Describe | Generate statistical summaries |
| Isnull | Identify missing values |
| Duplicates | Detect duplicate records |
| GroupBy | Analyze categorical data |
| Aggregation | Calculate business metrics |

## 4. What is PandasAI vs Pandas?

| Feature | Pandas | PandasAI |
|---|---|---|
| Type | Data analysis library | AI-powered DataFrame interaction library |
| Interaction | Python code | Natural language |
| Data manipulation | Manual operations | AI-generated analytical operations |
| Analysis | Code-based | Conversational |
| Visualization | Manual chart creation | Can generate charts through prompts |
| Main Use | Data cleaning and analysis | Natural language-based data analysis |

### When to Use Pandas?

Use Pandas for data loading, data cleaning, transformation, aggregation and traditional exploratory data analysis.

### When to Use PandasAI?

Use PandasAI when you want to ask questions about a DataFrame using natural language.

## 5. Role of Google Gemini

Google Gemini is a family of generative AI models developed by Google.

In this project, Gemini acts as the Large Language Model (LLM) used by PandasAI to understand natural language questions and generate analytical responses.

### Workflow

1. User enters a question.
2. PandasAI processes the question.
3. Gemini helps interpret the request.
4. PandasAI generates and executes the required analysis.
5. The result is returned to the user.

**Note:** Gemini API access, model availability and PandasAI adapter compatibility depend on the installed package versions and API configuration.

## 6. Project Objective

The main objective is to build an AI-powered sales analysis system using PandasAI and Google Gemini.

The project focuses on:

1. Loading a sales dataset using Pandas.
2. Understanding the dataset structure.
3. Performing basic exploratory data analysis.
4. Identifying missing values and duplicates.
5. Generating statistical summaries.
6. Calculating sales metrics.
7. Analyzing product-wise sales.
8. Analyzing city-wise sales.
9. Analyzing category-wise sales.
10. Understanding payment mode distribution.
11. Analyzing monthly sales trends.
12. Interacting with the dataset using natural language.
13. Generating charts through AI-powered questions.

## 7. Dataset Description

**Dataset:** Sales Dataset  
**File Name:** `sale_dataset.csv`  
**File Format:** CSV  
**Dataset Size:** 50 rows × 10 columns  
**Primary Analysis Column:** `Total_Sales`

The dataset contains sample business sales records, including order details, customer information, product categories, quantities, payment methods and total sales.

### Dataset Columns

| Column | Description |
|---|---|
| Order_ID | Unique order identifier |
| Order_Date | Date of the order |
| Customer_Name | Customer name |
| City | Customer city |
| Product | Product name |
| Category | Product category |
| Quantity | Number of units ordered |
| Unit_Price | Price per unit |
| Payment_Mode | Payment method |
| Total_Sales | Total sales amount for the order |

**Dataset Note:** This project uses a sample sales dataset containing 50 records and 10 columns for learning and demonstrating AI-powered exploratory data analysis.

## 8. Project Workflow

### Step 1 – Data Loading

Load the sales CSV dataset using Pandas.

```python
import pandas as pd

df = pd.read_csv("data/sale_dataset.csv")

print(df.head())
print(df.shape)
```

### Step 2 – Data Inspection

Inspect the dataset:

- Dataset shape.
- Column names.
- Data types.
- First five records.
- Statistical summary.
- Missing values.
- Duplicate records.

```python
print(df.shape)
print(df.columns)
print(df.info())
print(df.describe())
print(df.isnull().sum())
print(df.duplicated().sum())
```

### Step 3 – Data Type Conversion

Convert the order date column into the appropriate datetime format.

```python
df["Order_Date"] = pd.to_datetime(
    df["Order_Date"]
)
```

### Step 4 – Basic EDA

Perform basic exploratory analysis:

- Total sales revenue.
- Average sales.
- Product-wise sales.
- City-wise sales.
- Category-wise sales.
- Payment mode distribution.
- Monthly sales trends.

### Step 5 – Sales Analysis

Analyze business performance using Pandas.

Important analytical metrics:

- Total revenue.
- Average sales.
- Product-wise revenue.
- City-wise revenue.
- Category-wise revenue.
- Monthly revenue.
- Payment mode distribution.

### Step 6 – PandasAI Integration

Initialize the Gemini LLM and connect it with PandasAI.

```python
from pandasai import SmartDataframe

sdf = SmartDataframe(
    df,
    config={
        "llm": llm,
        "save_charts": True,
        "save_charts_path": str(OUTPUT_DIR)
    }
)
```

### Step 7 – Natural Language Analysis

Ask questions in simple English.

Example:

```python
response = sdf.chat(
    "What is the total sales revenue?"
)

print(response)
```

### Step 8 – Data Visualization

Generate charts using Matplotlib and PandasAI.

Possible visualizations:

- Product-wise sales bar chart.
- City-wise sales chart.
- Category-wise sales chart.
- Monthly sales trend.
- Payment mode distribution.

Save generated chart files in the `outputs/` directory.

## 9. Important Analytical Operations

| Operation | Purpose |
|---|---|
| Total Sales | Calculate total sales revenue |
| Average Sales | Calculate average order sales |
| Product-Wise Sales | Identify high-performing products |
| City-Wise Sales | Compare sales across cities |
| Category-Wise Sales | Understand category performance |
| Monthly Sales | Identify monthly sales trends |
| Payment Distribution | Understand customer payment preferences |

### Example 1 – Total Sales

```python
total_sales = df["Total_Sales"].sum()

print("Total Sales:", total_sales)
```

### Example 2 – Average Sales

```python
average_sales = df["Total_Sales"].mean()

print("Average Sales:", average_sales)
```

### Example 3 – Product-Wise Sales

```python
product_sales = (
    df.groupby("Product")["Total_Sales"]
    .sum()
    .sort_values(ascending=False)
)

print(product_sales)
```

### Example 4 – City-Wise Sales

```python
city_sales = (
    df.groupby("City")["Total_Sales"]
    .sum()
    .sort_values(ascending=False)
)

print(city_sales)
```

### Example 5 – Monthly Sales

```python
monthly_sales = (
    df.groupby(
        df["Order_Date"].dt.to_period("M")
    )["Total_Sales"]
    .sum()
)

print(monthly_sales)
```

## 10. Natural Language Questions Using PandasAI

The following questions can be asked through the interactive PandasAI interface.

| No. | Natural Language Question |
|---|---|
| 1 | What is the total sales revenue? |
| 2 | Which product has the highest sales? |
| 3 | Which city generates the most revenue? |
| 4 | Show monthly sales. |
| 5 | What is the average order value? |
| 6 | Which payment mode is most popular? |
| 7 | Show sales by category. |
| 8 | Create a bar chart of product sales. |

### Interactive Analysis

```text
==================================================
       PANDASAI SALES ANALYSIS
==================================================

You can ask questions in natural language.

Type 'exit' to stop.
Type 'help' to see example questions.

Ask your question: Which product has the highest sales?

Analyzing your question...

Answer:
[AI-generated response]
```

**Note:** Actual answers depend on the dataset and successful Gemini API execution.

## 11. Project Structure

```text
PandasAI_Sales_EDA/
│
├── data/
│   └── sale_dataset.csv
│
├── outputs/
│   └── generated_charts/
│
├── src/
│   ├── __init__.py
│   ├── data_loader.py
│   └── analysis.py
│
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
├── main.py
└── README.md
```

## 12. Tools and Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Data loading and manipulation |
| PandasAI | Natural language data analysis |
| Google Gemini | Large Language Model |
| Python-dotenv | Environment variable management |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| VS Code | Development environment |
| Jupyter Notebook | Interactive development |
| Ruff | Python linting and formatting |
| Git | Version control |
| GitHub | Project hosting |

## 13. Environment Setup

### Step 1 – Create Virtual Environment

```bash
py -3.11 -m venv .venv
```

### Step 2 – Activate Virtual Environment

PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 3 – Install Dependencies

```bash
python -m pip install --upgrade pip setuptools wheel

pip install -r requirements.txt
```

### Step 4 – Configure Gemini API Key

Create a `.env` file in the project root.

```env
GEMINI_API_KEY=your_actual_gemini_api_key
```

Get an API key from Google AI Studio:

https://aistudio.google.com/apikey

**Security:** Never upload your `.env` file or API key to GitHub.

### Step 5 – Run the Project

```bash
python main.py
```

## 14. Git Workflow

### Step 1 – Create Feature Branch

```bash
git checkout main
git pull origin main

git checkout -b feat/w5d5-3m-abraralam
```

### Step 2 – First Commit: Implementation

```bash
git add week5/Day5

git commit -m "feat: implement PandasAI sales analysis"
```

### Step 3 – Second Commit: Documentation

```bash
git add week5/Day5

git commit -m "docs: add PandasAI project documentation"
```

### Step 4 – Rebase with Upstream

```bash
git fetch upstream
git rebase upstream/main
```

### Step 5 – Push Feature Branch

```bash
git push -u origin feat/w5d5-3m-abraralam
```

If an already-pushed branch has been rebased, inspect the remote changes before using:

```bash
git push --force-with-lease
```

## 15. Pull Request Details

**Pull Request Title:**

Week 5 Day 5: AI-Powered EDA Using PandasAI and Google Gemini

**Pull Request Description:**

This Pull Request contains the Week 5 Day 5 internship assignment on AI-powered exploratory data analysis.

The project demonstrates how Pandas, PandasAI and Google Gemini can be integrated to perform sales analysis using traditional Python operations and natural language questions.

**Objectives:**

- Perform exploratory data analysis using Pandas.
- Understand the PandasAI library.
- Integrate Google Gemini as an LLM.
- Analyze sales data using natural language.
- Generate business insights.
- Create visualizations.
- Build an interactive sales analysis workflow.

**Deliverables:**

- Sales dataset.
- Data loading module.
- EDA analysis module.
- PandasAI integration.
- Gemini API configuration.
- Interactive natural language analysis.
- Generated charts.
- Project documentation.
- Evidence screenshots.
- Updated Pull Request.

## 16. Viva Preparation

**Q1. What is PandasAI?**

PandasAI is an AI-powered Python library that allows users to interact with Pandas DataFrames using natural language.

**Q2. What is EDA?**

EDA stands for Exploratory Data Analysis. It is used to understand data, identify patterns and detect data quality issues.

**Q3. Why did you use PandasAI?**

I used PandasAI to make sales analysis easier through natural language questions instead of writing every analytical query manually.

**Q4. What is Google Gemini?**

Google Gemini is a family of generative AI models. In this project, it is used as the LLM for natural language-based analysis.

**Q5. What is an LLM?**

LLM stands for Large Language Model. It is an AI model trained to understand and generate human language.

**Q6. What is a SmartDataframe?**

SmartDataframe is a PandasAI component that connects a DataFrame with an LLM to support natural language interaction.

**Q7. What is the difference between Pandas and PandasAI?**

Pandas is used for traditional data manipulation and analysis, whereas PandasAI adds natural language interaction to DataFrame analysis.

**Q8. What is a missing value?**

A missing value represents data that is unavailable or not recorded in a dataset.

**Q9. Why do we use Matplotlib?**

Matplotlib is a Python visualization library used to create charts and graphs.

**Q10. What is the role of an API key?**

An API key is used to authenticate requests to an external service such as the Gemini API.

**Q11. What is natural language analysis?**

Natural language analysis allows users to ask questions in everyday language and receive analytical results.

**Q12. What was the main objective of your project?**

The main objective was to build an AI-powered sales analysis system that combines Pandas-based EDA with natural language interaction using PandasAI and Google Gemini.

## 17. Learning Outcomes

After completing this project, I aim to:

- Understand exploratory data analysis.
- Work with Pandas DataFrames.
- Perform data inspection and statistical analysis.
- Analyze business sales metrics.
- Understand PandasAI architecture.
- Integrate an LLM with a DataFrame.
- Use Google Gemini API.
- Ask natural language questions about datasets.
- Generate analytical visualizations.
- Build a simple AI-powered data analysis application.
- Improve Python and data analytics skills.

## 18. Conclusion

This project demonstrates how AI can make traditional data analysis more interactive and accessible.

Using the sample Sales Dataset, I perform exploratory data analysis with Pandas and integrate PandasAI with Google Gemini for natural language-based sales analysis.

The project combines traditional analytical techniques with AI-powered interaction to generate useful business insights.

## 19. Internship Details

- **Organization:** Cynaris Solutions Pvt. Ltd.
- **Role:** Data Analyst Intern
- **Week:** 5
- **Day:** 5
- **Topic:** AI-Powered EDA on Indian Business Dataset
- **Project:** PandasAI Sales Analysis
- **Dataset:** 50 rows × 10 columns
- **Primary Deliverable:** AI-powered EDA pipeline with natural language analysis.

**Project Status:** Implementation and documentation in progress. Final API testing, chart generation, screenshots and GitHub evidence will be added after successful validation.
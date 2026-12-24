# Week 5 – Day 4: Polars — High-Performance DataFrame Operations

**Project:** Flipkart Sales Analytics – Polars, Pandas & DuckDB  
**Organization:** Cynaris Solutions Pvt. Ltd.  
**Program:** Data Analyst Internship  
**Week:** 5  
**Day:** 4  
**Role:** Data Analyst Intern

---

## 1. Introduction

Data analysis involves processing large amounts of structured data to identify patterns, trends and useful business insights.

Python libraries such as Pandas are widely used for data manipulation and analysis. However, as datasets grow, processing speed and memory efficiency become important.

**Polars** is a high-performance DataFrame library written in Rust. It provides fast data processing, multi-threaded execution, efficient memory management and lazy evaluation.

In this project, I use Polars to perform data loading, cleaning, manipulation, analysis and visualization on a Flipkart Sales dataset.

## 2. What is Polars?

**Polars** is an open-source DataFrame library designed for fast and efficient data processing.

It provides a Python API for working with structured datasets.

### Main Features

- Written in Rust for high-performance processing.
- Supports multi-threaded operations.
- Provides eager and lazy execution.
- Efficient memory management.
- Supports CSV, Excel, JSON and Parquet data.
- Provides powerful filtering, grouping and aggregation.
- Supports SQL-style analytical operations through DataFrame expressions.

### Example

```python
import polars as pl

df = pl.read_csv("flipkart_sales.csv")

print(df.head())

total_revenue = df.select(
    pl.col("Total_Amount").sum()
)

print(total_revenue)
```

## 3. What is a DataFrame?

A DataFrame is a two-dimensional data structure containing rows and columns.

For example:

| Order_ID | Product_Name | Quantity | Total_Amount |
|---|---|---:|---:|
| ORD001 | Laptop | 1 | 45000 |
| ORD002 | Mobile | 2 | 30000 |
| ORD003 | Headphones | 1 | 2500 |

Polars uses DataFrames to store and manipulate structured data efficiently.

## 4. Polars vs Pandas vs DuckDB

| Feature | Pandas | DuckDB | Polars |
|---|---|---|---|
| Type | DataFrame library | Analytical database | DataFrame library |
| Language | Python | SQL | Python expressions |
| Execution | Eager | SQL query execution | Eager and Lazy |
| Processing | Primarily single-threaded operations | Parallel analytical processing | Multi-threaded |
| Best Use | General data analysis | SQL analytics | High-performance DataFrame operations |

### When to Use Pandas?

Use Pandas for general-purpose data manipulation, data cleaning, exploratory analysis and visualization workflows.

### When to Use DuckDB?

Use DuckDB for SQL-based analytical queries directly on CSV, Parquet and database data.

### When to Use Polars?

Use Polars when you need fast DataFrame operations, efficient memory usage and lazy execution.

## 5. Eager vs Lazy Execution

Polars supports two execution approaches.

### Eager Execution

Eager execution processes operations immediately.

```python
import polars as pl

df = pl.read_csv("flipkart_sales.csv")

result = df.filter(
    pl.col("Total_Amount") > 1000
)

print(result)
```

### Lazy Execution

Lazy execution builds a query plan and executes it when `.collect()` is called.

```python
import polars as pl

lf = pl.scan_csv("flipkart_sales.csv")

result = (
    lf.filter(pl.col("Total_Amount") > 1000)
    .select(["Product_Name", "Total_Amount"])
)

print(result.collect())
```

### Key Differences

| Feature | Eager | Lazy |
|---|---|---|
| Execution | Immediate | Deferred |
| Object | DataFrame | LazyFrame |
| Optimization | Limited query-level optimization | Query optimization |
| Execution Trigger | Operation itself | `.collect()` |
| Best Use | Simple operations | Complex analytical pipelines |

## 6. What is Query Optimization?

Query optimization improves the execution plan of data operations.

Polars uses query optimization techniques to reduce unnecessary processing.

### Important Optimizations

- **Predicate Pushdown:** Applies filters as early as possible.
- **Projection Pushdown:** Reads only the required columns.
- **Common Subexpression Elimination:** Avoids repeating identical calculations where possible.
- **Expression Simplification:** Simplifies expressions in the query plan.

### Example

```python
import polars as pl

lf = pl.scan_csv("flipkart_sales.csv")

query = (
    lf.filter(pl.col("Category") == "Electronics")
    .select(["Product_Name", "Total_Amount"])
)

print(query.explain())

result = query.collect()
```

## 7. Project Objective

The main objective is to understand and implement high-performance DataFrame operations using Polars.

The project focuses on:

1. Loading CSV datasets using Polars.
2. Understanding DataFrame structure and schema.
3. Inspecting dataset quality.
4. Handling missing values and NaN values.
5. Removing duplicate records.
6. Converting appropriate data types.
7. Filtering, sorting and selecting data.
8. Performing grouping and aggregation.
9. Conducting sales analysis.
10. Creating visualizations.
11. Understanding eager and lazy execution.
12. Comparing Polars with Pandas and DuckDB.

## 8. Dataset Description

**Dataset:** Flipkart Sales Dataset  
**File Format:** CSV  
**Original Dataset:** 1,001 rows × 18 columns  
**Primary Analysis Column:** `Total_Amount`

The dataset contains customer orders, product information, geographical details, payment methods and sales amounts.

### Dataset Columns

| Column | Description |
|---|---|
| Order_ID | Unique order identifier |
| Order_Date | Date of the order |
| Customer_ID | Customer identifier |
| Customer_Name | Customer name |
| City | Customer city |
| State | Customer state |
| Product_ID | Product identifier |
| Product_Name | Product name |
| Category | Product category |
| Brand | Product brand |
| Quantity | Number of units ordered |
| Unit_Price | Price per unit |
| Discount_Percent | Discount percentage |
| Payment_Mode | Payment method |
| Order_Status | Current order status |
| Shipping_Days | Delivery duration |
| Customer_Rating | Customer rating |
| Total_Amount | Total sales amount |

**Dataset Note:** The current Day4 implementation uses the original 1,001-row dataset. The W5D4 practical task also asks for benchmarking on a 100k-row dataset. Any expanded dataset and benchmark results should be documented separately after implementation.

## 9. Project Workflow

### Step 1 – Data Loading

Load the Flipkart Sales CSV dataset using Polars.

```python
import polars as pl

df = pl.read_csv("flipkart_sales.csv")

print(df.shape)
print(df.schema)
print(df.head())
```

### Step 2 – Data Inspection

Inspect:

- Dataset shape.
- Column names.
- Data types.
- Statistical summary.
- First and last records.
- Missing values.

### Step 3 – Data Cleaning

Perform data cleaning operations:

- Handle missing values.
- Handle NaN values.
- Remove duplicate records.
- Convert date columns.
- Correct data types.
- Standardize text values.
- Check invalid values.
- Validate data quality.

### Step 4 – Data Manipulation

Perform DataFrame operations:

- Select columns.
- Filter rows.
- Sort records.
- Create new columns.
- Apply conditional expressions.
- Group data.
- Aggregate values.
- Rename columns.

### Step 5 – Data Analysis

Analyze business performance:

- Total revenue.
- Total orders.
- Best-selling products.
- Category-wise sales.
- Brand-wise sales.
- City-wise sales.
- State-wise sales.
- Payment method distribution.
- Order status distribution.
- Customer ratings.
- Monthly sales trends.

### Step 6 – Data Visualization

Create charts using Matplotlib and Seaborn.

- Top 10 products by sales.
- Category-wise sales.
- Brand-wise sales.
- City-wise sales.
- Payment mode distribution.
- Order status distribution.
- Customer rating distribution.
- Monthly sales trends.
- Quantity vs sales.

### Step 7 – Lazy Execution

Use `scan_csv()` to create a LazyFrame.

Explore:

- LazyFrame operations.
- Query plans.
- `.explain()`.
- Predicate pushdown.
- Projection pushdown.
- `.collect()`.
- Eager vs lazy performance.

### Step 8 – Performance Comparison

For the W5D4 benchmarking task, use the same 100k-row dataset with DuckDB, Pandas and Polars.

Compare equivalent analytical operations:

1. Total revenue.
2. Total order count.
3. Top 10 products.
4. State-wise sales.
5. Monthly sales.

Measure execution time and compare results.

## 10. Five Important Analytical Operations

| Operation | Purpose |
|---|---|
| Total Revenue | Calculate total sales revenue |
| Total Orders | Count order records |
| Top Products | Identify top 10 products by revenue |
| State-Wise Sales | Compare sales across states |
| Monthly Sales | Understand monthly revenue trends |

### Example 1 – Total Revenue

```python
total_revenue = df.select(
    pl.col("Total_Amount").sum().alias("Total_Revenue")
)

print(total_revenue)
```

### Example 2 – Total Orders

```python
total_orders = df.select(
    pl.len().alias("Total_Orders")
)

print(total_orders)
```

### Example 3 – Top 10 Products

```python
top_products = (
    df.group_by("Product_Name")
    .agg(
        pl.col("Total_Amount").sum().alias("Revenue")
    )
    .sort("Revenue", descending=True)
    .head(10)
)

print(top_products)
```

### Example 4 – State-Wise Sales

```python
state_sales = (
    df.group_by("State")
    .agg(
        pl.col("Total_Amount").sum().alias("Revenue")
    )
    .sort("Revenue", descending=True)
)

print(state_sales)
```

### Example 5 – Monthly Sales

```python
monthly_sales = (
    df.with_columns(
        pl.col("Order_Date")
        .str.to_date(strict=False)
        .alias("Order_Date")
    )
    .filter(pl.col("Order_Date").is_not_null())
    .with_columns(
        pl.col("Order_Date")
        .dt.strftime("%Y-%m")
        .alias("Month")
    )
    .group_by("Month")
    .agg(
        pl.col("Total_Amount").sum().alias("Monthly_Revenue")
    )
    .sort("Month")
)

print(monthly_sales)
```

## 11. What is Benchmarking?

Benchmarking means measuring and comparing the performance of different technologies while performing equivalent operations.

In this project, benchmarking focuses on:

- CSV loading time.
- Total revenue calculation.
- Total order counting.
- Top 10 product analysis.
- State-wise sales.
- Monthly sales.

Execution time is measured in milliseconds.

**Lower execution time indicates faster execution for the measured operation.**

For a fair comparison:

- Use the same dataset.
- Perform equivalent operations.
- Repeat measurements.
- Calculate average execution time.
- Separate data loading time from analytical operation time.
- Record the environment and dataset size.

**Note:** Results depend on hardware, dataset size, execution strategy and library configuration. No performance winner should be claimed before measuring.

## 12. Project Structure

```text
Day4/
│
├── data/
│   ├── raw/
│   │   └── flipkart_sales.csv
│   │
│   └── cleaned/
│       └── flipkart_sales_cleaned.csv
│
├── notebooks/
│   ├── 01_data_loading.ipynb
│   ├── 02_data_inspection.ipynb
│   ├── 03_data_cleaning.ipynb
│   ├── 04_data_manipulations.ipynb
│   ├── 04_data_analysis.ipynb
│   └── lazy_execution.ipynb
│
├── src/
│   ├── __init__.py
│   ├── data_loader.py
│   ├── data_cleaning.py
│   ├── data_analysis.py
│   └── visualization.py
│
├── outputs/
│   ├── figures/
│   └── data_analysis.csv
│
├── main.py
├── .gitignore
├── README.md
└── requirements.txt
```

## 13. Tools and Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Polars | High-performance DataFrame processing |
| Pandas | Data manipulation and comparison |
| DuckDB | SQL-based analytical queries |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Jupyter Notebook | Interactive development |
| VS Code | Development environment |
| Ruff | Python linting and formatting |
| Git | Version control |
| GitHub | Project hosting and collaboration |

## 14. Polars vs Pandas vs DuckDB – Comparison

| Criteria | Pandas | DuckDB | Polars |
|---|---|---|---|
| Data Processing | DataFrame operations | SQL queries | DataFrame expressions |
| Execution | Eager | SQL execution | Eager and Lazy |
| Parallel Processing | Limited in many operations | Parallel query execution | Multi-threaded |
| Query Language | Python | SQL | Python expressions |
| Memory Efficiency | Depends on data and operations | Columnar analytical processing | Efficient columnar processing |

### Comparison Summary

**Pandas:** Suitable for general-purpose data analysis and data manipulation.

**DuckDB:** Suitable for SQL-based analytical workloads and querying large files.

**Polars:** Suitable for high-performance DataFrame operations and lazy query execution.

## 15. Git Workflow

### Step 1 – Create Feature Branch

```bash
git checkout main
git pull origin main
git checkout -b feat/w5d4-3m-abraralam
```

### Step 2 – First Commit: Implementation

```bash
git add week5/Day4
git commit -m "feat: implement Polars data analysis and visualization"
```

### Step 3 – Second Commit: Documentation

```bash
git add week5/Day4
git commit -m "docs: add Polars learning and project documentation"
```

### Step 4 – Rebase with Upstream

```bash
git fetch upstream
git rebase upstream/main
```

### Step 5 – Push Feature Branch

```bash
git push -u origin feat/w5d4-3m-abraralam
```

If the branch was already pushed and rebase rewrote its history, check remote changes before using:

```bash
git push --force-with-lease
```

## 16. Pull Request Details

**Pull Request Title:**

Week 5 Day 4: Polars High-Performance DataFrame Operations

**Pull Request Description:**

This Pull Request contains the Week 5 Day 4 internship assignment on Polars and high-performance DataFrame operations.

The project demonstrates data loading, cleaning, manipulation, analysis, visualization and lazy execution using Polars on a Flipkart Sales dataset.

**Objectives:**

- Understand Polars and its architecture.
- Perform DataFrame operations.
- Clean and transform structured data.
- Conduct sales analysis.
- Generate meaningful visualizations.
- Understand eager and lazy execution.
- Explore query optimization.
- Compare Polars with Pandas and DuckDB.

**Deliverables:**

- Working Polars Python scripts.
- Data loading and cleaning implementation.
- Data manipulation and analysis notebooks.
- Data visualization charts.
- Lazy execution examples.
- Project documentation.
- Evidence screenshots.
- Updated Pull Request.

## 17. Viva Preparation

**Q1. What is Polars?**

Polars is a high-performance DataFrame library written in Rust. It is used for fast and efficient data processing.

**Q2. Why is Polars faster than Pandas in many workloads?**

Polars uses a columnar execution engine, multi-threaded processing and query optimization. Actual performance depends on the workload and environment.

**Q3. What is a DataFrame?**

A DataFrame is a two-dimensional data structure containing rows and columns.

**Q4. What is Lazy Execution?**

Lazy execution delays computation until the query is collected or executed, allowing the query optimizer to improve the execution plan.

**Q5. What is Eager Execution?**

Eager execution performs operations immediately and returns the result.

**Q6. What is the difference between `read_csv()` and `scan_csv()`?**

`read_csv()` loads data into an eager DataFrame, whereas `scan_csv()` creates a LazyFrame for deferred execution.

**Q7. What is Predicate Pushdown?**

Predicate pushdown moves filtering operations closer to the data source to reduce unnecessary processing.

**Q8. What is Projection Pushdown?**

Projection pushdown reads only the required columns instead of loading unnecessary columns.

**Q9. What is a LazyFrame?**

A LazyFrame represents a deferred query plan in Polars. Its operations execute when `.collect()` is called.

**Q10. What is the difference between Polars and DuckDB?**

Polars is a DataFrame library that uses Python expressions, while DuckDB is an analytical database that primarily uses SQL.

**Q11. What is benchmarking?**

Benchmarking is the process of measuring and comparing the performance of different technologies.

**Q12. Why did you use Polars in this project?**

I used Polars to learn high-performance DataFrame operations, efficient data processing, lazy execution and analytical workflows.

## 18. Learning Outcomes

After completing this project, I aim to:

- Understand Polars architecture.
- Load and inspect structured datasets.
- Perform data cleaning and transformation.
- Apply filtering, sorting and grouping.
- Perform aggregations using Polars expressions.
- Understand eager and lazy execution.
- Explore query optimization techniques.
- Create analytical visualizations.
- Compare DataFrame and SQL-based tools.
- Improve Python data analysis skills.

## 19. Conclusion

This project demonstrates how Polars can be used for high-performance data processing and business analytics.

Using the Flipkart Sales dataset, I perform data loading, cleaning, manipulation, analysis and visualization.

I also explore eager execution, lazy execution and query optimization to understand how Polars processes analytical workloads.

The benchmarking task provides an opportunity to compare Polars with Pandas and DuckDB using equivalent analytical operations.

## 20. Internship Details

- **Organization:** Cynaris Solutions Pvt. Ltd.
- **Role:** Data Analyst Intern
- **Week:** 5
- **Day:** 4
- **Topic:** Polars – High-Performance DataFrame Operations
- **Project:** Flipkart Sales Analytics
- **Dataset:** Original dataset – 1,001 rows × 18 columns
- **Primary Deliverable:** Polars implementation, analytical operations, visualizations and performance comparison.

**Project Status:** Implementation and documentation in progress. Benchmark results and final evidence will be added after completing and validating the required practical tasks.

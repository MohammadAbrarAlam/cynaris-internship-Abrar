# Week 5 – Day 3: DuckDB — In-Process SQL Analytics on Large Files

**Project:** Flipkart Sales Analytics – DuckDB, Pandas & Polars  
**Organization:** Cynaris Solutions Pvt. Ltd.  
**Program:** Data Analyst Internship  
**Week:** 5  
**Day:** 3  
**Role:** Data Analyst Intern

## 1. Introduction

Companies generate large amounts of data from customer orders, products, payments and sales transactions. Analyzing large datasets efficiently is important for making business decisions.

Traditional data analysis libraries such as Pandas are useful for working with structured data. However, when datasets become larger, query performance and memory usage become important considerations.

**DuckDB** is an in-process analytical database that allows us to run SQL queries directly on data files. **Polars** is a high-performance DataFrame library designed for efficient data processing.

In this project, I will use DuckDB, Pandas and Polars to analyze a 100,000-row Flipkart Sales dataset and compare their performance.

## 2. What is DuckDB?

**DuckDB** is an open-source, in-process analytical database designed for fast analytical queries.

It allows users to execute SQL queries directly from Python without setting up a separate database server.

**Main features:**
- Runs SQL queries directly on CSV and Parquet files.
- Supports analytical operations such as filtering, grouping and aggregation.
- Works inside Python applications.
- Supports columnar processing.
- Requires minimal setup.

**Example:**

```python
import duckdb

con = duckdb.connect()

result = con.execute("""
    SELECT SUM(Total_Amount)
    FROM read_csv_auto('flipkart_sales_100k.csv')
""").fetchdf()

print(result)
```

This query calculates total sales directly from a CSV file.

## 3. What is Pandas?

**Pandas** is a popular Python library used for data manipulation and analysis.

It provides a DataFrame structure that helps analysts load, clean, filter, group and summarize datasets.

**Main features:**
- Loads CSV and Excel files.
- Handles missing and duplicate values.
- Supports filtering and grouping.
- Performs statistical calculations.
- Works well with visualization libraries.

**Example:**

```python
import pandas as pd

df = pd.read_csv("flipkart_sales_100k.csv")

total_revenue = df["Total_Amount"].sum()

print(total_revenue)
```

## 4. What is Polars?

**Polars** is a fast DataFrame library written in Rust and designed for efficient data processing.

It supports eager and lazy execution, allowing users to work with large datasets efficiently.

**Main features:**
- Fast DataFrame operations.
- Multi-threaded processing.
- Lazy and eager execution.
- Efficient memory management.
- Supports CSV and Parquet files.

**Example:**

```python
import polars as pl

df = pl.read_csv("flipkart_sales_100k.csv")

result = df.select(
    pl.col("Total_Amount").sum()
)

print(result)
```

## 5. DuckDB vs Pandas vs Polars

| Feature | Pandas | DuckDB | Polars |
|---|---|---|---|
| Type | DataFrame library | Analytical database | DataFrame library |
| Query Language | Python | SQL | Python expressions |
| Execution | Eager | SQL query execution | Eager and Lazy |
| Processing | Primarily single-threaded operations | Parallel analytical processing | Multi-threaded |
| Best Use | Data cleaning and analysis | SQL analytics on large datasets | Fast DataFrame processing |

**When should we use Pandas?**

Use Pandas for data cleaning, manipulation, exploratory analysis and general-purpose data analysis.

**When should we use DuckDB?**

Use DuckDB when we need SQL-based analytical queries on CSV, Parquet or database tables without setting up a database server.

**When should we use Polars?**

Use Polars when we need fast DataFrame operations and efficient processing of larger datasets.

## 6. What is Columnar Storage?

Columnar storage is a data storage format in which values from the same column are stored together.

For example, instead of storing complete rows together, a columnar format stores all values of `Product_Name` together and all values of `Total_Amount` together.

**Advantages:**
- Reads only the required columns.
- Reduces unnecessary data scanning.
- Supports efficient analytical queries.
- Can improve compression and processing efficiency.

DuckDB uses column-oriented analytical processing, which is useful for operations such as SUM, COUNT and GROUP BY.

## 7. Project Objective

The main objective is to analyze a 100,000-row Flipkart Sales dataset using DuckDB, Pandas and Polars.

The project focuses on:

1. Loading CSV data into DuckDB.
2. Running five analytical SQL queries.
3. Performing the same operations using Pandas.
4. Performing the same operations using Polars.
5. Measuring execution time.
6. Comparing syntax, performance and features.
7. Documenting the results and observations.

## 8. Dataset Description

**Dataset:** Flipkart Sales Dataset  
**File Format:** CSV  
**Total Rows:** 100,000  
**Total Columns:** 18  
**Primary Analysis Column:** `Total_Amount`

The dataset contains customer orders, product details, geographical information, payment methods and sales amounts.

### Important Columns

| Column | Description |
|---|---|
| Order_ID | Order identifier |
| Order_Date | Date of the order |
| Product_Name | Name of the product |
| State | Customer's state |
| Quantity | Number of units ordered |
| Unit_Price | Price per unit |
| Total_Amount | Total order amount |

**Dataset Note:** The 100,000-row dataset was generated by expanding the original Flipkart dataset through sampling. It is used for learning and performance benchmarking, not as 100,000 independently collected real orders.

## 9. Five Analytical Operations

The same five operations will be performed using DuckDB, Pandas and Polars.

| Operation | Purpose |
|---|---|
| Total Revenue | Calculate total sales revenue |
| Total Orders | Count the number of records |
| Top Products | Find the top 10 products by revenue |
| State-Wise Sales | Calculate revenue for each state |
| Monthly Sales | Calculate revenue month by month |

### Example 1: Total Revenue Using DuckDB

```sql
SELECT SUM(Total_Amount) AS total_revenue
FROM sales;
```

### Example 2: Total Orders Using DuckDB

```sql
SELECT COUNT(*) AS total_orders
FROM sales;
```

### Example 3: Top 10 Products

```sql
SELECT
    Product_Name,
    SUM(Total_Amount) AS revenue
FROM sales
GROUP BY Product_Name
ORDER BY revenue DESC
LIMIT 10;
```

### Example 4: State-Wise Sales

```sql
SELECT
    State,
    SUM(Total_Amount) AS revenue
FROM sales
GROUP BY State
ORDER BY revenue DESC;
```

### Example 5: Monthly Sales

```sql
SELECT
    DATE_TRUNC('month', CAST(Order_Date AS DATE)) AS sales_month,
    SUM(Total_Amount) AS monthly_revenue
FROM sales
GROUP BY sales_month
ORDER BY sales_month;
```

## 10. What is Benchmarking?

Benchmarking means measuring and comparing the performance of different tools while performing the same task.

In this project, execution time is measured in milliseconds (ms).

**Lower execution time means faster execution for the measured operation.**

The benchmark measures:
- CSV loading time.
- Total revenue calculation.
- Total order counting.
- Top product analysis.
- State-wise sales analysis.
- Monthly sales analysis.

Each analytical operation is repeated five times, and the average execution time is recorded.

**Important:** The comparison should use equivalent operations and preloaded data for analytical query timings. DuckDB's physical table mode helps avoid repeatedly scanning the CSV for every query. Result conversion and different execution methods can still affect timings.

## 11. Project Workflow

**Step 1 – Dataset Preparation**

Prepare the 100,000-row CSV dataset.

**Step 2 – DuckDB Analysis**

Load the CSV into DuckDB and execute five SQL queries.

**Step 3 – Pandas Analysis**

Load the same dataset into a Pandas DataFrame and perform the same operations.

**Step 4 – Polars Analysis**

Load the dataset into Polars and perform equivalent DataFrame operations.

**Step 5 – Performance Benchmarking**

Measure and compare the execution time of all three technologies.

**Step 6 – Result Documentation**

Save benchmark results and prepare a comparison report.

**Step 7 – GitHub Submission**

Commit the implementation, documentation and evidence, then update the Pull Request.

## 12. Project Structure

```text
Day3/
│
├── data/
│   └── cleaned/
│       └── flipkart_sales_100k.csv
│
├── src/
│   └── benchmark.py
│
├── reports/
│   ├── benchmark_results.csv
│   └── comparison_report.md
│
├── screenshots/
│   └── benchmark_output.png
│
├── .gitignore
├── README.md
└── requirements.txt
```

## 13. Tools and Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| DuckDB | SQL-based analytical queries |
| Pandas | Data manipulation and analysis |
| Polars | High-performance DataFrame processing |
| SQL | Analytical queries |
| VS Code | Development environment |
| Git | Version control |
| GitHub | Project hosting and collaboration |

## 14. DuckDB vs MySQL

| Feature | DuckDB | MySQL |
|---|---|---|
| Database Type | Analytical database | Relational database |
| Main Purpose | OLAP | OLTP |
| Setup | In-process | Server-based |
| Best For | Data analysis | Transaction management |
| Query Style | SQL | SQL |
| Typical Use | Reports and analytics | Applications and transactions |

**When should we use DuckDB?**

Use DuckDB for analytical workloads such as sales reports, aggregations and large-file analysis.

**When should we use MySQL?**

Use MySQL for applications that need persistent databases, concurrent users and frequent transactions, such as banking or e-commerce applications.

## 15. OLAP vs OLTP

**OLAP – Online Analytical Processing**

OLAP is used to analyze large amounts of historical data and generate business reports.

Example: Analyzing monthly Flipkart sales and identifying the highest-revenue products.

**OLTP – Online Transaction Processing**

OLTP is used to manage day-to-day transactions such as inserting, updating and deleting records.

Example: Placing an order, processing a payment and updating order status.

| Feature | OLAP | OLTP |
|---|---|---|
| Purpose | Data analysis | Transaction processing |
| Operations | Aggregation and reporting | Insert, update and delete |
| Data | Historical and analytical | Current transaction data |
| Example | Monthly sales report | Customer order placement |

## 16. Git Workflow

### Step 1: Create Feature Branch

```bash
git checkout main
git pull origin main
git checkout -b feat/w5d3-3m-abraralam
```

### Step 2: First Commit – Implementation

```bash
git add week5/Day3
git commit -m "feat: implement DuckDB Pandas and Polars benchmarks"
```

### Step 3: Second Commit – Documentation

```bash
git add week5/Day3
git commit -m "docs: add DuckDB analytics and performance comparison"
```

### Step 4: Rebase with Upstream

```bash
git fetch upstream
git rebase upstream/main
```

### Step 5: Push Feature Branch

```bash
git push -u origin feat/w5d3-3m-abraralam
```

If the branch was already pushed and rebase rewrote its history, use `git push --force-with-lease` only after checking the remote changes.

## 17. Pull Request Details

**Pull Request Title:**

Week 5 Day 3: DuckDB In-Process SQL Analytics and Performance Benchmarking

**Pull Request Description:**

This Pull Request contains the Week 5 Day 3 internship assignment on DuckDB, Pandas and Polars.

The project analyzes a 100,000-row Flipkart Sales dataset using three technologies and compares their performance across five analytical operations.

**Objectives:**
- Understand DuckDB and in-process SQL analytics.
- Perform analytical queries using SQL.
- Analyze the same dataset using Pandas and Polars.
- Benchmark execution times.
- Compare the three technologies.
- Document findings and learning outcomes.

**Deliverables:**
- Working Python benchmark script.
- Five analytical operations in all three technologies.
- Benchmark results in CSV format.
- Technology comparison report.
- Screenshots and updated README.

## 18. Viva Preparation

**Q1. What is DuckDB?**

DuckDB is an in-process analytical database that allows us to run SQL queries directly on data files without setting up a separate database server.

**Q2. What is columnar storage?**

Columnar storage stores data by columns instead of complete rows. It helps analytical queries read only the columns they need.

**Q3. Why is DuckDB useful for analytics?**

DuckDB supports efficient analytical queries, columnar processing and direct access to files such as CSV and Parquet.

**Q4. What is the difference between DuckDB and MySQL?**

DuckDB is mainly designed for analytical workloads, while MySQL is commonly used for transaction-based applications.

**Q5. What is Polars?**

Polars is a high-performance Python DataFrame library that supports multi-threaded processing and lazy execution.

**Q6. What is benchmarking?**

Benchmarking is the process of measuring and comparing the performance of different tools using the same operations.

**Q7. What is OLAP?**

OLAP stands for Online Analytical Processing. It is used for analyzing historical data and generating reports.

**Q8. What is OLTP?**

OLTP stands for Online Transaction Processing. It handles daily transactions such as orders, payments and updates.

**Q9. What is the difference between Pandas and Polars?**

Pandas is a widely used DataFrame library, while Polars is designed for high-performance, multi-threaded data processing.

**Q10. Why did you use three technologies?**

I used DuckDB, Pandas and Polars to understand different approaches to data analytics and compare their syntax, features and execution times.

## 19. Learning Outcomes

After completing this project, I aim to:

- Understand in-process analytical databases.
- Execute SQL queries using DuckDB.
- Perform data analysis using Pandas and Polars.
- Understand columnar processing.
- Compare analytical performance.
- Understand OLAP and OLTP.
- Work with larger CSV datasets.
- Document technical findings and benchmark results.

## 20. Conclusion

This project demonstrates how DuckDB, Pandas and Polars can be used for data analytics.

By performing the same five analytical operations on a 100,000-row Flipkart Sales dataset, I will understand the differences in their query syntax, processing methods and execution performance.

The benchmark results will help identify which technology is suitable for different analytical workloads.

**Project Status:** Implementation and benchmarking are in progress. Verified performance results, comparison findings and screenshots will be added after successfully completing all 15 analytical tests.

## 21. Internship Details

- **Organization:** Cynaris Solutions Pvt. Ltd.
- **Role:** Data Analyst Intern
- **Week:** 5
- **Day:** 3
- **Topic:** DuckDB – In-Process SQL Analytics on Large Files
- **Project:** Flipkart Sales Analytics
- **Dataset:** 100,000 rows × 18 columns
- **Primary Deliverable:** Analytical queries and performance comparison using DuckDB, Pandas and Polars

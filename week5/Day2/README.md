# Week 5 – Day 2: AutoViz & SweetViz — Automated EDA Reports

**Project:** Flipkart Sales Automated EDA  
**Organization:** Cynaris Solutions Pvt. Ltd.  
**Program:** Data Analyst Internship  
**Week:** 5  
**Day:** 2  
**Role:** Data Analyst Intern

## 1. Introduction and Project Backstory

In today's business environment, companies generate large amounts of data from customer orders, product sales, payments, discounts, deliveries and customer feedback. However, raw data alone cannot provide meaningful business information. Before creating dashboards, developing machine learning models or making business decisions, data analysts must first understand the dataset.

This process is known as Exploratory Data Analysis (EDA).

Traditionally, analysts perform EDA manually using Python libraries such as Pandas, Matplotlib and Seaborn. They write separate code to check missing values, identify outliers, understand distributions, calculate correlations and create visualizations. This process can take considerable time, especially when working with datasets containing many rows and columns.

To reduce repetitive work and make data exploration faster, automated EDA tools such as **AutoViz and SweetViz** are used. These tools automatically analyze datasets and generate visual reports, helping analysts understand data more efficiently.

In this project, I will use AutoViz and SweetViz to perform automated exploratory data analysis on a Flipkart Sales dataset containing 1,001 records and 18 columns.

## 2. What is Exploratory Data Analysis (EDA)?

Exploratory Data Analysis is the process of examining, understanding and summarizing a dataset before performing further analysis or developing predictive models.

EDA helps analysts understand the structure, quality, distribution and relationships within the data.

**Main activities involved in EDA:**
- Understanding dataset structure and column types.
- Identifying missing and duplicate values.
- Analyzing numerical and categorical variables.
- Understanding data distributions.
- Identifying outliers and unusual observations.
- Exploring relationships and correlations.
- Creating charts and visualizations.
- Discovering useful business patterns.

**Example:** Suppose Flipkart has collected thousands of customer orders. A data analyst wants to understand which product categories generate more revenue, which cities contribute more sales, how discounts relate to order amounts and how customers rate their purchases. EDA helps answer these questions before further business analysis.

## 3. What is Automated EDA?

Automated Exploratory Data Analysis uses Python libraries to perform common exploratory tasks automatically, reducing the amount of manual programming required.

Instead of writing separate code for every chart and statistical summary, analysts can use automated tools to generate an initial overview of the dataset.

**Objectives of Automated EDA:**
- Reduce repetitive coding.
- Save analysis time.
- Generate visualizations automatically.
- Identify missing values and unusual observations.
- Explore relationships between variables.
- Generate structured reports.
- Support faster data understanding.

Automated EDA does not replace the data analyst. The analyst must still validate the data, interpret the results and identify meaningful business insights.

## 4. What is AutoViz?

**AutoViz** is a Python library used for automated data visualization. It automatically generates different types of charts from a dataset with minimal manual coding.

Its main purpose is to make initial data exploration easier by creating visualizations that help analysts discover patterns, distributions, relationships and unusual observations.

**Objective of AutoViz:**

The primary objective of AutoViz is to automatically visualize a dataset and help analysts understand its variables and relationships through different types of charts.

**What does AutoViz do?**
1. Reads a dataset using a Pandas DataFrame or file.
2. Identifies numerical and categorical variables.
3. Generates suitable visualizations.
4. Helps explore relationships between variables.
5. Supports dependent-variable-focused analysis.
6. Saves generated charts in supported formats.

**Examples of visualizations:**

| Visualization | Purpose |
|---|---|
| Histogram | Shows the distribution of numerical values. |
| Bar Chart | Compares values across categories. |
| Box Plot | Helps identify outliers and data spread. |
| Scatter Plot | Shows relationships between two numerical variables. |
| Heatmap | Helps visualize correlations between numerical variables. |
| Count Plot | Displays the frequency of categorical values. |

**Why use AutoViz?**
- Reduces manual visualization code.
- Quickly explores datasets.
- Helps identify patterns and outliers.
- Generates multiple visualizations automatically.
- Supports faster initial data analysis.

**AutoViz in our Flipkart project:**

We will use `Total_Amount` as the dependent variable to explore how other columns relate to order amounts.

Some questions we will investigate:
- Does Quantity relate to Total_Amount?
- Do different product categories have different sales patterns?
- Does Discount_Percent show a relationship with Total_Amount?
- How are numerical variables distributed?
- Are there unusual values in the dataset?

These are investigation questions, not conclusions. Actual findings will be documented after reviewing the generated visualizations.

## 5. What is SweetViz?

**SweetViz** is a Python library used for automated Exploratory Data Analysis and report generation. It automatically analyzes a dataset and creates a detailed HTML report containing statistics, distributions, associations and visual summaries.

Its main objective is to provide a structured and interactive overview of a dataset that analysts can review and share.

**Objective of SweetViz:**

To automatically generate a detailed HTML report that helps analysts understand dataset quality, feature distributions, statistical summaries and relationships between variables without manually creating every visualization.

**What does SweetViz do?**
1. Analyzes numerical and categorical features.
2. Provides descriptive statistics.
3. Displays variable distributions.
4. Shows associations between variables.
5. Helps identify missing values.
6. Supports comparisons between datasets.
7. Generates interactive HTML reports.

**What does a SweetViz report contain?**

| Report Section | Purpose |
|---|---|
| Dataset Overview | Shows general dataset information. |
| Feature Analysis | Examines individual columns. |
| Numerical Analysis | Displays mean, median, minimum and maximum values. |
| Categorical Analysis | Displays category frequencies. |
| Missing Values | Identifies missing data. |
| Associations | Highlights relationships between variables. |
| Distribution Charts | Displays how values are distributed. |

**Why use SweetViz?**
- Generates structured HTML reports.
- Reduces repetitive EDA coding.
- Makes dataset summaries easier to review.
- Presents statistical and visual information together.
- Supports sharing reports with team members and stakeholders.

**SweetViz in our Flipkart project:**

We will generate a report containing information about all 18 columns, including product categories, brands, customer locations, payment modes, order statuses, quantity, unit price, discount percentages, customer ratings and total order amounts.

## 6. Difference Between AutoViz and SweetViz

Although both libraries automate EDA, their main focus is slightly different.

| Feature | AutoViz | SweetViz |
|---|---|---|
| Main Purpose | Automated visualization | Automated EDA reporting |
| Output | Multiple visualizations | Structured HTML report |
| Main Focus | Exploring patterns visually | Understanding features and statistics |
| Distributions | Yes | Yes |
| Relationships | Yes | Yes |
| Missing-Value Analysis | Depends on generated charts and version | Included in report |
| Dataset Comparison | Not its primary focus | Supports comparison reports |
| Best Suited For | Data analysts | Analysts and report reviewers |

**When should we use AutoViz?**

Use AutoViz when we want to quickly explore distributions, visual patterns and relationships between different variables.

**When should we use SweetViz?**

Use SweetViz when we want to generate a structured HTML report that can be reviewed and shared with team members or business stakeholders.

Both tools complement each other. Neither replaces the analyst's responsibility to validate data and interpret the findings.

## 7. Project Objective

The main objective of this project is to perform automated Exploratory Data Analysis on the Flipkart Sales dataset using AutoViz and SweetViz.

The project focuses on:
1. Understanding the dataset structure.
2. Exploring numerical and categorical variables.
3. Identifying missing values and unusual observations.
4. Generating visualizations using AutoViz.
5. Creating an interactive HTML report using SweetViz.
6. Identifying three meaningful business insights.
7. Comparing both automated EDA tools.
8. Recommending a suitable tool for business stakeholders.

## 8. Project Goals

By completing this project, I aim to achieve the following goals:

- Learn how automated EDA works in practical applications.
- Understand how to use AutoViz and SweetViz with Pandas.
- Reduce manual visualization work.
- Identify useful sales and customer patterns.
- Generate professional HTML reports.
- Understand the advantages and limitations of both libraries.
- Improve my ability to communicate analytical findings.

## 9. Dataset Description

**Dataset:** Flipkart Sales Dataset  
**File Format:** CSV  
**Total Rows:** 1,001  
**Total Columns:** 18  
**Dependent Variable:** `Total_Amount`

The dataset contains information about customer orders, products, pricing, discounts, payment methods, delivery duration and customer ratings.

### Dataset Columns and Description

| No. | Column Name | Description |
|---:|---|---|
| 1 | Order_ID | Unique order identifier |
| 2 | Order_Date | Date of order |
| 3 | Customer_ID | Customer identifier |
| 4 | Customer_Name | Customer name |
| 5 | City | Customer city |
| 6 | State | Customer state |
| 7 | Product_ID | Product identifier |
| 8 | Product_Name | Product name |
| 9 | Category | Product category |
| 10 | Brand | Product brand |
| 11 | Quantity | Number of units ordered |
| 12 | Unit_Price | Price per unit |
| 13 | Discount_Percent | Discount percentage |
| 14 | Payment_Mode | Payment method |
| 15 | Order_Status | Current order status |
| 16 | Shipping_Days | Shipping duration |
| 17 | Customer_Rating | Customer rating |
| 18 | Total_Amount | Total order amount |

## 10. Project Workflow – Step by Step

**Step 1: Dataset Loading**

Import Pandas and load `flipkart_sales.csv` into a DataFrame.

**Step 2: Initial Data Understanding**

Check dataset shape, column names, data types and sample records.

**Step 3: Data Quality Checking**

Check missing values, duplicate rows and unusual values.

**Step 4: AutoViz Analysis**

Generate automated visualizations and explore relationships between variables.

**Step 5: SweetViz Analysis**

Generate a structured HTML report containing feature-level statistics and visualizations.

**Step 6: Business Insights**

Analyze both reports and document three findings supported by actual dataset results.

**Step 7: Tool Comparison**

Compare AutoViz and SweetViz based on output, usability and reporting capabilities.

**Step 8: Business Recommendation**

Recommend the tool that best suits business stakeholders and explain why.

**Step 9: Documentation and GitHub**

Save reports, document the results, capture evidence and commit the work.

## 11. Project Structure

```text
Day2/
│
├── data/
│   └── flipkart_sales.csv
│
├── src/
│   └── eda_autoviz.ipynb
│
├── outputs/
│   ├── autoviz_report/
│   ├── sweetviz_report.html
│   ├── insights.txt
│   └── comparison_report.md
│
├── screenshots/
│   ├── autoviz_output.png
│   └── sweetviz_output.png
│
├── README.md
└── requirements.txt
```

## 12. Tools and Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Dataset loading and manipulation |
| AutoViz | Automated data visualization |
| SweetViz | Automated EDA report generation |
| Matplotlib | Data visualization support |
| Seaborn | Statistical visualization support |
| Jupyter Notebook | Interactive coding and analysis |
| VS Code | Development environment |
| Git | Version control |
| GitHub | Project hosting and collaboration |

## 13. Expected Business Insights

The following are the three areas we will investigate. Actual findings will be added after examining the reports.

**Insight 1 – Product Category Performance**

Identify which product categories contribute the highest total sales using `Category` and `Total_Amount`.

**Insight 2 – Customer and Geographical Analysis**

Understand how sales are distributed across different cities and states using `City`, `State` and `Total_Amount`.

**Insight 3 – Discount and Customer Behaviour**

Explore the relationships between discounts, order amounts and customer ratings using `Discount_Percent`, `Total_Amount` and `Customer_Rating`.

## 14. AutoViz and SweetViz: Business Stakeholder Recommendation

My recommendation for business stakeholders is **SweetViz**, because it generates a structured HTML report containing dataset summaries, feature distributions, statistics and associations. This makes it convenient for reviewing and sharing an initial analysis.

AutoViz is also valuable, particularly for data analysts who want to explore visual patterns and relationships quickly.

Therefore, I would use SweetViz for stakeholder reporting and AutoViz as a complementary tool for visual exploration.

Git Commands

Step 1: Create and switch to the feature branch

git checkout main
git pull origin main
git checkout -b feat/w5d2-3m-abraralam

Step 2: First commit – Project implementation

git add week5/Day2
git commit -m "feat: implement automated EDA using AutoViz and SweetViz"

Step 3: Second commit – Documentation

git add week5/Day2
git commit -m "docs: add EDA reports comparison and business insights"

Step 4: Synchronize with upstream

git fetch upstream
git rebase upstream/main

Step 5: Push the feature branch

git push -u origin feat/w5d2-3m-abraralam

If the rebase rewrites commits that were already pushed, use git push --force-with-lease only when appropriate and after checking that no one else's changes will be overwritten.

21. Pull Request Details

Pull Request Title:

Week 5 Day 2: Automated EDA Reports Using AutoViz and SweetViz

Pull Request Description

This Pull Request contains the Week 5 Day 2 internship assignment for Automated Exploratory Data Analysis using AutoViz and SweetViz.

The project uses the Flipkart Sales dataset containing 1,001 rows and 18 columns to explore sales, customer, product, discount and order-related information through automated EDA techniques.

Objectives

Understand automated Exploratory Data Analysis.

Generate visualizations using AutoViz.

Create an interactive HTML report using SweetViz.

Explore numerical and categorical variables.

Identify meaningful sales and customer patterns.

Compare AutoViz and SweetViz.

Recommend a suitable tool for business stakeholders.

Implementation

Loaded and inspected the Flipkart Sales dataset using Pandas.

Checked dataset structure, data types, missing values and duplicate records.

Performed automated visual analysis using AutoViz.

Generated an HTML EDA report using SweetViz.

Explored relationships between sales-related variables.

Documented business insights and compared both tools

## 15. Expected Deliverables

- AutoViz visual analysis output.
- SweetViz HTML report.
- Three verified business insights.
- Approximately 100-word comparison of both tools.
- Business stakeholder recommendation.
- Screenshots as project evidence.
- Updated README and requirements file.
- Minimum two Git commits and pushed branch.
- Updated GitHub Pull Request.

## 16. Learning Outcomes

After completing this project, I expect to:

- Understand automated Exploratory Data Analysis.
- Use AutoViz to generate visualizations automatically.
- Use SweetViz to generate HTML reports.
- Understand numerical and categorical variables.
- Identify missing values and unusual observations.
- Explore relationships between sales variables.
- Identify meaningful business insights.
- Compare automated EDA tools.
- Communicate analytical findings through reports.

## 17. Viva Preparation – Important Questions

**Q1. What is EDA?**

EDA stands for Exploratory Data Analysis. It is the process of exploring a dataset to understand its structure, quality, patterns and relationships.

**Q2. What is Automated EDA?**

Automated EDA uses Python libraries to automate common exploratory analysis tasks, such as generating charts, calculating statistics and identifying data-quality issues.

**Q3. What is AutoViz?**

AutoViz is a Python library that automatically generates different visualizations to help analysts explore datasets.

**Q4. What is SweetViz?**

SweetViz is a Python library that generates detailed HTML reports containing statistics, distributions and relationships between dataset features.

**Q5. Why did you use both tools?**

I used both tools because AutoViz helps with visual exploration, while SweetViz provides a structured report. Using both gives a broader understanding of the dataset.

**Q6. What is a dependent variable?**

A dependent variable is the variable whose behaviour or relationship with other variables we want to study or predict.

**Q7. Why did you select Total_Amount?**

I selected `Total_Amount` because it represents the order amount and is useful for exploring sales-related patterns.

**Q8. Do AutoViz and SweetViz clean the dataset automatically?**

They help identify data-quality issues, but they do not replace proper data cleaning and validation.

**Q9. Can these tools make business decisions?**

No. They generate analytical summaries and visualizations. Analysts must interpret and validate the findings before making recommendations.

**Q10. Which tool would you recommend to business stakeholders?**

I would recommend SweetViz because its structured HTML report makes it convenient to review and share dataset information.

## 18. Conclusion

This project introduces two useful automated EDA libraries: AutoViz and SweetViz. Both reduce repetitive exploratory analysis work and help analysts understand datasets more efficiently.

By applying these tools to the Flipkart Sales dataset, I will practice generating visualizations, reviewing statistical summaries, identifying business insights and preparing reports that can support business decisions.

**Project Status:** Documentation and implementation are in progress. Actual analysis results, generated reports and screenshots will be added after running both tools and verifying their outputs.

## 19. Internship Details

- **Organization:** Cynaris Solutions Pvt. Ltd.
- **Role:** Data Analyst Intern
- **Week:** 5
- **Day:** 2
- **Topic:** AutoViz & SweetViz — Automated EDA Reports
- **Project:** Flipkart Sales Automated EDA
- **Primary Deliverable:** Automated EDA reports and business insights
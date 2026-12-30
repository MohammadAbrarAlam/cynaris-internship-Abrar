# Meesho AI-Powered SQL Analysis

**Vanna AI Training --- Custom SQL Patterns for Domain Data using
Ollama, MySQL and Flask**

  Project Detail        Information
  --------------------- --------------------------------------------------------------
  Organization          Cynaris Solutions Pvt. Ltd.
  Program               Data Analyst Internship
  Role                  Data Analyst Intern
  Week / Day            Week 6 / Day 2
  Lesson                W6D2: Vanna Training --- Custom SQL Patterns for Domain Data
  Project               Meesho AI-Powered SQL Analysis
  Database              MySQL --- `meesho_db`
  Main table            `meesho_sales_table`
  NL-to-SQL framework   Vanna AI
  Local LLM             Ollama --- `gemma3:4b`
  Backend               Python and Flask

> **Project status:** This README explains the W6D2 implementation plan
> and the SQL patterns to train and test. Mark tasks complete only after
> running and verifying them locally. Vanna APIs differ between
> versions, so use the API supported by the version installed in your
> virtual environment.

------------------------------------------------------------------------

## 1. Project Overview

The Meesho AI-Powered SQL Analysis project explores how a user can ask
questions about sales data in normal English and receive SQL generated
by Vanna AI.

For W6D2, the focus is on **training Vanna with domain-specific SQL
patterns**. Schema information tells Vanna what tables and columns are
available. Training examples show how business questions should map to
SQL queries for this particular sales dataset.

Example question:

> Which product category has the highest delivered revenue?

A suitable SQL pattern could be:

``` sql
SELECT
    Category,
    SUM(Total_Amount) AS delivered_revenue
FROM meesho_sales_table
WHERE Order_Status = 'Delivered'
GROUP BY Category
ORDER BY delivered_revenue DESC
LIMIT 1;
```

The application is intended to generate SQL from the question, allow the
generated SQL to be checked, and return a result only through a
controlled database workflow.

## 2. Problem Statement

Business users may understand what they want to know about sales but may
not know how to write SQL. A general-purpose language model may also
misunderstand the business meaning of terms such as revenue, order
count, cancellation rate or top-selling product.

This project addresses that problem by providing Vanna with:

-   The real database schema.
-   Domain-specific question-and-SQL examples.
-   Consistent business metric definitions.
-   Representative SQL patterns for filtering, aggregation, grouping,
    sorting and ranking.

The goal is not simply to generate syntactically valid SQL. The
generated query should answer the intended business question using the
correct columns, filters and calculations.

## 3. W6D2 Goals and Learning Objectives

### Practical goals

1.  Set up Vanna using the installed and supported package API.
2.  Connect Vanna to the project's database.
3.  Provide the database schema as context.
4.  Train Vanna using at least five verified question-SQL examples.
5.  Test at least ten natural-language questions.
6.  Manually verify the generated SQL and its results.
7.  Expose the SQL analyst feature through `POST /cia/sql-analyst`.
8.  Test the complete flow from the API request to the response.
9.  Update the README and save evidence of the work.

### Learning objectives

-   Understand how Vanna uses schema and training examples.
-   Understand domain-specific SQL patterns.
-   Translate business questions into SQL.
-   Use aggregate functions such as `COUNT`, `SUM` and `AVG`.
-   Apply `WHERE`, `GROUP BY`, `HAVING`, `ORDER BY` and `LIMIT`.
-   Validate AI-generated SQL before execution.
-   Integrate an NL-to-SQL feature with a Flask API.
-   Follow the required Git and CIA review workflow.

## 4. Technology Stack

  Technology                  Purpose
  --------------------------- -------------------------------------------------
  Python 3.11                 Main programming language
  Vanna AI                    Natural-language-to-SQL generation and training
  Ollama                      Local language-model runtime
  `gemma3:4b`                 Configured local language model
  MySQL                       Stores the sales dataset
  SQLAlchemy                  Database connectivity and schema inspection
  PyMySQL                     MySQL driver
  Flask                       Web application and API
  pandas                      CSV inspection and data preparation
  python-dotenv               Loads environment variables
  HTML, CSS and Bootstrap 5   Dashboard interface
  JavaScript                  Sends questions to the Flask API
  Git and GitHub              Version control and collaboration
  VS Code                     Development environment

**Version note:** Check the installed Vanna version before copying code
from tutorials. Constructor names, training methods, model integrations
and SQL execution interfaces can change between versions.

## 5. Dataset and Business Context

The project uses the Meesho sales dataset prepared for the W6D1 setup.

-   CSV file: `meesho_sales_data.csv`
-   SQL file: `meesho_sales.sql`
-   Database: `meesho_db`
-   Main table: `meesho_sales_table`

The sample dataset contains these columns. Confirm the actual database
schema before training.

  Column               Meaning
  -------------------- ----------------------------------------------------
  `Order_ID`           Order identifier
  `Order_Date`         Date on which the order was placed
  `Customer_ID`        Customer identifier
  `Customer_City`      Customer's city
  `Category`           Product category
  `Product_Name`       Product name
  `Size`               Product size
  `Quantity`           Number of units
  `Unit_Price`         Price per unit
  `Discount_Percent`   Discount percentage
  `Discount_Amount`    Discount amount
  `Total_Amount`       Order amount after discount in the supplied sample
  `Payment_Mode`       Payment method
  `Order_Status`       Current order status
  `Seller_ID`          Seller identifier

### Important business definitions

Use the same definition when training, testing and manually checking a
query.

  -----------------------------------------------------------------------
  Metric                              Suggested definition
  ----------------------------------- -----------------------------------
  Total order rows                    `COUNT(*)`

  Unique orders                       `COUNT(DISTINCT Order_ID)`

  Total units sold                    `SUM(Quantity)`

  Gross item value                    `SUM(Quantity * Unit_Price)`

  Total discount                      `SUM(Discount_Amount)`

  Net order amount                    `SUM(Total_Amount)`

  Delivered revenue                   `SUM(Total_Amount)` where
                                      `Order_Status = 'Delivered'`

  Average order amount                `AVG(Total_Amount)` at the
                                      appropriate order-row grain

  Cancelled order count               Count rows or distinct order IDs
                                      where status is `Cancelled`

  Cancellation rate                   Cancelled orders / total orders ×
                                      100
  -----------------------------------------------------------------------

> **Data-grain warning:** Confirm whether one row represents one
> complete order or an order line. If an order can contain multiple
> rows, use distinct order IDs for order counts and calculate
> order-level metrics carefully. Confirm how `Total_Amount` is stored
> before summing it.

## 6. What Is Vanna Training?

Vanna is an AI framework that helps convert natural-language questions
into SQL queries.

Training gives Vanna context about the database and the type of SQL
expected for the business domain. For this lesson, training focuses on
three kinds of context:

1.  **DDL / schema information:** Table names, column names and data
    types.
2.  **Documentation:** Explanations of business terms, metrics and
    relationships.
3.  **Question-SQL examples:** Representative business questions paired
    with verified SQL.

The exact training methods depend on the installed Vanna version. Use
the corresponding supported API rather than assuming a method from
another version.

### Why domain-specific training matters

Consider the question:

> What is the revenue?

This question is ambiguous. It could mean gross item value, net order
amount or delivered revenue.

A domain-specific training example can teach the system that, in this
project, delivered revenue means the sum of `Total_Amount` for rows
whose `Order_Status` is `Delivered`.

Training examples should be accurate, representative and consistent with
the business definitions used by the analyst.

## 7. SQL Patterns Used in This Project

### 7.1 Filtering with `WHERE`

Use `WHERE` to select rows that satisfy a condition.

``` sql
SELECT *
FROM meesho_sales_table
WHERE Order_Status = 'Delivered';
```

Natural-language question:

> Show all delivered orders.

### 7.2 Counting records with `COUNT`

``` sql
SELECT COUNT(*) AS total_orders
FROM meesho_sales_table;
```

Natural-language question:

> How many records are present in the sales table?

For unique order IDs:

``` sql
SELECT COUNT(DISTINCT Order_ID) AS unique_orders
FROM meesho_sales_table;
```

### 7.3 Aggregating values with `SUM`

``` sql
SELECT
    SUM(Total_Amount) AS total_sales_amount
FROM meesho_sales_table;
```

Natural-language question:

> What is the total sales amount?

For delivered revenue:

``` sql
SELECT
    SUM(Total_Amount) AS delivered_revenue
FROM meesho_sales_table
WHERE Order_Status = 'Delivered';
```

### 7.4 Calculating averages with `AVG`

``` sql
SELECT
    AVG(Total_Amount) AS average_order_amount
FROM meesho_sales_table;
```

Natural-language question:

> What is the average order amount?

### 7.5 Grouping with `GROUP BY`

``` sql
SELECT
    Category,
    SUM(Quantity) AS total_quantity
FROM meesho_sales_table
GROUP BY Category;
```

Natural-language question:

> Show the total quantity sold in each product category.

### 7.6 Sorting with `ORDER BY`

``` sql
SELECT
    Product_Name,
    SUM(Quantity) AS total_quantity
FROM meesho_sales_table
GROUP BY Product_Name
ORDER BY total_quantity DESC;
```

Natural-language question:

> Arrange products from highest to lowest quantity sold.

### 7.7 Limiting results with `LIMIT`

``` sql
SELECT
    Product_Name,
    SUM(Quantity) AS total_quantity
FROM meesho_sales_table
GROUP BY Product_Name
ORDER BY total_quantity DESC
LIMIT 5;
```

Natural-language question:

> Show the top five products by quantity sold.

### 7.8 Filtering groups with `HAVING`

`WHERE` filters rows before grouping. `HAVING` filters grouped results.

``` sql
SELECT
    Customer_City,
    COUNT(*) AS total_orders
FROM meesho_sales_table
GROUP BY Customer_City
HAVING COUNT(*) > 10
ORDER BY total_orders DESC;
```

Natural-language question:

> Show cities with more than ten order records.

The number `10` is an example threshold. Change it if the business
question specifies a different threshold.

### 7.9 Conditional aggregation

``` sql
SELECT
    Order_Status,
    COUNT(*) AS order_count
FROM meesho_sales_table
GROUP BY Order_Status
ORDER BY order_count DESC;
```

Natural-language question:

> How many orders are there for each order status?

### 7.10 Percentage calculation

``` sql
SELECT
    100.0 * SUM(
        CASE WHEN Order_Status = 'Cancelled' THEN 1 ELSE 0 END
    ) / NULLIF(COUNT(*), 0) AS cancellation_percentage
FROM meesho_sales_table;
```

Natural-language question:

> What percentage of order records are cancelled?

If the dataset contains multiple rows per order, adapt the calculation
to count distinct order IDs consistently.

## 8. Five Core Vanna Training Examples

The W6D2 lesson requires at least five example Q&A pairs. The following
are candidate examples for this dataset. First confirm the table and
column names and run each SQL query manually. Train Vanna only with
verified examples.

### Example 1 --- Total order records

**Question:** How many order records are present in the sales table?

``` sql
SELECT COUNT(*) AS total_orders
FROM meesho_sales_table;
```

**Concept:** `COUNT(*)` counts all rows in the table.

### Example 2 --- Delivered revenue

**Question:** What is the total delivered revenue?

``` sql
SELECT
    SUM(Total_Amount) AS delivered_revenue
FROM meesho_sales_table
WHERE Order_Status = 'Delivered';
```

**Concept:** `SUM()` adds the amount values, while `WHERE` restricts the
calculation to delivered rows.

### Example 3 --- Quantity by category

**Question:** What is the total quantity sold for each product category?

``` sql
SELECT
    Category,
    SUM(Quantity) AS total_quantity
FROM meesho_sales_table
GROUP BY Category
ORDER BY total_quantity DESC;
```

**Concept:** `GROUP BY` creates one result group per category.

### Example 4 --- Orders by city

**Question:** Which customer cities have the highest number of order
records?

``` sql
SELECT
    Customer_City,
    COUNT(*) AS total_orders
FROM meesho_sales_table
GROUP BY Customer_City
ORDER BY total_orders DESC;
```

**Concept:** Group records by city, count each group and sort from
highest to lowest.

### Example 5 --- Most-used payment mode

**Question:** Which payment mode is used most frequently?

``` sql
SELECT
    Payment_Mode,
    COUNT(*) AS order_count
FROM meesho_sales_table
GROUP BY Payment_Mode
ORDER BY order_count DESC
LIMIT 1;
```

**Concept:** Group by payment mode, count records, sort and return the
first row.

> These are candidate training examples, not proof that training has
> already run. If one row is not one order, adjust order-count examples
> to use `COUNT(DISTINCT Order_ID)`.

## 9. Ten Natural-Language Test Questions

After training Vanna, test at least ten questions. Do not assume the
generated SQL is correct just because it runs.

  ------------------------------------------------------------------------
                           No. Natural-language      Main SQL concepts
                               question              
  ---------------------------- --------------------- ---------------------
                             1 How many total order  `COUNT`
                               records are in the    
                               sales table?          

                             2 What is the total     `SUM`, `WHERE`
                               delivered revenue?    

                             3 What is the average   `AVG`, `WHERE`
                               amount of delivered   
                               orders?               

                             4 Which product         `SUM`, `GROUP BY`,
                               category has the      `ORDER BY`, `LIMIT`
                               highest delivered     
                               revenue?              

                             5 Show the top five     `SUM`, `GROUP BY`,
                               products by total     `ORDER BY`, `LIMIT`
                               quantity sold.        

                             6 Which customer city   `COUNT`, `GROUP BY`,
                               has the highest       `ORDER BY`
                               number of orders?     

                             7 Which payment mode is `COUNT`, `GROUP BY`,
                               used most frequently? `LIMIT`

                             8 Show the number of    `COUNT`, `GROUP BY`
                               orders for each order 
                               status.               

                             9 What percentage of    `CASE`, aggregation,
                               orders are cancelled? division

                            10 Show monthly          Date grouping, `SUM`,
                               delivered revenue.    `WHERE`
  ------------------------------------------------------------------------

For question 10, confirm the date range and the SQL date function
supported by your database. Do not assume the dataset contains records
for a particular year.

### Manual SQL verification process

For every question:

1.  Enter the natural-language question into the Vanna interface or test
    script.
2.  Capture the SQL generated by Vanna.
3.  Check table and column names against the real schema.
4.  Review filters, joins, aggregation, grouping and sorting.
5.  Check that the SQL answers the actual business question.
6.  Execute only after it passes the application's SQL safety checks.
7.  Compare its result with an independently written SQL query.
8.  Record the outcome as Pass or Fail and explain any mismatch.

  --------------------------------------------------------------------------
  Test           SQL valid?     Business logic Result         Status
                                correct?       verified?      
  -------------- -------------- -------------- -------------- --------------
  1--10          To verify      To verify      To verify      Pending

  --------------------------------------------------------------------------

Update this table with individual test results when testing is complete.
Do not mark untested queries as passed.

## 10. Application Workflow

``` text
                 USER
                   |
                   v
           Flask Dashboard
                   |
                   v
          JavaScript fetch()
                   |
                   v
          POST /cia/sql-analyst
                   |
                   v
          Flask Analysis Route
                   |
                   v
             Vanna AI
                   |
          +--------+--------+
          |                 |
          v                 v
    Schema Context     Training Examples
          |                 |
          +--------+--------+
                   |
                   v
          Natural Language Question
                   |
                   v
             SQL Generation
                   |
                   v
          SQL Validation / Review
                   |
                   v
          Restricted MySQL Access
                   |
                   v
             Query Result
                   |
                   v
          JSON API Response
                   |
                   v
          Dashboard Display
```

### Workflow explanation

1.  The user enters a business question.
2.  JavaScript sends the question to the Flask API.
3.  Flask validates the request.
4.  The Vanna service uses the available schema and training context.
5.  Vanna generates a candidate SQL query.
6.  The application validates the SQL and applies safety restrictions.
7.  If approved, the query is executed using a restricted database
    account.
8.  Flask returns a structured response.
9.  The dashboard displays the generated SQL and result or an error.

The diagram represents the intended architecture. Actual execution must
follow the safeguards described in the security section.

## 11. Flask CIA API Endpoint

The lesson requires exposing the feature through:

``` http
POST /cia/sql-analyst
Content-Type: application/json
```

### Example request

``` json
{
  "question": "What is the total delivered revenue?"
}
```

### Expected route responsibilities

1.  Accept a JSON request.
2.  Check that `question` is present and is not empty.
3.  Send the question to the Vanna SQL-generation service.
4.  Validate the generated SQL before execution.
5.  Execute only approved read-only SQL if execution is implemented.
6.  Return the question, generated SQL, result and status.
7.  Handle invalid requests, Vanna errors, database errors and timeouts.

### Illustrative response

``` json
{
  "question": "What is the total delivered revenue?",
  "sql": "SELECT SUM(Total_Amount) AS delivered_revenue FROM meesho_sales_table WHERE Order_Status = 'Delivered'",
  "result": "Replace with the actual database result",
  "status": "success"
}
```

This is an example response structure, not a real result from the
database.

### Test using PowerShell

Start the Flask application and run:

``` powershell
$body = @{
    question = "What is the total delivered revenue?"
} | ConvertTo-Json

Invoke-RestMethod `
    -Uri "http://127.0.0.1:5000/cia/sql-analyst" `
    -Method Post `
    -ContentType "application/json" `
    -Body $body
```

The endpoint is verified only when a real request returns the expected
response and the SQL/result have been checked.

## 12. Suggested Project Structure

Use the structure that matches the files actually present in your
repository. This is a suggested organization for the W6D2 feature.

``` text
AI_Powered_SQL_Analysis/
│
├── app.py
├── config.py
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
│
├── database/
│   ├── __init__.py
│   ├── db_connection.py
│   └── schema.py
│
├── vanna_ai/
│   ├── __init__.py
│   ├── vanna_setup.py
│   ├── training.py
│   └── sql_generator.py
│
├── routes/
│   ├── __init__.py
│   └── analysis.py
│
├── templates/
│   ├── base.html
│   ├── index.html
│   └── dashboard.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── scripts.js
│
└── tests/
    ├── __init__.py
    └── test_queries.py
```

### File responsibilities

  -----------------------------------------------------------------------
  File                                Responsibility
  ----------------------------------- -----------------------------------
  `app.py`                            Creates the Flask application and
                                      registers routes

  `config.py`                         Loads application, database and
                                      model configuration

  `requirements.txt`                  Lists project dependencies

  `.env`                              Stores local credentials and
                                      settings; do not commit

  `.env.example`                      Shows required variable names with
                                      placeholder values

  `database/db_connection.py`         Creates and manages the SQLAlchemy
                                      database connection

  `database/schema.py`                Reads table and column metadata

  `vanna_ai/vanna_setup.py`           Configures Vanna and its supported
                                      model/database interfaces

  `vanna_ai/training.py`              Stores schema context and verified
                                      training examples

  `vanna_ai/sql_generator.py`         Accepts a question and generates
                                      candidate SQL

  `routes/analysis.py`                Defines the API endpoint

  `templates/`                        Contains Flask HTML templates

  `static/css/style.css`              Contains dashboard styling

  `static/js/scripts.js`              Sends questions and displays
                                      responses

  `tests/test_queries.py`             Runs and records natural-language
                                      query tests
  -----------------------------------------------------------------------

## 13. Environment Configuration

Create a `.env` file in the project root and use your own local values.

``` env
# Flask
SECRET_KEY=replace_with_a_random_secret
FLASK_DEBUG=True
FLASK_HOST=127.0.0.1
FLASK_PORT=5000

# MySQL
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_HOST=localhost
DB_PORT=3306
DB_NAME=meesho_db
DB_TABLE=meesho_sales_table

# Ollama
OLLAMA_MODEL=gemma3:4b
OLLAMA_HOST=http://localhost:11434
```

Create `.env.example` with placeholder values only. Never commit `.env`,
passwords, tokens or API keys.

### Check Ollama

``` powershell
ollama list
ollama pull gemma3:4b
```

If the model is already installed, the pull command may not be
necessary. Confirm that Ollama is running and accessible before testing
Vanna.

## 14. Environment Setup

The following commands assume Windows PowerShell and Python 3.11.

### Step 1 --- Open the project directory

``` powershell
cd path\to\AI_Powered_SQL_Analysis
```

### Step 2 --- Create a virtual environment

``` powershell
py -3.11 -m venv venv
```

### Step 3 --- Activate it

``` powershell
.\venv\Scripts\Activate.ps1
```

### Step 4 --- Install dependencies

``` powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Step 5 --- Verify Vanna version

``` powershell
python -m pip show vanna
```

Use the documentation and API for the installed version. Do not mix
imports or code examples from incompatible Vanna releases.

### Step 6 --- Check database and model

-   Confirm MySQL is running.
-   Confirm `meesho_db` exists.
-   Confirm `meesho_sales_table` exists.
-   Inspect the real table columns and data types.
-   Confirm Ollama is running.
-   Confirm `gemma3:4b` is available.

## 15. SQL Validation and Safety

AI-generated SQL is untrusted until checked. A query may be
syntactically valid but still calculate the wrong metric or access data
it should not access.

Recommended safeguards:

1.  Use a dedicated MySQL account with read-only permissions.
2.  Permit only the SQL operations required for analysis, normally
    `SELECT`.
3.  Reject multiple statements and data-changing statements.
4.  Restrict accessible databases, tables and columns.
5.  Apply query timeouts and sensible row limits.
6.  Validate SQL structure rather than checking only whether it begins
    with `SELECT`.
7.  Avoid exposing passwords, environment variables or stack traces in
    API responses.
8.  Handle invalid SQL and database errors safely.
9.  Avoid logging sensitive customer information.
10. Manually verify important business metrics.

A read-only database account is an important additional layer of
protection. Application-side validation should not be the only security
control.

## 16. Common Mistakes and Troubleshooting

  -----------------------------------------------------------------------
  Problem                             What to check
  ----------------------------------- -----------------------------------
  `ModuleNotFoundError`               Activate the correct virtual
                                      environment and install
                                      dependencies

  MySQL connection error              Check MySQL service, host, port,
                                      username and password

  Unknown database                    Confirm `meesho_db` exists

  Table not found                     Confirm the exact table name

  Unknown column                      Inspect the real schema; column
                                      names may differ

  Vanna import error                  Check `pip show vanna` and use
                                      documentation for that version

  Ollama connection error             Start Ollama and check
                                      `OLLAMA_HOST`

  Model not found                     Run `ollama list` and pull the
                                      configured model

  Generated SQL has wrong columns     Supply accurate schema context and
                                      inspect training examples

  SQL runs but answer is wrong        Check filters, aggregation,
                                      grouping, date logic and business
                                      definitions

  Incorrect order count               Confirm whether to use `COUNT(*)`
                                      or `COUNT(DISTINCT Order_ID)`

  API returns 404                     Check the Flask Blueprint prefix
                                      and route path

  API returns 500                     Inspect the server-side traceback;
                                      do not expose it to users

  Slow response                       Check local model performance,
                                      query complexity and database
                                      execution time
  -----------------------------------------------------------------------

## 17. Git Workflow --- W6D2

The lesson requires this feature branch format:

``` text
feat/w6d2-3m-[name]
```

For this project:

``` powershell
git checkout -b feat/w6d2-3m-abraralam
```

Check the branch and working tree:

``` powershell
git branch
git status
```

### Suggested commit 1 --- Vanna training

After implementing and testing the schema context and five training
examples:

``` powershell
git add vanna_ai/ database/
git commit -m "feat: add domain-specific Vanna SQL training"
```

### Suggested commit 2 --- Tests and documentation

After adding query tests and updating the README:

``` powershell
git add tests/ README.md
git commit -m "test: add NL-to-SQL validation cases and documentation"
```

Only stage files that exist and are intended for the commit. Never stage
`.env`, virtual environments or local secrets.

### Rebase and push

As required by the lesson:

``` powershell
git fetch upstream
git rebase upstream/main
```

Resolve conflicts if any, rerun tests, then push:

``` powershell
git push -u origin feat/w6d2-3m-abraralam
```

If the branch was already pushed before rebasing, inspect the remote
state. Use `--force-with-lease` only when necessary and appropriate.

## 18. CIA Review and Evidence

The W6D2 lesson requires:

-   CIA Full Stack / Role Mentor Mode code review before committing.
-   At least two CIA interactions logged for evaluation.
-   At least two meaningful commits before end of day.
-   A pushed feature branch.
-   Evidence such as screenshots, test output or a design file.
-   A README progress note.

### Evidence to capture

1.  MySQL connection success.
2.  Actual database schema output.
3.  Vanna configuration output.
4.  Five verified training examples.
5.  Ten natural-language questions and generated SQL.
6.  Manual SQL verification results.
7.  Successful `POST /cia/sql-analyst` request and response.
8.  Dashboard screenshot, if the dashboard is part of the
    implementation.
9.  Git branch, commits and push output.
10. CIA review and interaction evidence.

Do not claim that evidence exists until it has actually been captured.

## 19. Viva Questions and Answers

### Q1. How does Vanna learn your database schema?

Vanna receives schema context, such as table definitions, column names
and data types. This helps it understand which tables and columns are
available when generating SQL. The exact method used to provide schema
context depends on the installed Vanna version.

### Q2. Why do we train Vanna with question-SQL examples?

Examples show Vanna how business questions should map to SQL for the
specific database. They help communicate table and column usage,
filters, aggregations and business definitions. Examples should be
manually checked before training.

### Q3. What are domain-specific SQL patterns?

They are reusable SQL structures that answer questions from a particular
business domain. For sales data, examples include delivered revenue,
sales by category, orders by city, payment-mode counts and cancellation
percentage.

### Q4. What are the risks of running AI-generated SQL in production?

Generated SQL may contain incorrect business logic, reference
nonexistent columns, expose restricted data, run expensive queries or
attempt unsafe operations. Use restricted permissions, SQL validation,
query limits, monitoring and human review.

### Q5. How would you validate Vanna-generated queries before execution?

First check the table and column names. Then inspect filters, joins,
grouping, aggregation, sorting and limits. Confirm that the SQL matches
the business definition. Run only approved read-only queries with a
restricted database account and compare important results against
independently written SQL.

### Q6. What is the difference between `WHERE` and `HAVING`?

`WHERE` filters individual rows before grouping. `HAVING` filters
grouped results after `GROUP BY`.

### Q7. What is the difference between `COUNT(*)` and `COUNT(DISTINCT Order_ID)`?

`COUNT(*)` counts rows. `COUNT(DISTINCT Order_ID)` counts unique,
non-null order IDs. The correct choice depends on whether one row
represents one order or one order item.

### Q8. Why is `GROUP BY` used?

`GROUP BY` combines rows with the same value in one or more columns so
aggregate functions can calculate values for each group. For example, it
can calculate total quantity for each product category.

### Q9. Why should delivered revenue include a status filter?

Without the status filter, the sum may include cancelled, pending or
shipped orders. If the business definition is delivered revenue, filter
to `Order_Status = 'Delivered'`.

### Q10. Why is manual verification still required after training?

Training provides context; it does not guarantee that every generated
query is correct. A query can execute successfully and still answer the
wrong question. Manual verification checks both SQL logic and business
meaning.

## 20. W6D2 Completion Checklist

Update the checklist only after completing each task.

-   [ ] Create and activate the Python virtual environment.
-   [ ] Install project dependencies.
-   [ ] Confirm the installed Vanna version.
-   [ ] Confirm Ollama and the configured model are available.
-   [ ] Connect to the MySQL database.
-   [ ] Inspect the actual database schema.
-   [ ] Configure Vanna with a supported model and database interface.
-   [ ] Provide schema context to Vanna.
-   [ ] Prepare five domain-specific question-SQL examples.
-   [ ] Run and verify all five SQL examples manually.
-   [ ] Train Vanna with the five verified examples.
-   [ ] Test ten natural-language questions.
-   [ ] Review generated SQL for every test.
-   [ ] Compare important results with independently written SQL.
-   [ ] Expose `POST /cia/sql-analyst`.
-   [ ] Test the API end-to-end.
-   [ ] Capture screenshots or terminal test output.
-   [ ] Complete CIA code review.
-   [ ] Log at least two CIA interactions.
-   [ ] Update this README with actual progress.
-   [ ] Create at least two meaningful commits.
-   [ ] Rebase on `upstream/main`.
-   [ ] Push the feature branch.

## 21. README Progress Note

Update this section at the end of the day with what was actually
completed.

**Work completed:**\
`[Describe the Vanna setup, schema context and training examples implemented.]`

**Tools / technologies used:**\
`Python, Vanna AI, Ollama, MySQL, SQLAlchemy, Flask, Git and GitHub — keep only tools actually used.`

**Challenges / blockers:**\
`[Describe real errors or issues and how they were resolved. If there were no blockers, say so.]`

**Testing evidence:**\
`[Add the location or description of the five training checks, ten NL query tests and API test output.]`

**Git branch:**\
`feat/w6d2-3m-abraralam`

**Commits:**\
`[Add actual commit hashes and messages after committing.]`

## 22. Conclusion

W6D2 focuses on teaching Vanna how to generate SQL that matches the
business language and structure of a sales database. Schema context
explains what data is available, while verified question-SQL examples
demonstrate how business questions should be translated into SQL
patterns.

The main takeaway is that **training improves context, but it does not
guarantee correctness**. Reliable NL-to-SQL analysis still requires
clear business definitions, manual SQL verification, restricted database
permissions and safe query execution.

------------------------------------------------------------------------

**Internship:** Cynaris Solutions Pvt. Ltd.\
**Program:** Data Analyst Internship\
**Assignment:** Week 6 --- Day 2\
**Topic:** Vanna Training --- Custom SQL Patterns for Domain Data

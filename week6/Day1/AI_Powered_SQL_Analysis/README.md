# Meesho AI-Powered SQL Analysis

**Natural Language to SQL using Vanna AI, Ollama, MySQL and Flask**

  Project Detail   Information
  ---------------- --------------------------------------------------
  Organization     Cynaris Solutions Pvt. Ltd.
  Program          Data Analyst Internship
  Role             Data Analyst Intern
  Week / Day       Week 6 / Day 1
  Lesson           W6D1: Vanna Setup --- NL to SQL on Real Database
  Project          Meesho AI-Powered SQL Analysis
  Database         MySQL --- `meesho_db`
  Main table       `meesho_sales_table`
  Local LLM        Ollama --- `gemma3:4b`
  Backend          Python and Flask

> **Project status:** This README describes the intended implementation
> and project workflow. Mark a feature as complete only after it has
> been run and verified locally. Vanna APIs can differ between package
> versions, so the integration code must be checked against the
> installed Vanna version.

------------------------------------------------------------------------

## 1. Project Overview
AI-Powered SQL Analysis is a learning project that explores how
users can query a relational database using everyday English instead of
writing SQL manually.

The application is designed to connect a MySQL sales database to Vanna
AI. A user enters a question such as:

> Which product category generates the highest delivered revenue?

The intended workflow is:

1.  The user enters a natural-language question in the web dashboard.
2.  The Flask application receives the question.
3.  The Vanna AI layer uses database schema information and trained
    examples to generate SQL.
4.  The generated SQL is reviewed and, where the application supports it
    safely, executed against MySQL.
5.  The application returns the SQL and/or query result to the user.

The project demonstrates a Natural Language to SQL (NL-to-SQL) workflow.
It is a learning prototype, not a production-ready autonomous database
agent.

## 2. Problem Statement

Business users and analysts may understand business questions but may
not know the SQL required to answer them. This project explores an
interface that translates plain-language questions into SQL for a known
sales database.

It aims to:

-   Reduce the amount of SQL a user must write for routine questions.
-   Make sales data easier to explore.
-   Use database schema and example question-SQL pairs as context for
    SQL generation.
-   Provide a simple web interface for asking questions.
-   Demonstrate how an AI-assisted analytics workflow can be connected
    to a real database.

AI-generated SQL can be incorrect or unsafe. Generated statements must
be validated, and database access should be restricted.

## 3. Goals and Learning Objectives

### Project goals

1.  Set up Vanna AI with a supported LLM integration.
2.  Connect the application to the MySQL database.
3.  provide schema information to the NL-to-SQL system.
4.  Train the system with five example question-SQL pairs.
5.  Test ten natural-language questions.
6.  Manually verify generated SQL against the actual database.
7.  Expose the feature through `POST /cia/sql-analyst`.
8.  Build a Flask home page and database dashboard.
9.  Document the implementation, test evidence and limitations.

### Learning objectives

-   Understand the purpose of NL-to-SQL systems.
-   Understand the role of schema context and training examples.
-   Connect Python applications to MySQL.
-   Organize a Flask application using routes and templates.
-   Test AI-generated SQL instead of trusting it blindly.
-   Use Git branches, commits, rebase and push for project delivery.

## 4. Technology Stack and Roles

  -----------------------------------------------------------------------
  Technology                          Role in this project
  ----------------------------------- -----------------------------------
  Python 3.11                         Main programming language

  Vanna AI                            NL-to-SQL orchestration and SQL
                                      generation

  Ollama                              Local model serving

  `gemma3:4b`                         Configured local language model

  MySQL                               Stores the sales data

  SQLAlchemy                          Python database connectivity and
                                      inspection

  PyMySQL                             MySQL driver for SQLAlchemy

  Flask                               Web application and API

  HTML                                Page structure

  Bootstrap 5                         Responsive UI components

  CSS                                 Custom application styling

  JavaScript                          Sends dashboard questions to the
                                      Flask endpoint and displays
                                      responses

  pandas                              CSV loading and dataset inspection

  python-dotenv                       Loads configuration from `.env`

  Git and GitHub                      Version control and project hosting

  VS Code                             Development environment
  -----------------------------------------------------------------------

### Hardware and model note

The project is configured to use the local Ollama model `gemma3:4b`.
Local inference speed and memory use depend on the computer and other
running applications. A cloud model may have different privacy,
availability and cost implications; do not send confidential business
data to an external model without authorization.

## 5. Dataset and Database

### Dataset

-   CSV file: `meesho_sales_data.csv`
-   SQL export file: `meesho_sales.sql`
-   Database name: `meesho_db`
-   Main table: `meesho_sales_table`

The sample data shared for this project contains the following 15
columns:

  -----------------------------------------------------------------------
  Column                              Description
  ----------------------------------- -----------------------------------
  `Order_ID`                          Unique order identifier

  `Order_Date`                        Date the order was placed

  `Customer_ID`                       Customer identifier

  `Customer_City`                     Customer's city

  `Category`                          Product category

  `Product_Name`                      Product name

  `Size`                              Product size

  `Quantity`                          Number of units in the order

  `Unit_Price`                        Price per unit

  `Discount_Percent`                  Discount percentage

  `Discount_Amount`                   Discount amount

  `Total_Amount`                      Order amount after discount, based
                                      on the supplied sample

  `Payment_Mode`                      Payment method

  `Order_Status`                      Current order status

  `Seller_ID`                         Seller identifier
  -----------------------------------------------------------------------

**Important:** The actual database schema is the source of truth.
Confirm column names and data types with MySQL before training or
testing. The sample rows are not sufficient to establish the complete
dataset's values or distributions.

### Business metric definitions

Use consistent definitions when asking questions and checking results:

-   **Order count:** `COUNT(*)`, unless the business definition requires
    counting distinct `Order_ID`.
-   **Gross item value:** potentially `SUM(Quantity * Unit_Price)`.
-   **Discount amount:** `SUM(Discount_Amount)`.
-   **Net order amount:** `SUM(Total_Amount)`.
-   **Average order value:** `AVG(Total_Amount)` at order-row level,
    assuming one row represents one order.
-   **Delivered revenue:** `SUM(Total_Amount)` filtered to
    `Order_Status = 'Delivered'`.
-   **Cancellation rate:** cancelled orders divided by total orders,
    multiplied by 100.

Do not label `SUM(Total_Amount)` as delivered revenue unless cancelled
and non-delivered orders are excluded. Confirm whether each row
represents one complete order before using order-level calculations.

## 6. Application Workflow

``` text
                         USER
                           |
                           v
                Flask Web Dashboard
                    /dashboard
                           |
                           v
                static/js/scripts.js
                           |
                  POST /cia/sql-analyst
                           |
                           v
                  Flask Analysis Route
                    routes/analysis.py
                           |
                           v
                     Vanna AI Layer
                    vanna_ai/
                           |
             +-------------+-------------+
             |                           |
             v                           v
       Ollama LLM                  Schema / Training
       gemma3:4b                   Context and examples
             |                           |
             +-------------+-------------+
                           |
                           v
                    SQL Generation
                           |
                 Validation / Review
                           |
                           v
                  MySQL: meesho_db
                           |
                           v
             meesho_sales_table
                           |
                           v
                 SQL Result / Response
                           |
                           v
                  Flask JSON Response
                           |
                           v
                  Dashboard UI Display
```

This diagram describes the intended flow. The actual implementation must
ensure that SQL validation and safe execution occur before a generated
query reaches the database.

### Step-by-step workflow

1.  **Load the dataset:** Read the CSV and inspect its rows, columns and
    data types.
2.  **Prepare the database:** Create or select `meesho_db` and load the
    data into `meesho_sales_table`.
3.  **Connect to MySQL:** Configure SQLAlchemy and PyMySQL using
    environment variables.
4.  **Inspect the schema:** Retrieve table and column metadata from the
    connected database.
5.  **Set up Vanna:** Configure the installed Vanna version with a
    supported LLM and SQL runner.
6.  **Train Vanna:** Provide schema context and five representative
    question-SQL examples using the API supported by the installed
    version.
7.  **Generate SQL:** Submit natural-language questions to Vanna.
8.  **Verify SQL:** Review generated SQL, execute approved read-only
    statements and compare results with manually written SQL.
9.  **Expose the API:** Make the feature available through
    `POST /cia/sql-analyst`.
10. **Connect the frontend:** Use JavaScript `fetch()` to send the
    question and display the API response.
11. **Test and document:** Save test outputs, note failures, update the
    README and commit the work.

## 7. Project Structure

The following is the intended structure based on the files created for
this project. Add `__init__.py` files where Python package imports
require them.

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
├── meesho_sales_data.csv
├── meesho_sales.sql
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

### Responsibility of each file

  -----------------------------------------------------------------------
  File                                Responsibility
  ----------------------------------- -----------------------------------
  `app.py`                            Creates the Flask app, registers
                                      routes and renders pages

  `config.py`                         Centralizes environment-based
                                      application, database and Ollama
                                      settings

  `requirements.txt`                  Lists Python dependencies

  `.env`                              Holds local secrets and
                                      configuration; never commit it

  `.env.example`                      Documents required environment
                                      variable names without real secrets

  `database/db_connection.py`         Creates the SQLAlchemy engine and
                                      provides database connection
                                      helpers

  `database/schema.py`                Inspects database tables and
                                      columns

  `vanna_ai/vanna_setup.py`           Configures Vanna, the LLM, SQL
                                      runner, tools and memory as
                                      supported by the installed version

  `vanna_ai/training.py`              Supplies schema context and five
                                      example question-SQL pairs

  `vanna_ai/sql_generator.py`         Accepts a question and coordinates
                                      SQL generation

  `routes/analysis.py`                Defines the `/sql-analyst` route
                                      under the `/cia` blueprint prefix

  `templates/base.html`               Shared page layout, navigation and
                                      footer

  `templates/index.html`              Home page and project introduction

  `templates/dashboard.html`          Database information, sample
                                      records and question interface

  `static/css/style.css`              Custom frontend styling

  `static/js/scripts.js`              Sends questions to the Flask
                                      endpoint and displays responses

  `tests/test_queries.py`             Runs the ten NL-to-SQL test
                                      questions
  -----------------------------------------------------------------------

## 8. Configuration

Create a local `.env` file in the project root. Use your own MySQL
credentials.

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
passwords, API keys or other secrets.

### Ollama setup

Install and start Ollama, then pull the configured model if it is not
already available:

``` powershell
ollama pull gemma3:4b
ollama list
```

Confirm that the Ollama service is reachable at the configured host
before testing the Vanna integration.

## 9. Environment Setup

The commands below assume Windows PowerShell and Python 3.11.

### Step 1: Open the project folder

``` powershell
cd path\to\AI_Powered_SQL_Analysis
```

### Step 2: Create a virtual environment

``` powershell
py -3.11 -m venv venv
```

### Step 3: Activate it

``` powershell
.\venv\Scripts\Activate.ps1
```

### Step 4: Install dependencies

``` powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Step 5: Check the installed Vanna version

``` powershell
pip show vanna
```

Vanna's APIs and integrations can vary across releases. Confirm the
installed version and follow its matching documentation before relying
on imports, constructors, training methods or response formats. Do not
assume code written for one major version works unchanged with another.

### Step 6: Verify MySQL connectivity

Run the database connection test provided by `database/db_connection.py`
or a dedicated test script. Confirm that the selected database and table
exist before running the application.

## 10. Vanna Setup and Training Concepts

### What is Vanna AI?

Vanna is an AI framework for generating SQL from natural-language
questions. It can use database schema information and example
question-SQL pairs to provide context for SQL generation.

### What is NL-to-SQL?

Natural Language to SQL is the process of translating a human-language
question into a SQL statement.

Example:

**Question:**

> How many orders are present in the sales table?

**Possible SQL:**

``` sql
SELECT COUNT(*) AS total_orders
FROM meesho_sales_table;
```

### Why provide schema information?

Schema context tells the model which tables and columns exist and how
they are named. Without accurate schema information, a model may invent
table or column names.

### Why train with question-SQL examples?

Examples demonstrate the expected relationship between a business
question and a valid SQL query. They can help the model follow the
database's naming conventions and business definitions.

### Five example training pairs

Use these as candidate examples after confirming the schema and business
definitions. Adapt them if the actual table structure or desired metric
differs.

  ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  No.                     Example question        SQL pattern
  ----------------------- ----------------------- ---------------------------------------------------------------------------------------------------------------------------------
  1                       How many orders are in  `SELECT COUNT(*) AS total_orders FROM meesho_sales_table;`
                          the sales table?        

  2                       What is the total       `SELECT SUM(Total_Amount) AS delivered_revenue FROM meesho_sales_table WHERE Order_Status = 'Delivered';`
                          delivered revenue?      

  3                       What is the total       `SELECT Category, SUM(Quantity) AS total_quantity FROM meesho_sales_table GROUP BY Category ORDER BY total_quantity DESC;`
                          quantity sold by        
                          product category?       

  4                       Which cities have the   `SELECT Customer_City, COUNT(*) AS total_orders FROM meesho_sales_table GROUP BY Customer_City ORDER BY total_orders DESC;`
                          most orders?            

  5                       Which payment mode is   `SELECT Payment_Mode, COUNT(*) AS order_count FROM meesho_sales_table GROUP BY Payment_Mode ORDER BY order_count DESC LIMIT 1;`
                          used most often?        
  ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

These are example SQL patterns, not evidence that Vanna has already been
trained. Run each query against MySQL and check its result before using
it as a training example.

## 11. Natural-Language Query Test Plan

The W6D1 task requires testing ten natural-language questions and
manually verifying SQL correctness.

Suggested test questions based on the 15 supplied columns:

1.  How many total orders are present in the sales table?
2.  What is the total delivered revenue?
3.  What is the average order amount for delivered orders?
4.  Which product category generates the highest delivered revenue?
5.  Show the top five products by total quantity sold.
6.  Which city has the highest number of orders?
7.  Which payment mode is used most frequently?
8.  How many orders are delivered, shipped and cancelled?
9.  What percentage of orders are cancelled?
10. Show monthly delivered revenue for 2026.

### Manual verification checklist

For every test question:

-   Record the original natural-language question.
-   Save the SQL generated by Vanna.
-   Check that table and column names exist.
-   Check filters, grouping, aggregation and sorting.
-   Execute the approved SQL in MySQL.
-   Write an independently prepared expected SQL query where practical.
-   Compare the results.
-   Mark the test as Pass or Fail and explain any mismatch.

Suggested test record:

  Test   Question                         SQL valid?   Result matches?   Status / Notes
  ------ -------------------------------- ------------ ----------------- ----------------
  1      Total orders                     To verify    To verify         Pending
  2      Delivered revenue                To verify    To verify         Pending
  3      Average delivered order amount   To verify    To verify         Pending
  4      Highest-revenue category         To verify    To verify         Pending
  5      Top five products by quantity    To verify    To verify         Pending
  6      Orders by city                   To verify    To verify         Pending
  7      Most-used payment mode           To verify    To verify         Pending
  8      Orders by status                 To verify    To verify         Pending
  9      Cancellation percentage          To verify    To verify         Pending
  10     Monthly delivered revenue        To verify    To verify         Pending

Do not mark tests as passed until the SQL and result have actually been
checked.

## 12. Flask API --- CIA Endpoint

The required endpoint is:

``` http
POST /cia/sql-analyst
Content-Type: application/json
```

Example request:

``` json
{
  "question": "What is the total delivered revenue?"
}
```

The route should:

1.  Check that the request contains a non-empty question.
2.  Pass the question to the SQL-generation service.
3.  Validate the generated SQL before any execution.
4.  Execute only approved, read-only SQL through a restricted database
    account if execution is part of the implementation.
5.  Return a structured JSON response.
6.  Handle invalid input, model errors, database errors and timeouts.

Example response shape (illustrative only):

``` json
{
  "question": "What is the total delivered revenue?",
  "sql": "SELECT SUM(Total_Amount) AS delivered_revenue FROM meesho_sales_table WHERE Order_Status = 'Delivered'",
  "result": "Example response; replace with the actual database result",
  "status": "success"
}
```

The response above is a format example, not a real query result.

### Test the endpoint with PowerShell

Start the Flask application, then run:

``` powershell
$body = @{
    question = "How many total orders are present?"
} | ConvertTo-Json

Invoke-RestMethod `
    -Uri "http://127.0.0.1:5000/cia/sql-analyst" `
    -Method Post `
    -ContentType "application/json" `
    -Body $body
```

The endpoint is considered integrated only after a real request returns
the expected structured response.

## 13. Frontend Pages

### Home page --- `/`

The home page introduces the Meesho AI SQL Analyst and links to the
dashboard.

### Dashboard --- `/dashboard`

The dashboard is intended to display:

-   Total number of records.
-   Total number of columns.
-   Available database tables.
-   Table schema and data types.
-   A small sample of database records.
-   A natural-language question form.
-   The API response or an error message.

### Static assets

-   `static/css/style.css` contains the application's custom styles.
-   `static/js/scripts.js` submits the question to `/cia/sql-analyst`
    and displays the response.

## 14. Run the Application

Before starting:

-   Activate the Python virtual environment.
-   Confirm MySQL is running.
-   Confirm `meesho_db` and `meesho_sales_table` exist.
-   Confirm `.env` contains the correct local settings.
-   Start Ollama and confirm the configured model is available.
-   Confirm the Vanna integration is compatible with the installed
    package version.

Run:

``` powershell
python app.py
```

Open these local routes:

  Page / Endpoint   URL
  ----------------- -----------------------------------------
  Home              `http://127.0.0.1:5000/`
  Dashboard         `http://127.0.0.1:5000/dashboard`
  Health check      `http://127.0.0.1:5000/health`
  NL-to-SQL API     `http://127.0.0.1:5000/cia/sql-analyst`

## 15. Security and Reliability Considerations

AI-generated SQL must be treated as untrusted input.

Recommended safeguards:

1.  Use a dedicated MySQL user with read-only permissions for NL-to-SQL
    queries.
2.  Allow only `SELECT` statements for this learning use case.
3.  Reject multiple statements and dangerous SQL operations.
4.  Use strict table access rules and query timeouts.
5.  Apply a row limit where appropriate.
6.  Validate identifiers and SQL structure; do not rely only on checking
    whether a query starts with the word `SELECT`.
7.  Avoid exposing database passwords, environment variables or stack
    traces in API responses.
8.  Do not execute arbitrary SQL generated by a model without
    validation.
9.  Log errors and test outcomes without logging secrets or sensitive
    customer data.
10. Verify important business metrics against independently written SQL.

A read-only account and SQL validation are important because a model can
generate a query that is syntactically valid but logically wrong,
excessively expensive or unsafe.

## 16. Common Problems and Troubleshooting

  -----------------------------------------------------------------------
  Problem                             What to check
  ----------------------------------- -----------------------------------
  `ModuleNotFoundError`               Activate the correct virtual
                                      environment and install
                                      `requirements.txt`

  SQLAlchemy connection error         Check MySQL service, host, port,
                                      username and password

  Unknown database                    Create or select `meesho_db`

  Table not found                     Confirm the exact table name
                                      `meesho_sales_table`

  Unknown column                      Inspect the actual table schema and
                                      use exact column names

  Ollama connection error             Start Ollama and verify
                                      `OLLAMA_HOST`

  Model not found                     Run `ollama list` and pull the
                                      configured model if needed

  Vanna import error                  Check `pip show vanna` and use
                                      documentation for that version

  API returns 404                     Confirm the Blueprint is registered
                                      with prefix `/cia` and the route
                                      path is `/sql-analyst`

  API returns 500                     Inspect the Flask terminal
                                      traceback; do not expose it to
                                      public clients

  Frontend does not show response     Check browser developer tools, the
                                      network request and the JSON
                                      response shape
  -----------------------------------------------------------------------

## 17. Git Workflow --- W6D1

The lesson specifies a feature branch in this format:

``` text
feat/w6d1-3m-[name]
```

For this project, the branch name can be:

``` powershell
git checkout -b feat/w6d1-3m-abraralam
```

Check the current branch and working tree:

``` powershell
git branch
git status
```

### Suggested commit 1 --- Core implementation

After reviewing and testing the database, Vanna and Flask changes:

``` powershell
git add app.py config.py database/ vanna_ai/ routes/
git commit -m "feat: add Vanna NL-to-SQL database integration"
```

### Suggested commit 2 --- Frontend, tests and documentation

After checking the frontend, test file and README:

``` powershell
git add templates/ static/ tests/ README.md requirements.txt .gitignore .env.example
git commit -m "docs: add dashboard, NL-to-SQL tests and project guide"
```

Only stage files that exist and are intended for the commit. Never stage
`.env` or local virtual-environment files.

### Rebase on upstream

As required by the lesson:

``` powershell
git fetch upstream
git rebase upstream/main
```

Resolve any conflicts, run the tests again and then push:

``` powershell
git push -u origin feat/w6d1-3m-abraralam
```

If the branch was already pushed before a rebase, inspect the remote
state and use `--force-with-lease` only when appropriate.

## 18. CIA Review and Evidence

The lesson asks for:

-   CIA Full Stack / Role Mentor Mode code review before committing.
-   At least two CIA interactions logged for evaluation.
-   At least two commits before end of day.
-   A pushed feature branch.
-   Evidence such as screenshots, test output or a design file.
-   A README progress note.

Suggested evidence to collect:

1.  Successful MySQL connection output.
2.  Database schema inspection output.
3.  Vanna setup and training output.
4.  Ten test questions with generated SQL.
5.  Manual SQL verification results.
6.  Successful `POST /cia/sql-analyst` request and response.
7.  Home page and dashboard screenshots.
8.  Git branch, commit and push evidence.
9.  CIA code review and interaction evidence.

Do not claim evidence exists until it has been captured.

## 19. Viva Preparation

### Q1. How does PandasAI translate natural language to Pandas code? What happens when it fails?

PandasAI uses an LLM to interpret a natural-language request and
generate code or analytical operations for a DataFrame. The generated
operation is executed by the application. It may fail because the
question is ambiguous, the generated code is invalid, the required
column is missing, the model/API is unavailable or the operation raises
a runtime error. Errors should be handled and important results should
be checked.

### Q2. What are the risks of AI-generated data analysis in production?

-   Incorrect SQL or Python code.
-   Incorrect business logic or metric definitions.
-   Exposure of confidential data.
-   Unsafe or expensive database queries.
-   Hallucinated columns or assumptions.
-   Inconsistent answers.
-   Prompt injection or malicious user input.
-   Dependence on external model availability and cost.

Use permissions, validation, monitoring, query limits, testing and human
review.

### Q3. When would you prefer manual Pandas over PandasAI?

Prefer manual Pandas when the analysis must be precise, repeatable,
performance-sensitive, complex or part of a production pipeline. Manual
code gives the developer direct control over transformations and
calculations. PandasAI is useful for exploratory questions and
interactive analysis, but its output should be verified.

### Additional project viva questions

**What is Vanna AI?**\
Vanna is an AI framework that helps translate natural-language questions
into SQL using model context such as database schema and examples.

**What is NL-to-SQL?**\
It is the process of translating a question written in natural language
into a SQL query.

**Why is schema training important?**\
It gives the model information about real table and column names,
helping it generate queries that match the database.

**What is the role of Ollama?**\
Ollama runs and serves language models locally so an application can
send prompts to a local model endpoint.

**Why use MySQL?**\
MySQL stores structured sales records in tables and supports SQL queries
for filtering, aggregation and analysis.

**Why use Flask?**\
Flask provides HTTP routes and a lightweight way to expose the NL-to-SQL
functionality through a web application.

**Why manually verify generated SQL?**\
A query can run successfully and still answer the wrong business
question. Manual verification checks the logic and result, not only SQL
syntax.

**What is the difference between `COUNT(*)` and
`COUNT(DISTINCT Customer_ID)`?**\
`COUNT(*)` counts rows, while `COUNT(DISTINCT Customer_ID)` counts
unique non-null customer identifiers.

**Why exclude cancelled orders from delivered revenue?**\
Cancelled orders generally should not be counted as delivered revenue.
The metric must follow the agreed business definition.

## 20. Completion Checklist

Update this checklist as each task is actually completed.

-   [ ] Create and activate Python virtual environment.
-   [ ] Install dependencies.
-   [ ] Confirm installed Vanna version and compatible API.
-   [ ] Start Ollama and verify the configured model.
-   [ ] Connect Python to MySQL.
-   [ ] Confirm `meesho_db` and `meesho_sales_table`.
-   [ ] Inspect the real table schema.
-   [ ] Configure Vanna with the supported LLM and SQL runner.
-   [ ] Provide schema context.
-   [ ] Train with five verified question-SQL examples.
-   [ ] Run ten natural-language test questions.
-   [ ] Manually verify generated SQL and results.
-   [ ] Implement and test `POST /cia/sql-analyst`.
-   [ ] Connect the dashboard to the endpoint.
-   [ ] Capture screenshots and test output.
-   [ ] Complete CIA code review and log two interactions.
-   [ ] Update the README with actual progress.
-   [ ] Create at least two meaningful commits.
-   [ ] Rebase on `upstream/main`.
-   [ ] Push the feature branch.

## 21. Conclusion

This project explores a practical NL-to-SQL workflow for a Meesho sales
database. It combines Python, MySQL, Vanna AI, Ollama and Flask to make
database questions accessible through a simple web interface.

The most important lesson is that AI-generated SQL is a starting point,
not automatically a correct answer. Reliable analytics requires accurate
schema context, clear business definitions, SQL validation, controlled
database permissions and manual result verification.

------------------------------------------------------------------------

**Internship:** Cynaris Solutions Pvt. Ltd.\
**Program:** Data Analyst Internship\
**Assignment:** Week 6 --- Day 1\
**Topic:** Vanna Setup --- NL to SQL on Real Database

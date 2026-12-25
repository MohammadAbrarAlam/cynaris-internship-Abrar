# Week 5 — Day 1: PandasAI — Natural Language to DataFrame Operations

Part of the **Cynaris Solutions Pvt. Ltd. — Data Analyst Internship** learning program.

> **Topic:** PandasAI: Natural Language to DataFrame Operations  
> **Week:** 5  
> **Day:** 1  
> **Primary Deliverable:** Working PandasAI application with 10 natural-language queries and a PandasAI vs Manual Pandas comparison.  
> **Tools:** Python, Pandas, PandasAI, Ollama, Gemma 3, Logging, Git and GitHub.

---

## 1. Project Overview

This project explores PandasAI, an AI-powered Python library that allows users to interact with Pandas DataFrames using natural language.

Instead of writing complex Pandas operations manually, users can ask questions in simple English and receive data analysis results.

The project uses an Indian sales dataset to demonstrate natural-language data analysis and compare AI-generated results with traditional Pandas operations.

### Project Workflow

1. Load an Indian sales CSV dataset.
2. Validate and inspect the dataset.
3. Integrate PandasAI with a Large Language Model (LLM).
4. Execute 10 natural-language queries.
5. Perform equivalent analysis using manual Pandas.
6. Compare results for three common questions.
7. Implement error handling and logging.
8. Test project functionality.
9. Save analysis results and comparison reports.
10. Document findings and submit the project through GitHub.

---

## 2. Learning Objectives

After completing this practical, I should be able to:

- Explain PandasAI and its purpose.
- Understand Natural Language Processing (NLP) in data analysis.
- Understand how LLMs interact with Pandas DataFrames.
- Install and configure PandasAI.
- Load and inspect CSV datasets using Pandas.
- Connect PandasAI with a local LLM.
- Execute natural-language queries.
- Perform manual data analysis using Pandas.
- Compare AI-generated results with manual calculations.
- Implement error handling and logging.
- Identify the limitations and risks of AI-generated analysis.
- Document and submit a Python project using Git and GitHub.

---

## 3. Why PandasAI Matters

Traditional data analysis often requires writing Python or SQL queries to retrieve information from datasets.

PandasAI makes data analysis more accessible by allowing users to ask questions in natural language.

### Business Applications

| Business Area | Example Question |
|---|---|
| E-commerce | Which product generates the highest revenue? |
| Retail | What are the total sales this month? |
| Marketing | Which category performs best? |
| Banking | What is the average transaction value? |
| Logistics | Which delivery region has the highest order volume? |
| Customer Analytics | Which city has the highest customer count? |

PandasAI can help analysts explore data faster, but its answers must be validated before business decisions are made.

---

## 4. Core Concepts

### 4.1 What is PandasAI?

PandasAI is a Python library that enables natural-language interaction with Pandas DataFrames using an LLM.

**Example:**

Traditional Pandas:

```python
df.groupby("Category")["Net_Sales"].sum()
```

Natural-language query:

```python
smart_df.chat(
    "Which category generates the highest revenue?"
)
```

### 4.2 Natural Language Processing (NLP)

NLP enables computers to understand and process human language.

Example:

- User question: What are the total sales?
- System interprets the question.
- An LLM generates an appropriate analysis operation.
- The operation is executed against the DataFrame.
- The result is returned to the user.

### 4.3 Large Language Model (LLM)

An LLM is an AI model trained to understand and generate human language.

In this project, Ollama is used to run the local Gemma 3 model.

### 4.4 SmartDataframe

`SmartDataframe` is an interface provided by PandasAI for interacting with a DataFrame using natural-language questions.

Example:

```python
from pandasai import SmartDataframe

smart_df = SmartDataframe(
    df,
    config={
        "llm": llm,
        "verbose": True,
        "save_logs": True
    }
)
```

### 4.5 Error Handling

Error handling helps manage failures such as:

- Missing CSV files.
- Invalid natural-language queries.
- LLM connection failures.
- Missing DataFrame columns.
- Unexpected data formats.

### 4.6 Logging

Logging records application events, successful executions, warnings and errors.

Example:

```python
logging.error("PandasAI query failed")
```

### 4.7 AI vs Traditional Data Analysis

| Feature | PandasAI | Manual Pandas |
|---|---|---|
| Input | Natural language | Python code |
| Coding requirement | Lower for exploration | Requires coding |
| Flexibility | Depends on LLM interpretation | Precise programmatic control |
| Speed | Depends on model and query | Usually fast for defined operations |
| Accuracy | Must be validated | Depends on implementation and data |
| Best use | Exploratory analysis | Reproducible analysis |

---

## 5. Tools and Technologies

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Data manipulation and analysis |
| PandasAI | Natural-language DataFrame operations |
| Ollama | Local LLM runtime |
| Gemma 3 (4B) | Local language model |
| Python Logging | Error tracking and debugging |
| Unittest | Automated testing |
| CSV | Dataset storage |
| VS Code | Development environment |
| Git | Version control |
| GitHub | Code hosting and Pull Requests |

### Installation

Install Python dependencies:

```bash
pip install pandas pandasai python-dotenv
```

Install and configure Ollama separately.

Download the local model:

```bash
ollama pull gemma3:4b
```

Run the model:

```bash
ollama run gemma3:4b
```

**Note:** PandasAI's LLM interface and Ollama configuration depend on the installed library version. Verify the compatible `LocalLLM` configuration before execution.

---

## 6. Dataset Description

**Dataset:** Indian E-Commerce Sales Dataset

**File:** `data/sample_sales.csv`

The dataset is intended to contain sales-related information such as:

| Column | Description |
|---|---|
| Order_ID | Unique order identifier |
| Product | Product name |
| Category | Product category |
| Net_Sales | Net sales amount |
| Quantity | Number of units sold |
| City | Customer city |

Additional columns can be included depending on the actual dataset.

**Important:** The sample dataset must contain the fields required by the analysis scripts. Update column mappings if your actual CSV uses different names.

---

## 7. Project Structure

```text
PandasAI_Natural_Language_Analysis/
│
├── data/
│   └── sample_sales.csv
│
├── src/
│   ├── __init__.py
│   ├── load_data.py
│   ├── pandasai_analysis.py
│   ├── manual_pandas_analysis.py
│   └── error_handler.py
│
├── logs/
│   ├── data_loading.log
│   ├── pandasai_errors.log
│   ├── manual_analysis.log
│   ├── application_errors.log
│   └── main.log
│
├── outputs/
│   ├── analysis_results.txt
│   ├── manual_analysis_results.txt
│   └── comparison_results.txt
│
├── tests/
│   └── test_analysis.py
│
├── screenshots/
│
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

Only files that have actually been created and generated should be included in the final submission.

---

## 8. Implementation Details

### 8.1 Dataset Loading

**File:** `src/load_data.py`

Responsibilities:

- Load the CSV using Pandas.
- Check whether the dataset exists.
- Validate that the dataset is not empty.
- Check for duplicate column names.
- Display the first five records.
- Display dataset shape and columns.
- Identify missing values.
- Generate statistical summaries.

### 8.2 PandasAI Integration

**File:** `src/pandasai_analysis.py`

Responsibilities:

- Initialize the local LLM.
- Connect Ollama with PandasAI.
- Create a SmartDataframe.
- Execute natural-language questions.
- Save query results.
- Log successful and failed queries.

### 8.3 Manual Pandas Analysis

**File:** `src/manual_pandas_analysis.py`

Responsibilities:

- Calculate total sales.
- Identify the top-selling product.
- Calculate category-wise revenue.
- Compare the results with PandasAI.

### 8.4 Error Handling

**File:** `src/error_handler.py`

Responsibilities:

- Record application information.
- Record warning messages.
- Capture exceptions.
- Save error tracebacks.
- Log failed PandasAI queries.
- Support debugging.

### 8.5 Main Application

**File:** `main.py`

The main application integrates:

1. Dataset loading.
2. Dataset inspection.
3. Manual Pandas analysis.
4. PandasAI analysis.
5. Result comparison.
6. Error handling.
7. Output generation.

### 8.6 Automated Testing

**File:** `tests/test_analysis.py`

The testing module validates:

- Dataset availability.
- Dataset columns.
- Column identification.
- Total sales calculation.
- Top-selling product.
- Category-wise sales.
- Missing-column handling.
- Empty dataset validation.

---

## 9. Practical Task 1: Execute 10 Natural-Language Queries

The following questions are used to explore the sales dataset.

| No. | Natural-Language Query |
|---|---|
| 1 | What are the total sales in the dataset? |
| 2 | What is the average sales value? |
| 3 | Which product has the highest sales? |
| 4 | Which category generates the highest revenue? |
| 5 | Which city has the highest sales? |
| 6 | Show the top 5 best-selling products. |
| 7 | What is the total profit? |
| 8 | Which month has the highest revenue? |
| 9 | What is the total number of orders? |
| 10 | Show the sales distribution by category. |

**Note:** Questions about profit, city and month require the corresponding columns in the actual dataset. Query results should be checked against the dataset rather than assumed to be correct.

---

## 10. Practical Task 2: PandasAI vs Manual Pandas Comparison

The lesson requires comparing PandasAI with traditional Pandas for the same three questions.

### Question 1: Total Sales

Manual Pandas:

```python
total_sales = df["Net_Sales"].sum()

print(total_sales)
```

PandasAI:

```python
smart_df.chat(
    "What are the total sales in the dataset?"
)
```

### Question 2: Top-Selling Product

Manual Pandas:

```python
top_product = (
    df.groupby("Product")["Net_Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(1)
)

print(top_product)
```

PandasAI:

```python
smart_df.chat(
    "Which product has the highest sales?"
)
```

### Question 3: Category-Wise Revenue

Manual Pandas:

```python
category_sales = (
    df.groupby("Category")["Net_Sales"]
    .sum()
    .sort_values(ascending=False)
)

print(category_sales)
```

PandasAI:

```python
smart_df.chat(
    "Which category generates the highest revenue?"
)
```

### Comparison Table

| Question | PandasAI Result | Manual Pandas Result | Accuracy |
|---|---|---|---|
| Total Sales | To be recorded | To be recorded | To be verified |
| Top-Selling Product | To be recorded | To be recorded | To be verified |
| Category Revenue | To be recorded | To be recorded | To be verified |

**Evaluation:** Compare the actual numeric values and product/category names. Record whether the AI result matches the manual result. Document any differences and their possible causes.

Do not mark an answer accurate until it has been independently verified.

---

## 11. Error Handling and Logging

The project uses Python's logging module to record errors.

### Types of Errors

| Error | Possible Cause |
|---|---|
| FileNotFoundError | CSV file does not exist |
| ValueError | Invalid or empty dataset |
| Connection Error | Ollama service unavailable |
| LLM Error | Model initialization or response failure |
| KeyError | Required column missing |
| Query Error | Invalid or unsuccessful AI query |

### Example

```python
try:
    result = smart_df.chat(
        "What are the total sales?"
    )

    print(result)

except Exception as error:

    logging.exception(
        "PandasAI query failed: %s",
        error
    )
```

### Log Files

- `data_loading.log`
- `pandasai_errors.log`
- `manual_analysis.log`
- `application_errors.log`
- `main.log`

Log files should be used to investigate application problems and should not contain API keys or other sensitive information.

---

## 12. Testing

Run automated tests from the project root:

```bash
python -m unittest discover -s tests -p "test_*.py" -v
```

The test suite includes eight test cases.

Expected result after successful execution:

```text
Ran 8 tests

OK
```

Actual results should be documented after running the tests.

---

## 13. Run the Complete Application

Navigate to the project directory:

```bash
cd PandasAI_Natural_Language_Analysis
```

Start Ollama and ensure the configured model is available.

Execute:

```bash
python main.py
```

The application should:

1. Load the sales dataset.
2. Display dataset information.
3. Perform manual Pandas analysis.
4. Run 10 PandasAI questions.
5. Compare three common questions.
6. Save analysis results.
7. Record errors when they occur.

---

## 14. Output Files

| Output File | Description |
|---|---|
| `analysis_results.txt` | PandasAI query results |
| `manual_analysis_results.txt` | Manual Pandas results |
| `comparison_results.txt` | AI vs manual comparison |
| `pandasai_errors.log` | PandasAI execution logs |
| `application_errors.log` | Application error records |

The generated results should be checked before submitting the project.

---

## 15. Risks and Limitations of AI-Generated Analysis

AI-generated analysis can improve accessibility but introduces several risks.

1. **Incorrect Results:** The LLM may generate incorrect calculations or code.
2. **Hallucinations:** It may provide unsupported or fabricated answers.
3. **Data Privacy:** Sensitive business information should not be sent to unapproved external services.
4. **Reproducibility:** Results may vary between queries or model versions.
5. **Performance:** Large datasets and complex queries may require more time and resources.
6. **Execution Risk:** Generated code should be validated before execution.
7. **Column Interpretation:** The model may misunderstand column names or business definitions.

**Best Practice:** Validate important calculations using manual Pandas or SQL before using AI-generated results in business decisions.

---

## 16. Viva Questions and Answers

### Q1. How does PandasAI translate natural language into Pandas code?

**Answer:** PandasAI uses an LLM to interpret the natural-language question and generate appropriate code or operations for analyzing the DataFrame. It executes the generated analysis and returns the result.

### Q2. What happens when PandasAI fails?

**Answer:** A query can fail because of invalid questions, missing columns, model errors or connection problems. Exception handling and logging help capture the failure and support debugging.

### Q3. What is a Large Language Model?

**Answer:** An LLM is an AI model trained to understand and generate human language.

### Q4. What is SmartDataframe?

**Answer:** SmartDataframe is a PandasAI interface that allows users to interact with DataFrames using natural-language questions.

### Q5. What is Ollama?

**Answer:** Ollama is a tool for running language models locally on a computer.

### Q6. Why is Gemma 3 used in this project?

**Answer:** Gemma 3 is the local language model selected to process natural-language questions through Ollama.

### Q7. What are the risks of AI-generated data analysis in production?

**Answer:** Risks include incorrect calculations, hallucinations, privacy issues, inconsistent results and unsafe code execution.

### Q8. When would you prefer manual Pandas over PandasAI?

**Answer:** Manual Pandas is preferable when precise calculations, reproducibility, complex transformations and controlled execution are required.

### Q9. What is the difference between PandasAI and Pandas?

**Answer:** Pandas provides programmatic data manipulation, while PandasAI allows natural-language interaction with DataFrames using an LLM.

### Q10. Why is error logging important?

**Answer:** Error logging records application failures and helps developers identify and resolve problems.

### Q11. What is the purpose of the comparison report?

**Answer:** It documents whether PandasAI produces results consistent with traditional Pandas calculations.

### Q12. Why should AI-generated results be verified?

**Answer:** Because AI-generated code or answers may be inaccurate. Verification helps ensure reliable analysis.

---

## 17. CIA Activities

Complete the required Cynaris AI Tutor activities.

- **CIA Interaction 1:** Ask the Full Stack/Role Mentor to review the PandasAI project architecture and code.
- **CIA Interaction 2:** Request a code review of the natural-language query implementation, error handling and comparison logic.
- **Learning:** Understand how PandasAI translates natural language into DataFrame operations.
- **Documentation:** Record useful feedback and improvements.
- **Evaluation:** Keep evidence of at least two CIA interactions.

Do not mark an activity complete until it has actually been performed.

---

## 18. Git and GitHub Workflow

### Create the Feature Branch

```bash
git checkout main
git fetch upstream
git rebase upstream/main
git checkout -b feat/w5d1-3m-abraralam
```

If the branch already exists, switch to it instead of creating it again.

### Check Git Status

```bash
git status
```

### First Commit

```bash
git add week5/Day1/PandasAI_Natural_Language_Analysis
git commit -m "feat: add PandasAI natural language analysis"
```

### Second Commit

After completing testing, documentation and evidence:

```bash
git add week5/Day1/PandasAI_Natural_Language_Analysis
git commit -m "test: add PandasAI validation and documentation"
```

### Rebase and Push

```bash
git fetch upstream
git rebase upstream/main
git push -u origin feat/w5d1-3m-abraralam
```

Follow the repository's configured upstream and origin remotes.

### Pull Request Title

**W5D1 – PandasAI: Natural Language to DataFrame Operations**

### Pull Request Description

**Overview**

Implemented a PandasAI-based natural-language data analysis project as part of Week 5 Day 1 of the Cynaris Data Analyst Internship.

**Key Implementations**

- Created a structured Python project.
- Implemented CSV loading and dataset validation using Pandas.
- Integrated PandasAI with a local LLM through Ollama.
- Configured Gemma 3 for natural-language data analysis.
- Implemented 10 natural-language sales queries.
- Developed manual Pandas analysis for three comparison questions.
- Implemented PandasAI vs Manual Pandas comparison.
- Added exception handling and application logging.
- Created automated unit tests.
- Documented project concepts, implementation and viva questions.

**Testing and Evidence**

- Automated test results.
- PandasAI query execution output.
- Manual Pandas analysis output.
- AI vs Manual Pandas comparison report.
- Screenshots of successful execution.

**Learning Outcomes**

- Natural-language data analysis.
- PandasAI and LLM integration.
- Manual data validation.
- Error handling and debugging.
- Python project organization.
- Git and GitHub workflow.

**Note:** Testing results, screenshots and CIA review evidence will be added after actual completion.

---

## 19. Practical Task Checklist

- [ ] Install PandasAI.
- [ ] Configure Ollama and Gemma 3.
- [ ] Load a real Indian CSV dataset.
- [ ] Run 10 natural-language queries.
- [ ] Compare PandasAI and manual Pandas for three questions.
- [ ] Document accuracy differences.
- [ ] Implement error handling.
- [ ] Configure error logging.
- [ ] Test application functionality.
- [ ] Save query results.
- [ ] Create screenshots or other evidence.
- [ ] Complete two CIA interactions.
- [ ] Obtain CIA code review.
- [ ] Complete at least two Git commits.
- [ ] Push the feature branch.
- [ ] Update the Pull Request with today's progress.

---

## 20. Learning Outcomes

After completing W5D1, I should be able to:

- Understand natural-language data analysis.
- Use PandasAI to interact with DataFrames.
- Integrate an LLM with a Python application.
- Run local language models using Ollama.
- Compare AI-generated analysis with manual calculations.
- Implement reliable error handling and logging.
- Validate AI-generated analytical results.
- Develop and document a structured Python project.
- Use Git and GitHub for collaborative development.

---

## 21. References and Learning Resources

- [Cynaris Learning Portal](https://cynarissolutions.com/candidate/learn)
- [PandasAI Documentation](https://docs.pandas-ai.com/)
- [Pandas Documentation](https://pandas.pydata.org/docs/)
- [Ollama Documentation](https://docs.ollama.com/)
- [Google Gemma Models](https://ai.google.dev/gemma)
- [Python Logging Documentation](https://docs.python.org/3/library/logging.html)
- [Python Unittest Documentation](https://docs.python.org/3/library/unittest.html)
- [Git Documentation](https://git-scm.com/doc)
- [GitHub Pull Request Documentation](https://docs.github.com/en/pull-requests)

---

## 22. Internship Details

- **Organization:** Cynaris Solutions Pvt. Ltd.
- **Program:** Data Analyst Intern
- **Week:** 5
- **Day:** 1
- **Topic:** PandasAI: Natural Language to DataFrame Operations
- **Duration:** 60 Minutes
- **Primary Deliverable:** Working PandasAI project
- **Branch:** `feat/w5d1-3m-abraralam`
- **Commit 1:** `feat: add PandasAI natural language analysis`
- **Commit 2:** `test: add PandasAI validation and documentation`
- **Technologies:** Python, Pandas, PandasAI, Ollama, Gemma 3, Logging, Unittest, Git and GitHub.

**Project Status:** Implementation and documentation prepared. Update the status after verifying the application, 10 queries, comparison results, tests, Git commits and CIA activities.

---

#DataAnalytics #PandasAI #Python #Pandas #ArtificialIntelligence #LLM #Ollama #DataAnalysis #Cynaris #GitHub

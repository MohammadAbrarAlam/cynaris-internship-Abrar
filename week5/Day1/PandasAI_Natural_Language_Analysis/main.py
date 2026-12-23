import logging
from pathlib import Path

from pandasai import SmartDataframe
from pandasai.schemas.df_config import Config

from src.error_handler import (
    log_exception,
    log_execution_success,
    log_info,
)
from src.load_data import display_dataset_info, load_sales_data
from src.manual_pandas_analysis import run_manual_analysis
from src.pandasai_analysis import (
    initialize_pandasai,
    run_natural_language_query,
)

# ==========================================
# PROJECT CONFIGURATION
# ==========================================

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "outputs"
LOG_DIR = BASE_DIR / "logs"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
LOG_DIR.mkdir(parents=True, exist_ok=True)

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)
logger.propagate = False

if not logger.handlers:
    file_handler = logging.FileHandler(
        LOG_DIR / "main.log",
        encoding="utf-8",
    )
    formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)


# ==========================================
# NATURAL LANGUAGE QUESTIONS
# ==========================================

QUESTIONS = [
    "What are the total sales in the dataset?",
    "What is the average sales value?",
    "Which product has the highest sales?",
    "Which category generates the highest revenue?",
    "Which city has the highest sales?",
    "Show the top 5 best-selling products.",
    "What is the total profit?",
    "Which month has the highest revenue?",
    "What is the total number of orders?",
    "Show the sales distribution by category.",
]


# ==========================================
# PANDASAI ANALYSIS
# ==========================================


def run_pandasai_analysis(df):
    print("\n========== PANDASAI ANALYSIS ==========")

    llm = initialize_pandasai()

    config = Config(
        llm=llm,
        verbose=True,
        save_logs=True,
    )

    smart_df = SmartDataframe(df, config=config)
    ai_results = {}

    for question in QUESTIONS:
        print(f"\nProcessing: {question}")
        result = run_natural_language_query(smart_df, question)
        ai_results[question] = result

    return ai_results


# ==========================================
# MANUAL PANDAS ANALYSIS
# ==========================================


def run_pandas_analysis(df):
    print("\n========== MANUAL PANDAS ANALYSIS ==========")

    results = run_manual_analysis(df)

    for question, result in results.items():
        print(f"\n{question}:")
        print(result)

    return results


# ==========================================
# COMPARE PANDASAI VS MANUAL PANDAS
# ==========================================


def compare_results(ai_results, manual_results):
    comparison_file = OUTPUT_DIR / "comparison_results.txt"

    comparisons = {
        "What are the total sales in the dataset?": "Total Sales",
        "Which product has the highest sales?": "Top Selling Product",
        "Which category generates the highest revenue?": "Sales by Category",
    }

    with comparison_file.open("w", encoding="utf-8") as file:
        file.write("PANDASAI VS MANUAL PANDAS COMPARISON\n")
        file.write("=" * 60 + "\n")

        for question, manual_key in comparisons.items():
            ai_result = ai_results.get(question)
            manual_result = manual_results.get(manual_key)

            file.write(f"\nQuestion: {question}\n")
            file.write(f"\nPandasAI Result:\n{ai_result}\n")
            file.write(f"\nManual Pandas Result:\n{manual_result}\n")
            file.write("\nAccuracy Status: Requires manual verification\n")
            file.write("-" * 60 + "\n")

    print(f"\nComparison saved: {comparison_file}")
    logger.info("Comparison results saved to %s", comparison_file)


# ==========================================
# MAIN APPLICATION
# ==========================================


def main():
    try:
        print("=" * 60)
        print("PANDASAI NATURAL LANGUAGE DATA ANALYSIS")
        print("Cynaris Learning - Week 5 Day 1")
        print("=" * 60)

        log_info("Application started.")
        logger.info("Application started.")

        # Step 1: Load dataset
        print("\n[1] Loading sales dataset...")

        df = load_sales_data()

        print("Dataset loaded successfully!")
        display_dataset_info(df)

        # Step 2: Manual Pandas analysis
        print("\n[2] Running manual Pandas analysis...")

        manual_results = run_pandas_analysis(df)

        # Step 3: PandasAI analysis
        print("\n[3] Running PandasAI analysis...")

        ai_results = run_pandasai_analysis(df)

        # Step 4: Compare results
        print("\n[4] Comparing PandasAI and Manual Pandas...")

        compare_results(ai_results, manual_results)

        # Step 5: Log successful execution
        log_execution_success("PandasAI project executed successfully.")
        logger.info("Project execution completed successfully.")

        print("\n" + "=" * 60)
        print("PROJECT EXECUTION COMPLETED")
        print("=" * 60)
        print("\nCheck the outputs folder for results.")

    except (
        FileNotFoundError,
        ValueError,
        RuntimeError,
        OSError,
        ImportError,
        KeyError,
        TypeError,
    ) as error:
        log_exception("Main application execution failed.")
        logger.exception("Main application execution failed.")

        print("\nAPPLICATION ERROR:")
        print(error)
        print(f"\nCheck the logs folder: {LOG_DIR}")


if __name__ == "__main__":
    main()

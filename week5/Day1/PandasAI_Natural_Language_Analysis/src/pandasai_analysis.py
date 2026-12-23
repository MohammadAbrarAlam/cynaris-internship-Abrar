import logging
from pathlib import Path

from pandasai import SmartDataframe
from pandasai.llm.local_llm import LocalLLM
from pandasai.schemas.df_config import Config

from src.load_data import load_sales_data

# ==========================================
# PROJECT CONFIGURATION
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

LOG_DIR = BASE_DIR / "logs"
OUTPUT_DIR = BASE_DIR / "outputs"

LOG_DIR.mkdir(parents=True, exist_ok=True)
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

LOG_FILE = LOG_DIR / "pandasai_errors.log"
OUTPUT_FILE = OUTPUT_DIR / "analysis_results.txt"


# ==========================================
# LOGGING CONFIGURATION
# ==========================================

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)
logger.propagate = False

if not logger.handlers:
    file_handler = logging.FileHandler(LOG_FILE, encoding="utf-8")

    formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")

    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)


# ==========================================
# INITIALIZE PANDASAI
# ==========================================


def initialize_pandasai():
    """Initialize PandasAI with the local Ollama model."""

    try:
        llm = LocalLLM(
            api_base="http://localhost:11434/v1",
            model="gemma3:4b",
        )

        logger.info("PandasAI initialized successfully.")
        return llm

    except Exception:
        logger.exception("PandasAI initialization failed.")
        raise


# ==========================================
# NATURAL LANGUAGE QUERY
# ==========================================


def run_natural_language_query(smart_df, question):
    """Execute a natural-language query and save its result."""

    try:
        print(f"\nQuestion: {question}")

        result = smart_df.chat(question)

        print("Answer:", result)

        with OUTPUT_FILE.open("a", encoding="utf-8") as file:
            file.write(f"\nQuestion: {question}\n")
            file.write(f"Answer: {result}\n")
            file.write("-" * 60 + "\n")

        logger.info("Query executed successfully: %s", question)
        return result

    except Exception:
        logger.exception("Query execution failed: %s", question)

        print("Query failed. Check logs/pandasai_errors.log")
        return None


# ==========================================
# MAIN EXECUTION
# ==========================================


def main():
    """Load sales data and execute 10 AI queries."""

    try:
        # Step 1: Load dataset
        print("\n[1] Loading sales dataset...")

        df = load_sales_data()

        print("\nDataset loaded successfully!")
        print(f"Rows: {df.shape[0]}")
        print(f"Columns: {df.shape[1]}")

        logger.info("Sales dataset loaded successfully.")

        # Step 2: Initialize local LLM
        print("\n[2] Initializing PandasAI and Ollama...")

        llm = initialize_pandasai()

        # Step 3: Create SmartDataframe
        print("\n[3] Creating SmartDataframe...")
        config = Config(
            llm=llm,
            verbose=True,
            save_logs=True,
        )

        smart_df = SmartDataframe(
            df,
            config=config,
        )

        # Step 4: Define 10 natural-language questions
        questions = [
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

        # Step 5: Execute queries
        print("\n[4] Executing natural-language queries...")

        successful_queries = 0
        failed_queries = 0

        # Clear previous output before a new execution
        OUTPUT_FILE.write_text(
            "PANDASAI NATURAL LANGUAGE ANALYSIS RESULTS\n",
            encoding="utf-8",
        )

        for question in questions:
            result = run_natural_language_query(smart_df, question)

            if result is None:
                failed_queries += 1
            else:
                successful_queries += 1

        # Step 6: Display execution summary
        print("\n========== EXECUTION SUMMARY ==========")
        print(f"Total Queries: {len(questions)}")
        print(f"Successful Queries: {successful_queries}")
        print(f"Failed Queries: {failed_queries}")

        logger.info(
            "Execution completed. Successful: %s, Failed: %s",
            successful_queries,
            failed_queries,
        )

        print(f"\nResults saved to: {OUTPUT_FILE}")

    except Exception:
        logger.exception("Main PandasAI execution failed.")

        print(
            "\nPandasAI execution could not be completed. "
            "Check logs/pandasai_errors.log"
        )


if __name__ == "__main__":
    main()

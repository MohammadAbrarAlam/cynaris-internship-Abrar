import logging
from pathlib import Path

from src.load_data import load_sales_data

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
LOG_DIR = BASE_DIR / "logs"
OUTPUT_DIR = BASE_DIR / "outputs"

LOG_DIR.mkdir(parents=True, exist_ok=True)
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Configure dedicated logger
logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)
logger.propagate = False

if not logger.handlers:
    formatter = logging.Formatter(
        "%(asctime)s - %(levelname)s - %(message)s"
    )

    file_handler = logging.FileHandler(
        LOG_DIR / "manual_analysis.log",
        encoding="utf-8"
    )
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)


def find_column(df, possible_names):
    """Find a matching column name without case sensitivity."""
    column_map = {
        str(col).lower().strip(): col
        for col in df.columns
    }

    for name in possible_names:
        matched_column = column_map.get(name.lower().strip())

        if matched_column is not None:
            return matched_column

    raise ValueError(
        f"Required column not found. Expected one of: {possible_names}"
    )


def run_manual_analysis(df):
    """Perform three sales analysis tasks using Pandas."""
    results = {}

    try:
        sales_col = find_column(
            df,
            ["Net_Sales", "Sales", "Revenue", "Gross_Sales"]
        )

        product_col = find_column(
            df,
            ["Product", "Product_Name", "Product_ID"]
        )

        category_col = find_column(
            df,
            ["Category", "Product_Category"]
        )

        # Question 1: Total sales
        results["Total Sales"] = df[sales_col].sum()

        # Question 2: Top-selling product
        product_sales = (
            df.groupby(product_col)[sales_col]
            .sum()
            .sort_values(ascending=False)
        )
        results["Top Selling Product"] = product_sales.head(1)

        # Question 3: Sales by category
        category_sales = (
            df.groupby(category_col)[sales_col]
            .sum()
            .sort_values(ascending=False)
        )
        results["Sales by Category"] = category_sales

        logger.info("Manual Pandas analysis completed.")
        return results

    except Exception:
        logger.exception("Manual Pandas analysis failed.")
        raise


def save_results(results):
    """Save analysis results to a text file."""
    output_file = OUTPUT_DIR / "manual_analysis_results.txt"

    with output_file.open("w", encoding="utf-8") as file:
        file.write("MANUAL PANDAS ANALYSIS RESULTS\n")
        file.write("=" * 50 + "\n")

        for question, result in results.items():
            file.write(f"\n{question}\n")
            file.write(str(result))
            file.write("\n" + "-" * 50 + "\n")

    print(f"\nResults saved to: {output_file}")


def main():
    try:
        df = load_sales_data()
        print("Dataset loaded successfully!")

        results = run_manual_analysis(df)

        print("\n========== MANUAL PANDAS RESULTS ==========")

        for question, result in results.items():
            print(f"\n{question}:")
            print(result)

        save_results(results)

    except Exception:
        logger.exception("Main execution failed.")
        print("Analysis failed. Check logs/manual_analysis.log")


if __name__ == "__main__":
    main()
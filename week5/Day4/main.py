import subprocess
import sys
from pathlib import Path

# ==========================================
# 1. PROJECT PATHS
# ==========================================

BASE_DIR = Path(__file__).resolve().parent
SRC_DIR = BASE_DIR / "src"

CLEANED_FILE = BASE_DIR / "data" / "cleaned" / "flipkart_sales_cleaned.csv"


# ==========================================
# 2. RUN PYTHON SCRIPTS
# ==========================================


def run_script(script_name):

    script_path = SRC_DIR / script_name

    if not script_path.exists():
        raise FileNotFoundError(f"Script not found: {script_path}")

    print("\n" + "=" * 55)
    print(f"RUNNING: {script_name}")
    print("=" * 55)

    result = subprocess.run(
        [sys.executable, str(script_path)], cwd=BASE_DIR, check=False
    )

    if result.returncode != 0:
        raise RuntimeError(f"{script_name} failed with exit code {result.returncode}")

    print(f"\n{script_name} completed successfully!")


# ==========================================
# 3. MAIN WORKFLOW
# ==========================================


def main():

    print("\n" + "=" * 55)
    print("       FLIPKART SALES ANALYSIS PROJECT")
    print("=" * 55)

    # Step 1: Data Loading
    run_script("data_loader.py")

    # Step 2: Data Cleaning
    run_script("data_cleaning.py")

    # Check cleaned dataset
    if not CLEANED_FILE.exists():
        raise FileNotFoundError(
            "Cleaned dataset was not generated. Check data_cleaning.py."
        )

    # Step 3: Data Analysis
    run_script("data_analysis.py")

    # Step 4: Data Visualization
    run_script("visualization.py")

    print("\n" + "=" * 55)
    print("       PROJECT EXECUTED SUCCESSFULLY!")
    print("=" * 55)

    print("\nGenerated outputs:")
    print("- Cleaned dataset: data/cleaned/")
    print("- Analysis results: outputs/")
    print("- Visualization charts: outputs/figures/")


# ==========================================
# 4. EXECUTION
# ==========================================

if __name__ == "__main__":
    try:
        main()

    except (FileNotFoundError, RuntimeError, OSError) as error:
        print("\nPROJECT EXECUTION FAILED!")
        print("Error:", error)
        sys.exit(1)

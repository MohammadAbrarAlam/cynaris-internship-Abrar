import sys
from pathlib import Path

import polars as pl

# ==========================================
# 0. WINDOWS UTF-8 ENCODING FIX
# ==========================================

for stream in (sys.stdout, sys.stderr):
    reconfigure = getattr(stream, "reconfigure", None)
    if callable(reconfigure):
        reconfigure(encoding="utf-8")


# ==========================================
# 1. PROJECT PATHS
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

RAW_FILE = BASE_DIR / "data" / "raw" / "flipkart_sales.csv"

CLEANED_DIR = BASE_DIR / "data" / "cleaned"
CLEANED_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = CLEANED_DIR / "flipkart_sales_cleaned.csv"


# ==========================================
# 2. LOAD DATA
# ==========================================


def load_data():

    print("\n========== LOADING DATA ==========")
    print("Input:", RAW_FILE)

    if not RAW_FILE.exists():
        raise FileNotFoundError(f"Raw dataset not found: {RAW_FILE}")

    df = pl.read_csv(RAW_FILE, null_values=["", "NA", "N/A", "null", "NULL"])

    print("Dataset loaded successfully!")
    print("Rows:", df.height)
    print("Columns:", df.width)

    return df


# ==========================================
# 3. INSPECT DATA
# ==========================================


def inspect_data(df):

    print("\n========== DATA OVERVIEW ==========")

    print("\nShape:")
    print(df.shape)

    print("\nColumn Names:")
    print(df.columns)

    print("\nData Types:")
    print(df.schema)

    print("\nFirst 5 Rows:")
    print(df.head())

    print("\nStatistical Summary:")
    print(df.describe())

    return df


# ==========================================
# 4. HANDLE MISSING VALUES
# ==========================================


def handle_missing_values(df):

    print("\n========== MISSING VALUES ==========")

    print("\nBefore Cleaning:")
    print(df.null_count())

    numeric_columns = [col for col, dtype in df.schema.items() if dtype.is_numeric()]

    text_columns = [col for col, dtype in df.schema.items() if dtype == pl.String]

    # Fill numeric null values with median
    if numeric_columns:
        df = df.with_columns(
            [pl.col(col).fill_null(pl.col(col).median()) for col in numeric_columns]
        )

    # Clean text columns
    if text_columns:
        df = df.with_columns(
            [
                pl.col(col).str.strip_chars().replace("", None).fill_null("Unknown")
                for col in text_columns
            ]
        )

    print("\nAfter Cleaning:")
    print(df.null_count())

    print("\nMissing values handled successfully!")

    return df


# ==========================================
# 5. SAVE CLEANED DATA
# ==========================================


def save_cleaned_data(df):

    df.write_csv(OUTPUT_FILE)

    if not OUTPUT_FILE.exists():
        raise FileNotFoundError("Cleaned CSV was not created!")

    print("\n========== DATA EXPORT ==========")
    print("Cleaned dataset saved successfully!")
    print("Output:", OUTPUT_FILE)
    print("File Size:", round(OUTPUT_FILE.stat().st_size / 1024, 2), "KB")
    print("Shape:", df.shape)


# ==========================================
# 6. MAIN FUNCTION
# ==========================================


def main():

    try:
        df = load_data()
        df = inspect_data(df)
        df = handle_missing_values(df)

        save_cleaned_data(df)

        print("\nData Cleaning Steps Completed Successfully!")

    except Exception as error:
        print("\nPROJECT EXECUTION FAILED!")
        print("Error:", error)
        raise


# ==========================================
# 7. EXECUTION
# ==========================================

if __name__ == "__main__":
    main()

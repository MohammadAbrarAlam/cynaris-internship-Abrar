from pathlib import Path

import pandas as pd

# ==========================================
# 1. PROJECT CONFIGURATION
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

DEFAULT_CSV_PATH = BASE_DIR / "meesho_sales_data.csv"


# ==========================================
# 2. LOAD CSV FILE
# ==========================================


def load_csv(file_path=DEFAULT_CSV_PATH):
    """
    Load a CSV file into a Pandas DataFrame.
    """

    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(f"CSV file not found: {file_path}")

    if file_path.suffix.lower() != ".csv":
        raise ValueError("Only CSV files are supported.")

    try:
        df = pd.read_csv(file_path)

        print("CSV loaded successfully!")
        print("File:", file_path.name)
        print("Dataset shape:", df.shape)

        return df

    except pd.errors.EmptyDataError:
        raise ValueError("CSV file is empty.")

    except pd.errors.ParserError as error:
        raise ValueError(f"Invalid CSV format: {error}")


# ==========================================
# 3. VALIDATE DATASET
# ==========================================


def validate_csv(df):
    """
    Validate the loaded DataFrame.
    """

    if df is None:
        raise ValueError("DataFrame cannot be None.")

    if df.empty:
        raise ValueError("Dataset contains no records.")

    if len(df.columns) == 0:
        raise ValueError("Dataset has no columns.")

    if df.columns.duplicated().any():
        raise ValueError("Dataset contains duplicate column names.")

    return True


# ==========================================
# 4. GET DATASET INFORMATION
# ==========================================


def get_csv_info(df):
    """
    Return basic dataset information.
    """

    validate_csv(df)

    return {
        "total_rows": int(df.shape[0]),
        "total_columns": int(df.shape[1]),
        "column_names": df.columns.tolist(),
        "data_types": df.dtypes.astype(str).to_dict(),
        "missing_values": df.isnull().sum().to_dict(),
        "duplicate_rows": int(df.duplicated().sum()),
    }


# ==========================================
# 5. GET CSV RECORDS
# ==========================================


def get_csv_records(df, limit=10):
    """
    Convert DataFrame records into dictionaries.
    """

    validate_csv(df)

    if limit <= 0:
        raise ValueError("Limit must be greater than zero.")

    records = df.head(limit)

    # Convert NaN and NumPy values into JSON-compatible values
    return (
        records.astype(object).where(pd.notna(records), None).to_dict(orient="records")
    )


# ==========================================
# 6. MAIN EXECUTION
# ==========================================

if __name__ == "__main__":
    try:
        df = load_csv()

        validate_csv(df)

        info = get_csv_info(df)

        print("\n========== DATASET INFORMATION ==========")

        for key, value in info.items():
            print(f"\n{key}: {value}")

        print("\n========== FIRST 5 RECORDS ==========")

        for record in get_csv_records(df, limit=5):
            print(record)

    except (OSError, ValueError) as error:
        print("CSV processing failed!")
        print("Error:", error)

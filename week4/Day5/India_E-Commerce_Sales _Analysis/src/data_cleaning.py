
"""
India E-Commerce Sales Analysis
File: src/data_cleaning.py

Purpose:
1. Load raw CSV datasets.
2. Standardize column names and text.
3. Handle missing values.
4. Remove duplicate records.
5. Fix inconsistent categorical values.
6. Validate customer age.
7. Export cleaned datasets.
"""

from pathlib import Path
import pandas as pd


# --------------------------------------------------
# 1. PROJECT PATHS
# --------------------------------------------------

PROJECT_DIR = Path(__file__).resolve().parent.parent

RAW_DIR = PROJECT_DIR / "data" / "raw"
CLEANED_DIR = PROJECT_DIR / "data" / "cleaned_data"

CLEANED_DIR.mkdir(parents=True, exist_ok=True)


# --------------------------------------------------
# 2. STANDARDIZE COLUMN NAMES
# --------------------------------------------------

def clean_column_names(df):

    df.columns = (
        df.columns
        .str.strip()
        .str.replace(" ", "_", regex=False)
        .str.replace(r"[^A-Za-z0-9_]", "", regex=True)
    )

    return df


# --------------------------------------------------
# 3. CLEAN TEXT VALUES
# --------------------------------------------------

def clean_text_values(df):

    for column in df.select_dtypes(include=["object"]).columns:

        df[column] = (
            df[column]
            .astype("string")
            .str.strip()
            .replace("", pd.NA)
        )

    return df


# --------------------------------------------------
# 4. HANDLE MISSING VALUES
# --------------------------------------------------

def handle_missing_values(df):

    for column in df.select_dtypes(include=["object", "string"]).columns:

        df[column] = df[column].fillna("Unknown")

    return df


# --------------------------------------------------
# 5. REMOVE DUPLICATES
# --------------------------------------------------

def remove_duplicates(df):

    before = len(df)

    df = df.drop_duplicates()

    removed = before - len(df)

    print(f"Duplicate rows removed: {removed}")

    return df


# --------------------------------------------------
# 6. STANDARDIZE CATEGORY VALUES
# --------------------------------------------------

def standardize_categories(df):

    # Gender standardization
    if "Gender" in df.columns:

        df["Gender"] = (
            df["Gender"]
            .replace({
                "M": "Male",
                "F": "Female",
                "male": "Male",
                "female": "Female",
                "other": "Other"
            })
        )

    # Customer segment standardization
    if "Customer_Segment" in df.columns:

        df["Customer_Segment"] = (
            df["Customer_Segment"]
            .replace({
                "N": "New",
                "R": "Regular",
                "L": "Loyal",
                "VIP": "Vip",
                "vip": "Vip",
                "new": "New",
                "regular": "Regular",
                "loyal": "Loyal"
            })
        )

    # Product name correction
    if "Product" in df.columns:

        df["Product"] = df["Product"].replace({
            "TShirt": "T-Shirt",
            "Tshirt": "T-Shirt",
            "tshirt": "T-Shirt"
        })

    return df


# --------------------------------------------------
# 7. VALIDATE CUSTOMER AGE
# --------------------------------------------------

def validate_customer_age(df):

    if "Customer_Age" in df.columns:

        df["Customer_Age"] = pd.to_numeric(
            df["Customer_Age"],
            errors="coerce"
        )

        invalid_age = (
            (df["Customer_Age"] < 1) |
            (df["Customer_Age"] > 100)
        )

        count = invalid_age.sum()

        df.loc[invalid_age, "Customer_Age"] = pd.NA

        print(f"Invalid customer ages corrected: {count}")

    return df


# --------------------------------------------------
# 8. CONVERT DATE COLUMNS
# --------------------------------------------------

def convert_date_columns(df):

    for column in df.columns:

        if "date" in column.lower():

            df[column] = pd.to_datetime(
                df[column],
                errors="coerce"
            )

    return df


# --------------------------------------------------
# 9. COMPLETE DATA CLEANING PIPELINE
# --------------------------------------------------

def clean_dataset(file_path):

    print("\n" + "=" * 50)
    print(f"Cleaning: {file_path.name}")
    print("=" * 50)

    df = pd.read_csv(file_path)

    original_rows = len(df)

    print("Original shape:", df.shape)

    df = clean_column_names(df)
    df = clean_text_values(df)
    df = remove_duplicates(df)
    df = standardize_categories(df)
    df = validate_customer_age(df)
    df = convert_date_columns(df)
    df = handle_missing_values(df)

    # Export cleaned dataset
    output_file = CLEANED_DIR / f"{file_path.stem}_cleaned.csv"

    df.to_csv(output_file, index=False)

    print("Final shape:", df.shape)
    print("Original rows:", original_rows)
    print("Cleaned file:", output_file.name)
    print("Cleaning completed successfully!")

    return df


# --------------------------------------------------
# 10. MAIN FUNCTION
# --------------------------------------------------

def main():

    if not RAW_DIR.exists():

        print("Error: Raw data folder not found!")
        return

    csv_files = sorted(RAW_DIR.glob("*.csv"))

    if not csv_files:

        print("No CSV files found in data/raw!")
        return

    print("\nINDIA E-COMMERCE DATA CLEANING STARTED")

    for file_path in csv_files:

        try:

            clean_dataset(file_path)

        except Exception as error:

            print(f"Error cleaning {file_path.name}: {error}")

    print("\n" + "=" * 50)
    print("ALL DATA CLEANING TASKS COMPLETED")
    print("=" * 50)


if __name__ == "__main__":
    main()

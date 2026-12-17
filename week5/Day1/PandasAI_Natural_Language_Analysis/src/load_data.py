import logging
from pathlib import Path

import pandas as pd

# Module-level logger
logger = logging.getLogger(__name__)

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
FILE_PATH = DATA_DIR / "e-commerce_sales.xlsx"

EXPECTED_SHEETS = [
    "Customers",
    "Orders",
    "Order_detailed",
    "Delivery",
    "sale_employees",
    "Products",
]


def load_all_sheets() -> dict[str, pd.DataFrame]:
    """Load all worksheets from the Excel workbook."""
    try:
        if not FILE_PATH.exists():
            raise FileNotFoundError(f"Dataset not found: {FILE_PATH}")

        sheets = pd.read_excel(FILE_PATH, sheet_name=None)

        missing_sheets = [name for name in EXPECTED_SHEETS if name not in sheets]

        if missing_sheets:
            raise ValueError(f"Missing Excel sheets: {missing_sheets}")

        logger.info("Successfully loaded %d worksheets.", len(sheets))

        return sheets

    except Exception:
        logger.exception("Failed to load Excel worksheets.")
        raise


def load_sales_data() -> pd.DataFrame:
    """Load order details for sales analysis."""
    sheets = load_all_sheets()
    return sheets["Order_detailed"]


def display_dataset_info(df: pd.DataFrame) -> None:
    """Display dataset information."""
    print("\n========== DATASET INFORMATION ==========")

    print("\nFirst 5 Records:")
    print(df.head())

    print("\nDataset Shape:")
    print(df.shape)

    print("\nColumn Names:")
    print(df.columns.tolist())

    print("\nData Types:")
    print(df.dtypes)

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nDuplicate Rows:")
    print(df.duplicated().sum())

    print("\nStatistical Summary:")
    print(df.describe(include="all"))

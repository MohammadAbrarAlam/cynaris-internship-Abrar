
"""
India E-Commerce Sales Analysis
File: src/feature_engineering.py

Purpose:
1. Create new analytical features.
2. Extract date-based features.
3. Create customer age groups.
4. Calculate profit and profit margin.
5. Categorize discounts and stock.
6. Analyze delivery performance.
7. Export feature-engineered datasets.
"""

from pathlib import Path
import pandas as pd


# --------------------------------------------------
# 1. PROJECT PATHS
# --------------------------------------------------

PROJECT_DIR = Path(__file__).resolve().parent.parent

INPUT_DIR = PROJECT_DIR / "data" / "cleaned_data"
OUTPUT_DIR = PROJECT_DIR / "data" / "feature_engineered"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# --------------------------------------------------
# 2. CUSTOMER FEATURE ENGINEERING
# --------------------------------------------------

def engineer_customer_features(df):

    if "Customer_Age" in df.columns:

        df["Customer_Age"] = pd.to_numeric(
            df["Customer_Age"], errors="coerce"
        )

        df["Age_Group"] = pd.cut(
            df["Customer_Age"],
            bins=[0, 18, 25, 35, 45, 60, 100],
            labels=[
                "Below 18",
                "18-25",
                "26-35",
                "36-45",
                "46-60",
                "Above 60"
            ]
        )

    return df


# --------------------------------------------------
# 3. ORDER DATE FEATURES
# --------------------------------------------------

def engineer_order_features(df):

    date_columns = [
        col for col in df.columns
        if col.lower() in ["order_date", "purchase_date"]
    ]

    for column in date_columns:

        df[column] = pd.to_datetime(
            df[column], errors="coerce"
        )

        df["Order_Year"] = df[column].dt.year
        df["Order_Month"] = df[column].dt.month
        df["Order_Month_Name"] = df[column].dt.month_name()
        df["Order_Quarter"] = df[column].dt.quarter
        df["Order_Day"] = df[column].dt.day
        df["Order_Day_Name"] = df[column].dt.day_name()
        df["Order_Weekday"] = df[column].dt.weekday

        df["Is_Weekend"] = (
            df[column].dt.weekday >= 5
        ).astype("boolean")

    return df


# --------------------------------------------------
# 4. ORDER DETAILS FEATURES
# --------------------------------------------------

def engineer_sales_features(df):

    # Convert numeric columns
    numeric_columns = [
        "Gross_Sales",
        "Net_Sales",
        "COGS",
        "Discount_Amount",
        "Discount_Percentage",
        "Quantity",
        "GST_Amount"
    ]

    for column in numeric_columns:

        if column in df.columns:

            df[column] = pd.to_numeric(
                df[column], errors="coerce"
            )

    # Profit calculation
    if "Net_Sales" in df.columns and "COGS" in df.columns:

        df["Profit"] = (
            df["Net_Sales"] - df["COGS"]
        )

        df["Profit_Margin"] = (
            df["Profit"]
            .div(df["Net_Sales"].where(df["Net_Sales"] != 0))
            * 100
        )

    # Discount category
    if "Discount_Percentage" in df.columns:

        df["Discount_Category"] = pd.cut(
            df["Discount_Percentage"],
            bins=[-float("inf"), 0, 10, 20, float("inf")],
            labels=[
                "No Discount",
                "Low Discount",
                "Medium Discount",
                "High Discount"
            ],
            include_lowest=True
        )

    # Average selling price per unit
    if "Net_Sales" in df.columns and "Quantity" in df.columns:

        df["Net_Selling_Price_Per_Unit"] = (
            df["Net_Sales"]
            .div(df["Quantity"].where(df["Quantity"] != 0))
        )

    return df


# --------------------------------------------------
# 5. PRODUCT FEATURES
# --------------------------------------------------

def engineer_product_features(df):

    # Stock status
    if (
        "Stock_Quantity" in df.columns
        and "Reorder_Level" in df.columns
    ):

        df["Stock_Status"] = "In Stock"

        df.loc[
            df["Stock_Quantity"] <= df["Reorder_Level"],
            "Stock_Status"
        ] = "Low Stock"

        df.loc[
            df["Stock_Quantity"] <= 0,
            "Stock_Status"
        ] = "Out of Stock"

    # Product launch features
    if "Launch_Date" in df.columns:

        df["Launch_Date"] = pd.to_datetime(
            df["Launch_Date"], errors="coerce"
        )

        df["Launch_Year"] = df["Launch_Date"].dt.year
        df["Launch_Month"] = df["Launch_Date"].dt.month
        df["Launch_Month_Name"] = (
            df["Launch_Date"].dt.month_name()
        )

        reference_date = pd.Timestamp.today().normalize()

        df["Product_Age_Days"] = (
            reference_date - df["Launch_Date"]
        ).dt.days

    return df


# --------------------------------------------------
# 6. DELIVERY FEATURES
# --------------------------------------------------

def engineer_delivery_features(df):

    if "Delivery_Delay_Days" in df.columns:

        df["Delivery_Delay_Days"] = pd.to_numeric(
            df["Delivery_Delay_Days"],
            errors="coerce"
        )

        df["Delivery_Performance"] = "On Time"

        df.loc[
            df["Delivery_Delay_Days"] > 0,
            "Delivery_Performance"
        ] = "Delayed"

        df.loc[
            df["Delivery_Delay_Days"] < 0,
            "Delivery_Performance"
        ] = "Early"

    return df


# --------------------------------------------------
# 7. EMPLOYEE FEATURES
# --------------------------------------------------

def engineer_employee_features(df):

    if (
        "Monthly_Sales_Target" in df.columns
        and "Actual_Sales" in df.columns
    ):

        df["Monthly_Sales_Target"] = pd.to_numeric(
            df["Monthly_Sales_Target"], errors="coerce"
        )

        df["Actual_Sales"] = pd.to_numeric(
            df["Actual_Sales"], errors="coerce"
        )

        df["Target_Achievement_Percentage"] = (
            df["Actual_Sales"]
            .div(
                df["Monthly_Sales_Target"].where(
                    df["Monthly_Sales_Target"] != 0
                )
            ) * 100
        )

        df["Target_Achievement_Category"] = pd.cut(
            df["Target_Achievement_Percentage"],
            bins=[-float("inf"), 80, 100, float("inf")],
            labels=[
                "Below Target",
                "Near Target",
                "Target Achieved"
            ]
        )

    return df


# --------------------------------------------------
# 8. PROCESS EACH DATASET
# --------------------------------------------------

def process_dataset(file_path):

    print("\n" + "=" * 55)
    print(f"Processing: {file_path.name}")
    print("=" * 55)

    df = pd.read_csv(file_path)

    print("Original Shape:", df.shape)

    filename = file_path.name.lower()

    if "customer" in filename:
        df = engineer_customer_features(df)

    elif "order_details" in filename or "order_detail" in filename:
        df = engineer_sales_features(df)

    elif "order" in filename:
        df = engineer_order_features(df)

    elif "product" in filename:
        df = engineer_product_features(df)

    elif "delivery" in filename:
        df = engineer_delivery_features(df)

    elif "employee" in filename or "sale_employees" in filename:
        df = engineer_employee_features(df)

    output_file = OUTPUT_DIR / file_path.name

    df.to_csv(output_file, index=False)

    print("Final Shape:", df.shape)
    print("New Columns:", df.columns.tolist())
    print("Saved:", output_file.name)

    return df


# --------------------------------------------------
# 9. MAIN FUNCTION
# --------------------------------------------------

def main():

    if not INPUT_DIR.exists():

        print("Error: Cleaned data folder not found!")
        return

    csv_files = sorted(INPUT_DIR.glob("*_cleaned.csv"))

    if not csv_files:

        print("No cleaned CSV files found!")
        return

    print("\nFEATURE ENGINEERING STARTED")

    for file_path in csv_files:

        try:

            process_dataset(file_path)

        except Exception as error:

            print(f"Error in {file_path.name}: {error}")

    print("\n" + "=" * 55)
    print("FEATURE ENGINEERING COMPLETED")
    print("=" * 55)


if __name__ == "__main__":
    main()

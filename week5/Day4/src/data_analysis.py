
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

# Read directly from raw dataset
DATA_PATH = BASE_DIR / "data" / "raw" / "flipkart_sales.csv"

OUTPUT_DIR = BASE_DIR / "outputs"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# ==========================================
# 2. LOAD DATA
# ==========================================

def load_data():

    print("\n========== LOADING DATA ==========")
    print("Dataset:", DATA_PATH)

    if not DATA_PATH.exists():
        raise FileNotFoundError(f"Dataset not found: {DATA_PATH}")

    df = pl.read_csv(
        DATA_PATH,
        null_values=["", "NA", "N/A", "null", "NULL"]
    )

    # Convert data types
    df = df.with_columns([
        pl.col("Order_Date").str.to_date(strict=False),
        pl.col("Total_Amount").cast(pl.Float64, strict=False),
        pl.col("Quantity").cast(pl.Int64, strict=False),
        pl.col("Customer_Rating").cast(pl.Float64, strict=False),
        pl.col("Shipping_Days").cast(pl.Float64, strict=False),
        pl.col("Discount_Percent").cast(pl.Float64, strict=False),
    ])

    print("Dataset loaded successfully!")
    print("Rows:", df.height)
    print("Columns:", df.width)
    print("Shape:", df.shape)

    return df


# ==========================================
# 3. TOTAL REVENUE ANALYSIS
# ==========================================

def revenue_analysis(df):

    return df.select([
        pl.col("Total_Amount").sum().alias("Total_Revenue"),
        pl.col("Total_Amount").mean().alias("Average_Row_Value"),
        pl.col("Total_Amount").max().alias("Highest_Row_Value"),
        pl.col("Total_Amount").min().alias("Lowest_Row_Value"),
    ])


# ==========================================
# 4. TOTAL ORDERS ANALYSIS
# ==========================================

def orders_analysis(df):

    order_totals = df.group_by("Order_ID").agg([
        pl.col("Total_Amount").sum().alias("Order_Value"),
        pl.col("Quantity").sum().alias("Total_Quantity"),
    ])

    return order_totals.select([
        pl.len().alias("Total_Orders"),
        pl.col("Order_Value").mean().alias("Average_Order_Value"),
        pl.col("Total_Quantity").sum().alias("Total_Quantity_Sold"),
    ])


# ==========================================
# 5. BEST SELLING PRODUCTS
# ==========================================

def product_analysis(df):

    return (
        df.group_by("Product_Name")
        .agg([
            pl.col("Quantity").sum().alias("Total_Quantity_Sold"),
            pl.col("Total_Amount").sum().alias("Total_Revenue"),
        ])
        .sort("Total_Quantity_Sold", descending=True)
    )


# ==========================================
# 6. CATEGORY WISE SALES
# ==========================================

def category_analysis(df):

    return (
        df.group_by("Category")
        .agg([
            pl.col("Total_Amount").sum().alias("Total_Revenue"),
            pl.col("Quantity").sum().alias("Total_Quantity"),
            pl.len().alias("Total_Records"),
        ])
        .sort("Total_Revenue", descending=True)
    )


# ==========================================
# 7. BRAND PERFORMANCE
# ==========================================

def brand_analysis(df):

    return (
        df.group_by("Brand")
        .agg([
            pl.col("Total_Amount").sum().alias("Total_Revenue"),
            pl.col("Quantity").sum().alias("Total_Quantity"),
            pl.col("Customer_Rating").mean().alias("Average_Rating"),
        ])
        .sort("Total_Revenue", descending=True)
    )


# ==========================================
# 8. CITY WISE SALES
# ==========================================

def city_analysis(df):

    return (
        df.group_by("City")
        .agg([
            pl.col("Total_Amount").sum().alias("Total_Revenue"),
            pl.col("Order_ID").n_unique().alias("Total_Orders"),
            pl.col("Customer_ID").n_unique().alias("Unique_Customers"),
        ])
        .sort("Total_Revenue", descending=True)
    )


# ==========================================
# 9. STATE WISE SALES
# ==========================================

def state_analysis(df):

    return (
        df.group_by("State")
        .agg([
            pl.col("Total_Amount").sum().alias("Total_Revenue"),
            pl.col("Order_ID").n_unique().alias("Total_Orders"),
            pl.col("Customer_ID").n_unique().alias("Unique_Customers"),
        ])
        .sort("Total_Revenue", descending=True)
    )


# ==========================================
# 10. PAYMENT MODE ANALYSIS
# ==========================================

def payment_analysis(df):

    result = df.group_by("Payment_Mode").agg([
        pl.len().alias("Total_Transactions"),
        pl.col("Total_Amount").sum().alias("Total_Revenue"),
    ])

    return result.with_columns(
        (
            pl.col("Total_Transactions")
            / pl.col("Total_Transactions").sum() * 100
        ).round(2).alias("Percentage")
    )


# ==========================================
# 11. ORDER STATUS ANALYSIS
# ==========================================

def status_analysis(df):

    return (
        df.group_by("Order_Status")
        .agg([
            pl.col("Order_ID").n_unique().alias("Total_Orders"),
            pl.col("Total_Amount").sum().alias("Total_Revenue"),
            pl.col("Shipping_Days").mean().alias("Average_Shipping_Days"),
        ])
        .sort("Total_Orders", descending=True)
    )


# ==========================================
# 12. CUSTOMER RATING ANALYSIS
# ==========================================

def rating_analysis(df):

    return (
        df.filter(pl.col("Customer_Rating").is_not_null())
        .group_by("Customer_Rating")
        .agg(pl.len().alias("Total_Reviews"))
        .sort("Customer_Rating")
    )


# ==========================================
# 13. MONTHLY SALES TRENDS
# ==========================================

def monthly_analysis(df):

    return (
        df.filter(pl.col("Order_Date").is_not_null())
        .group_by(
            pl.col("Order_Date").dt.strftime("%Y-%m").alias("Month")
        )
        .agg([
            pl.col("Total_Amount").sum().alias("Monthly_Revenue"),
            pl.col("Order_ID").n_unique().alias("Total_Orders"),
        ])
        .sort("Month")
        .with_columns(
            (
                (
                    pl.col("Monthly_Revenue")
                    / pl.col("Monthly_Revenue").shift(1) - 1
                ) * 100
            ).round(2).alias("MoM_Growth_Percent")
        )
    )


# ==========================================
# 14. KPI SUMMARY
# ==========================================

def kpi_analysis(df):

    order_totals = df.group_by("Order_ID").agg(
        pl.col("Total_Amount").sum().alias("Order_Value")
    )

    average_order_value = order_totals.select(
        pl.col("Order_Value").mean()
    ).item()

    return df.select([
        pl.col("Total_Amount").sum().alias("Total_Revenue"),
        pl.col("Order_ID").n_unique().alias("Total_Orders"),
        pl.col("Customer_ID").n_unique().alias("Total_Customers"),
        pl.col("Quantity").sum().alias("Total_Quantity_Sold"),
        pl.col("Customer_Rating").mean().round(2).alias("Average_Rating"),
        pl.col("Discount_Percent").mean().round(2).alias("Average_Discount"),
    ]).with_columns(
        pl.lit(average_order_value).alias("Average_Order_Value")
    )


# ==========================================
# 15. SAVE ALL ANALYSIS RESULTS
# ==========================================

def save_results(results):

    combined = []

    for name, result in results.items():

        tagged = result.with_columns(
            pl.lit(name).alias("Analysis_Type")
        )

        combined.append(tagged)

    final_df = pl.concat(combined, how="diagonal_relaxed")

    output_path = OUTPUT_DIR / "data_analysis.csv"

    final_df.write_csv(output_path)

    if not output_path.exists():
        raise FileNotFoundError("Analysis output file was not created!")

    print("\n========== ANALYSIS EXPORT ==========")
    print("Analysis saved successfully!")
    print("Output:", output_path)
    print("Rows:", final_df.height)
    print("Columns:", final_df.width)

    return final_df


# ==========================================
# 16. MAIN FUNCTION
# ==========================================

def main():

    df = load_data()

    results = {
        "Revenue Analysis": revenue_analysis(df),
        "Orders Analysis": orders_analysis(df),
        "Best Selling Products": product_analysis(df).head(10),
        "Category Analysis": category_analysis(df),
        "Brand Analysis": brand_analysis(df),
        "City Analysis": city_analysis(df),
        "State Analysis": state_analysis(df),
        "Payment Analysis": payment_analysis(df),
        "Order Status Analysis": status_analysis(df),
        "Customer Rating Analysis": rating_analysis(df),
        "Monthly Sales Analysis": monthly_analysis(df),
        "KPI Summary": kpi_analysis(df),
    }

    for name, result in results.items():

        print(f"\n========== {name} ==========")
        print(result)

    save_results(results)

    print("\nData Analysis Completed Successfully!")


# ==========================================
# 17. EXECUTION
# ==========================================

if __name__ == "__main__":

    try:
        main()

    except Exception as error:
        print("\nPROJECT EXECUTION FAILED!")
        print("Error:", error)
        raise

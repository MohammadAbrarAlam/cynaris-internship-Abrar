from pathlib import Path

import matplotlib.pyplot as plt
import polars as pl
import seaborn as sns

# ==========================================
# 1. PROJECT PATHS
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = BASE_DIR / "data" / "cleaned" / "flipkart_sales_cleaned.csv"

FIGURE_DIR = BASE_DIR / "outputs" / "figures"

FIGURE_DIR.mkdir(parents=True, exist_ok=True)


# ==========================================
# 2. LOAD DATA
# ==========================================


def load_data():

    if not DATA_FILE.exists():
        raise FileNotFoundError(f"Dataset not found: {DATA_FILE}")

    df = pl.read_csv(DATA_FILE)

    print("Dataset loaded successfully!")
    print("Shape:", df.shape)

    return df


# ==========================================
# 3. SET VISUALIZATION STYLE
# ==========================================


def set_plot_style():

    sns.set_theme(style="whitegrid")

    plt.rcParams["figure.figsize"] = (10, 6)
    plt.rcParams["font.size"] = 11


# ==========================================
# 4. TOP 10 PRODUCTS BY SALES
# ==========================================


def plot_top_products(df):

    data = (
        df.group_by("Product_Name")
        .agg(pl.col("Total_Amount").sum().alias("Total_Sales"))
        .sort("Total_Sales", descending=True)
        .head(10)
        .sort("Total_Sales")
    )

    plt.figure(figsize=(12, 7))

    sns.barplot(data=data.to_pandas(), x="Total_Sales", y="Product_Name")

    plt.title("Top 10 Products by Sales")
    plt.xlabel("Total Sales")
    plt.ylabel("Product Name")

    plt.tight_layout()

    plt.savefig(FIGURE_DIR / "top_10_products.png")
    plt.close()


# ==========================================
# 5. CATEGORY-WISE SALES
# ==========================================


def plot_category_sales(df):

    data = (
        df.group_by("Category")
        .agg(pl.col("Total_Amount").sum().alias("Total_Sales"))
        .sort("Total_Sales", descending=True)
    )

    plt.figure(figsize=(10, 6))

    sns.barplot(data=data.to_pandas(), x="Category", y="Total_Sales")

    plt.title("Category-Wise Sales")
    plt.xlabel("Category")
    plt.ylabel("Total Sales")

    plt.xticks(rotation=30)
    plt.tight_layout()

    plt.savefig(FIGURE_DIR / "category_sales.png")
    plt.close()


# ==========================================
# 6. BRAND-WISE SALES
# ==========================================


def plot_brand_sales(df):

    data = (
        df.group_by("Brand")
        .agg(pl.col("Total_Amount").sum().alias("Total_Sales"))
        .sort("Total_Sales", descending=True)
        .head(10)
    )

    plt.figure(figsize=(12, 6))

    sns.barplot(data=data.to_pandas(), x="Total_Sales", y="Brand")

    plt.title("Top 10 Brands by Sales")
    plt.xlabel("Total Sales")
    plt.ylabel("Brand")

    plt.tight_layout()

    plt.savefig(FIGURE_DIR / "brand_sales.png")
    plt.close()


# ==========================================
# 7. CITY-WISE SALES
# ==========================================


def plot_city_sales(df):

    data = (
        df.group_by("City")
        .agg(pl.col("Total_Amount").sum().alias("Total_Sales"))
        .sort("Total_Sales", descending=True)
        .head(10)
    )

    plt.figure(figsize=(12, 6))

    sns.barplot(data=data.to_pandas(), x="Total_Sales", y="City")

    plt.title("Top 10 Cities by Sales")
    plt.xlabel("Total Sales")
    plt.ylabel("City")

    plt.tight_layout()

    plt.savefig(FIGURE_DIR / "city_sales.png")
    plt.close()


# ==========================================
# 8. PAYMENT MODE DISTRIBUTION
# ==========================================


def plot_payment_mode(df):

    data = (
        df.group_by("Payment_Mode")
        .agg(pl.len().alias("Order_Count"))
        .sort("Order_Count", descending=True)
    )

    plt.figure(figsize=(8, 8))

    plt.pie(
        data["Order_Count"].to_list(),
        labels=data["Payment_Mode"].to_list(),
        autopct="%1.1f%%",
        startangle=90,
    )

    plt.title("Payment Mode Distribution")

    plt.tight_layout()

    plt.savefig(FIGURE_DIR / "payment_mode.png")
    plt.close()


# ==========================================
# 9. ORDER STATUS DISTRIBUTION
# ==========================================


def plot_order_status(df):

    data = (
        df.group_by("Order_Status")
        .agg(pl.len().alias("Order_Count"))
        .sort("Order_Count", descending=True)
    )

    plt.figure(figsize=(9, 6))

    sns.barplot(data=data.to_pandas(), x="Order_Status", y="Order_Count")

    plt.title("Order Status Distribution")
    plt.xlabel("Order Status")
    plt.ylabel("Number of Records")

    plt.xticks(rotation=30)
    plt.tight_layout()

    plt.savefig(FIGURE_DIR / "order_status.png")
    plt.close()


# ==========================================
# 10. CUSTOMER RATING DISTRIBUTION
# ==========================================


def plot_customer_ratings(df):

    data = (
        df.filter(pl.col("Customer_Rating").is_not_null())
        .select("Customer_Rating")
        .to_pandas()
    )

    plt.figure(figsize=(9, 6))

    sns.histplot(data=data, x="Customer_Rating", bins=5, kde=True)

    plt.title("Customer Rating Distribution")
    plt.xlabel("Customer Rating")
    plt.ylabel("Frequency")

    plt.tight_layout()

    plt.savefig(FIGURE_DIR / "customer_ratings.png")
    plt.close()


# ==========================================
# 11. MONTHLY SALES TREND
# ==========================================


def plot_monthly_sales(df):

    data = (
        df.with_columns(
            pl.col("Order_Date").str.to_date(strict=False).alias("Order_Date")
        )
        .filter(pl.col("Order_Date").is_not_null())
        .with_columns(pl.col("Order_Date").dt.strftime("%Y-%m").alias("Month"))
        .group_by("Month")
        .agg(pl.col("Total_Amount").sum().alias("Total_Sales"))
        .sort("Month")
    )

    plt.figure(figsize=(12, 6))

    sns.lineplot(data=data.to_pandas(), x="Month", y="Total_Sales", marker="o")

    plt.title("Monthly Sales Trend")
    plt.xlabel("Month")
    plt.ylabel("Total Sales")

    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.savefig(FIGURE_DIR / "monthly_sales.png")
    plt.close()


# ==========================================
# 12. QUANTITY VS SALES
# ==========================================


def plot_quantity_vs_sales(df):

    data = df.select(["Quantity", "Total_Amount"]).drop_nulls().to_pandas()

    plt.figure(figsize=(10, 6))

    sns.scatterplot(data=data, x="Quantity", y="Total_Amount")

    plt.title("Quantity vs Total Amount")
    plt.xlabel("Quantity")
    plt.ylabel("Total Amount")

    plt.tight_layout()

    plt.savefig(FIGURE_DIR / "quantity_vs_sales.png")
    plt.close()


# ==========================================
# 13. RUN ALL VISUALIZATIONS
# ==========================================


def main():

    print("\n========== FLIPKART SALES VISUALIZATION ==========")

    df = load_data()

    set_plot_style()

    plot_top_products(df)
    plot_category_sales(df)
    plot_brand_sales(df)
    plot_city_sales(df)
    plot_payment_mode(df)
    plot_order_status(df)
    plot_customer_ratings(df)
    plot_monthly_sales(df)
    plot_quantity_vs_sales(df)

    print("\nAll visualizations generated successfully!")
    print("Charts saved at:", FIGURE_DIR)


# ==========================================
# 14. EXECUTION
# ==========================================

if __name__ == "__main__":
    main()

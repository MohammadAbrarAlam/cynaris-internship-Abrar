def perform_eda(df):

    print("\n" + "=" * 50)
    print("          SALES DATASET - EDA")
    print("=" * 50)

    # 1. Dataset Information
    print("\n1. DATASET INFORMATION")
    print("-" * 50)

    print("Rows:", df.shape[0])
    print("Columns:", df.shape[1])
    print("\nColumn Names:")
    print(df.columns.tolist())

    # 2. First 5 Rows
    print("\n2. FIRST 5 ROWS")
    print("-" * 50)

    print(df.head())

    # 3. Dataset Structure
    print("\n3. DATASET STRUCTURE")
    print("-" * 50)

    print(df.info())

    # 4. Missing Values
    print("\n4. MISSING VALUES")
    print("-" * 50)

    print(df.isnull().sum())

    # 5. Duplicate Records
    print("\n5. DUPLICATE RECORDS")
    print("-" * 50)

    print("Duplicate Rows:", df.duplicated().sum())

    # 6. Statistical Summary
    print("\n6. STATISTICAL SUMMARY")
    print("-" * 50)

    print(df.describe())

    # 7. Total Sales
    print("\n7. TOTAL SALES")
    print("-" * 50)

    print("Total Revenue:", df["Total_Sales"].sum())

    # 8. Average Sales
    print("\n8. AVERAGE SALES")
    print("-" * 50)

    print("Average Sales:", df["Total_Sales"].mean())

    # 9. Product-wise Sales
    print("\n9. PRODUCT-WISE SALES")
    print("-" * 50)

    product_sales = df.groupby("Product")["Total_Sales"].sum()

    print(product_sales.sort_values(ascending=False))

    # 10. City-wise Sales
    print("\n10. CITY-WISE SALES")
    print("-" * 50)

    city_sales = df.groupby("City")["Total_Sales"].sum()

    print(city_sales.sort_values(ascending=False))

    # 11. Category-wise Sales
    print("\n11. CATEGORY-WISE SALES")
    print("-" * 50)

    category_sales = df.groupby("Category")["Total_Sales"].sum()

    print(category_sales)

    # 12. Payment Mode Analysis
    print("\n12. PAYMENT MODE ANALYSIS")
    print("-" * 50)

    print(df["Payment_Mode"].value_counts())

    # 13. Monthly Sales
    print("\n13. MONTHLY SALES")
    print("-" * 50)

    monthly_sales = df.groupby(df["Order_Date"].dt.to_period("M"))["Total_Sales"].sum()

    print(monthly_sales)

    print("\n" + "=" * 50)
    print("             EDA COMPLETED")
    print("=" * 50)


if __name__ == "__main__":
    from data_loader import load_data

    df = load_data()

    perform_eda(df)

from pathlib import Path
from time import perf_counter

try:
    import polars as pl
except ModuleNotFoundError as exc:
    raise SystemExit(
        "Polars is not installed. Install it with: python -m pip install polars"
    ) from exc

BASE_DIR = Path(__file__).resolve().parents[1]
CSV_FILE = BASE_DIR / "data" / "cleaned" / "flipkart_sales_100k.csv"

start = perf_counter()
df = pl.read_csv(CSV_FILE, try_parse_dates=True)
load_time = (perf_counter() - start) * 1000

print("Polars dataset shape:", df.shape)
print(f"Loading time: {load_time:.3f} ms")

operations = {
    "1_Total_Revenue": lambda: df.select(pl.col("Total_Amount").sum()),
    "2_Total_Orders": lambda: df.select(pl.len().alias("total_orders")),
    "3_Top_Products": lambda: (
        df.group_by("Product_Name")
        .agg(pl.col("Total_Amount").sum().alias("revenue"))
        .sort("revenue", descending=True)
        .head(10)
    ),
    "4_State_Wise_Sales": lambda: (
        df.group_by("State")
        .agg(pl.col("Total_Amount").sum().alias("revenue"))
        .sort("revenue", descending=True)
    ),
    "5_Monthly_Sales": lambda: (
        df.with_columns(
            pl.col("Order_Date").str.to_datetime(strict=False).alias("parsed_date")
        )
        .group_by_dynamic("parsed_date", every="1mo")
        .agg(pl.col("Total_Amount").sum().alias("monthly_revenue"))
        .sort("parsed_date")
    ),
}

for name, operation in operations.items():
    start = perf_counter()
    result = operation()
    elapsed = (perf_counter() - start) * 1000

    print(f"\n{name}")
    print(f"Execution time: {elapsed:.3f} ms")
    print(result.head(10))

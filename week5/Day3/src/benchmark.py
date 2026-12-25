import gc
import importlib
import time
from pathlib import Path

import duckdb
import pandas as pd

pl = importlib.import_module("polars")

# ==========================================
# 1. PROJECT PATHS
# ==========================================

BASE_DIR = Path(__file__).resolve().parents[1]

CSV_FILE = BASE_DIR / "data" / "cleaned" / "flipkart_sales_100k.csv"

REPORT_DIR = BASE_DIR / "reports"
REPORT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = REPORT_DIR / "benchmark_results.csv"

if not CSV_FILE.exists():
    raise FileNotFoundError(f"Dataset not found: {CSV_FILE}")

# ==========================================
# 2. CONFIGURATION
# ==========================================

REPEATS = 5

results = []

print("=" * 75)
print("PANDAS vs DUCKDB vs POLARS BENCHMARK")
print("=" * 75)


# ==========================================
# 3. HELPER FUNCTIONS
# ==========================================


def measure_time(operation):
    """Measure average execution time in milliseconds."""

    timings = []

    for _ in range(REPEATS):
        gc.collect()

        start = time.perf_counter()

        output = operation()

        elapsed = (time.perf_counter() - start) * 1000

        timings.append(elapsed)

        del output

    return sum(timings) / len(timings)


def save_result(tool, operation, elapsed):

    results.append(
        {
            "Technology": tool,
            "Operation": operation,
            "Execution_Time_ms": round(elapsed, 3),
        }
    )

    print(f"{tool:<18} | {operation:<22} | {elapsed:>10.3f} ms")


# ==========================================
# 4. LOAD DATASETS
# ==========================================

print("\n[1] Loading datasets...")

# Pandas
start = time.perf_counter()

pandas_df = pd.read_csv(CSV_FILE)

pandas_load = (time.perf_counter() - start) * 1000

# Polars
start = time.perf_counter()

polars_df = pl.read_csv(CSV_FILE, try_parse_dates=True)

polars_load = (time.perf_counter() - start) * 1000

# DuckDB
con = duckdb.connect(database=":memory:")

csv_path = CSV_FILE.as_posix().replace("'", "''")

start = time.perf_counter()

con.execute(f"""
    CREATE TABLE sales AS
    SELECT *
    FROM read_csv_auto('{csv_path}')
""")

duckdb_load = (time.perf_counter() - start) * 1000

print("\nDataset shape:", pandas_df.shape)

print(f"Pandas loading: {pandas_load:.3f} ms")
print(f"Polars loading: {polars_load:.3f} ms")
print(f"DuckDB table loading: {duckdb_load:.3f} ms")


# ==========================================
# 5. LOADING TIME RESULTS
# ==========================================

save_result("Pandas", "CSV_Loading", pandas_load)

save_result("Polars", "CSV_Loading", polars_load)

save_result("DuckDB_Table", "CSV_Loading", duckdb_load)


# ==========================================
# 6. DUCKDB ANALYTICAL QUERIES
# ==========================================

duckdb_queries = {
    "Total_Revenue": """
        SELECT SUM(Total_Amount) AS total_revenue
        FROM sales
    """,
    "Total_Orders": """
        SELECT COUNT(*) AS total_orders
        FROM sales
    """,
    "Top_Products": """
        SELECT
            Product_Name,
            SUM(Total_Amount) AS revenue
        FROM sales
        GROUP BY Product_Name
        ORDER BY revenue DESC
        LIMIT 10
    """,
    "State_Wise_Sales": """
        SELECT
            State,
            SUM(Total_Amount) AS revenue
        FROM sales
        GROUP BY State
        ORDER BY revenue DESC
    """,
    "Monthly_Sales": """
        SELECT
            DATE_TRUNC(
                'month',
                CAST(Order_Date AS DATE)
            ) AS sales_month,
            SUM(Total_Amount) AS monthly_revenue
        FROM sales
        GROUP BY sales_month
        ORDER BY sales_month
    """,
}


# ==========================================
# 7. PANDAS OPERATIONS
# ==========================================

# Parse dates before benchmarking so that
# the monthly operation measures aggregation.

pandas_df["Order_Date"] = pd.to_datetime(pandas_df["Order_Date"])

pandas_operations = {
    "Total_Revenue": lambda: pandas_df["Total_Amount"].sum(),
    "Total_Orders": lambda: len(pandas_df),
    "Top_Products": lambda: (
        pandas_df.groupby("Product_Name")["Total_Amount"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    ),
    "State_Wise_Sales": lambda: (
        pandas_df.groupby("State")["Total_Amount"].sum().sort_values(ascending=False)
    ),
    "Monthly_Sales": lambda: (
        pandas_df.groupby(pandas_df["Order_Date"].dt.to_period("M"))["Total_Amount"]
        .sum()
        .sort_index()
    ),
}


# ==========================================
# 8. POLARS OPERATIONS
# ==========================================

# Parse and sort date column BEFORE benchmarking.

polars_df = polars_df.with_columns(
    pl.col("Order_Date").cast(pl.Date, strict=False).alias("parsed_date")
).sort("parsed_date")

polars_operations = {
    "Total_Revenue": lambda: polars_df.select(pl.col("Total_Amount").sum()),
    "Total_Orders": lambda: polars_df.select(pl.len().alias("total_orders")),
    "Top_Products": lambda: (
        polars_df.group_by("Product_Name")
        .agg(pl.col("Total_Amount").sum().alias("revenue"))
        .sort("revenue", descending=True)
        .head(10)
    ),
    "State_Wise_Sales": lambda: (
        polars_df.group_by("State")
        .agg(pl.col("Total_Amount").sum().alias("revenue"))
        .sort("revenue", descending=True)
    ),
    "Monthly_Sales": lambda: (
        polars_df.group_by_dynamic("parsed_date", every="1mo")
        .agg(pl.col("Total_Amount").sum().alias("monthly_revenue"))
        .sort("parsed_date")
    ),
}


# ==========================================
# 9. RUN BENCHMARKS
# ==========================================

print("\n[2] Running analytical benchmarks...\n")

print(f"{'Technology':<18} | {'Operation':<22} | {'Average Time':>15}")

print("-" * 75)

for operation, query in duckdb_queries.items():
    # DuckDB
    duck_time = measure_time(lambda q=query: con.execute(q).fetchdf())

    save_result("DuckDB_Table", operation, duck_time)

    # Pandas
    pandas_time = measure_time(pandas_operations[operation])

    save_result("Pandas", operation, pandas_time)

    # Polars
    polars_time = measure_time(polars_operations[operation])

    save_result("Polars", operation, polars_time)


# ==========================================
# 10. SAVE BENCHMARK RESULTS
# ==========================================

results_df = pd.DataFrame(results)

results_df.to_csv(OUTPUT_FILE, index=False)


# ==========================================
# 11. PERFORMANCE SUMMARY
# ==========================================

print("\n" + "=" * 75)

print("AVERAGE ANALYTICAL EXECUTION TIME")

print("=" * 75)

analytical_results = results_df[results_df["Operation"] != "CSV_Loading"]

summary = (
    analytical_results.groupby("Technology")["Execution_Time_ms"].mean().sort_values()
)

print(summary)


# ==========================================
# 12. FINAL RESULTS
# ==========================================

print("\nFull benchmark results:")

print(results_df.to_string(index=False))

print("\nResults saved successfully!")

print("Output:", OUTPUT_FILE)

con.close()

print("\nBenchmark completed successfully!")


from pathlib import Path
from time import perf_counter

import duckdb

BASE_DIR = Path(__file__).resolve().parents[1]

CSV_FILE = (
    BASE_DIR / "data" / "cleaned" /
    "flipkart_sales_100k.csv"
)

# Create DuckDB connection
con = duckdb.connect(database=":memory:")

# Read CSV directly using DuckDB
csv_path = CSV_FILE.as_posix().replace("'", "''")

con.execute(f"""
    CREATE VIEW sales AS
    SELECT *
    FROM read_csv_auto('{csv_path}')
""")

# Five analytical SQL queries
queries = {
    "1_Total_Revenue": """
        SELECT SUM(Total_Amount) AS total_revenue
        FROM sales
    """,

    "2_Total_Orders": """
        SELECT COUNT(*) AS total_orders
        FROM sales
    """,

    "3_Top_Products": """
        SELECT Product_Name,
               SUM(Total_Amount) AS revenue
        FROM sales
        GROUP BY Product_Name
        ORDER BY revenue DESC
        LIMIT 10
    """,

    "4_State_Wise_Sales": """
        SELECT State,
               SUM(Total_Amount) AS revenue
        FROM sales
        GROUP BY State
        ORDER BY revenue DESC
    """,

    "5_Monthly_Sales": """
        SELECT
            DATE_TRUNC('month',
                CAST(Order_Date AS DATE)) AS sales_month,
            SUM(Total_Amount) AS monthly_revenue
        FROM sales
        GROUP BY sales_month
        ORDER BY sales_month
    """
}

# Execute and benchmark queries
for name, query in queries.items():

    start = perf_counter()

    result = con.execute(query).fetchdf()

    end = perf_counter()

    print(f"\n{'=' * 50}")
    print(name)
    print(f"Execution time: {(end-start)*1000:.3f} ms")
    print(result.head(10))

con.close()

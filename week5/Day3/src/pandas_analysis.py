import pandas as pd
from pathlib import Path
from time import perf_counter

BASE_DIR = Path(__file__).resolve().parents[1]
CSV_FILE = BASE_DIR / "data" / "cleaned" / "flipkart_sales_100k.csv"

start = perf_counter()
df = pd.read_csv(CSV_FILE)
load_time = (perf_counter() - start) * 1000

print("Pandas dataset shape:", df.shape)
print(f"Loading time: {load_time:.3f} ms")

operations = {
    "1_Total_Revenue": lambda: df["Total_Amount"].sum(),
    "2_Total_Orders": lambda: len(df),
    "3_Top_Products": lambda: (
        df.groupby("Product_Name")["Total_Amount"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    ),
    "4_State_Wise_Sales": lambda: (
        df.groupby("State")["Total_Amount"].sum().sort_values(ascending=False)
    ),
    "5_Monthly_Sales": lambda: (
        df.assign(Order_Date=pd.to_datetime(df["Order_Date"]))
        .groupby(pd.Grouper(key="Order_Date", freq="MS"))["Total_Amount"]
        .sum()
    ),
}

for name, operation in operations.items():
    start = perf_counter()
    result = operation()
    elapsed = (perf_counter() - start) * 1000

    print(f"\n{name}")
    print(f"Execution time: {elapsed:.3f} ms")
    print(result.head(10) if hasattr(result, "head") else result)

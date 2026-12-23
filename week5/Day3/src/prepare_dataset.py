
from pathlib import Path

import pandas as pd

# Project root directory
BASE_DIR = Path(__file__).resolve().parents[1]

# Input and output paths
INPUT_FILE = BASE_DIR / "data" / "raw" / "flipkart_sales.csv"

OUTPUT_DIR = BASE_DIR / "data" / "cleaned"
OUTPUT_FILE = OUTPUT_DIR / "flipkart_sales_100k.csv"

# Automatically create output directory
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Check input file
if not INPUT_FILE.exists():
    raise FileNotFoundError(
        f"Input CSV not found: {INPUT_FILE}"
    )

# Read original dataset
df = pd.read_csv(INPUT_FILE)

print("Original dataset shape:", df.shape)

# Generate 100,000 rows
df_100k = df.sample(
    n=100_000,
    replace=True,
    random_state=42
).reset_index(drop=True)

# Generate unique synthetic order IDs
df_100k["Order_ID"] = [
    f"FLP{i:06d}" for i in range(1, 100_001)
]

# Save generated dataset
df_100k.to_csv(OUTPUT_FILE, index=False)

print("\nDataset successfully created!")
print("Final shape:", df_100k.shape)
print("Saved at:", OUTPUT_FILE)

print("\nFirst five records:")
print(df_100k.head())

print("\nFile exists:", OUTPUT_FILE.exists())

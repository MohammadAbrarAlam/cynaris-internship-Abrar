from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "sale_dataset.csv"


def load_data():

    df = pd.read_csv(DATA_PATH)

    df["Order_Date"] = pd.to_datetime(df["Order_Date"])

    print("Dataset Loaded Successfully!")

    print("Shape:", df.shape)

    print(df.head())

    return df

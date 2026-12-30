import math
import sys
from pathlib import Path

import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy.engine import URL, Engine

# Allow this utility to run directly from the database directory.
BASE_DIR = Path(__file__).resolve().parent.parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from Vanna_AI.config import (
    MYSQL_DATABASE,
    MYSQL_HOST,
    MYSQL_PASSWORD,
    MYSQL_PORT,
    MYSQL_USER,
)

# Input and output files
CSV_PATH = BASE_DIR / "data" / "online_sale_data.csv"
SQL_PATH = BASE_DIR / "database" / "online_sales.sql"

TABLE_NAME = "online_sales"


def get_engine() -> Engine:
    """Create a SQLAlchemy engine for the configured MySQL database."""

    if MYSQL_USER is None or MYSQL_PASSWORD is None:
        raise ValueError("MYSQL_USER and MYSQL_PASSWORD must be configured.")

    connection_url = URL.create(
        "mysql+pymysql",
        username=MYSQL_USER,
        password=MYSQL_PASSWORD,
        host=MYSQL_HOST,
        port=MYSQL_PORT,
        database=MYSQL_DATABASE,
    )
    return create_engine(connection_url)


def sql_value(value):
    """Convert Python/Pandas values into MySQL-compatible SQL values."""

    if pd.isna(value):
        return "NULL"

    if isinstance(value, (pd.Timestamp,)):
        return f"'{value.strftime('%Y-%m-%d')}'"

    if isinstance(value, (int,)):
        return str(value)

    if isinstance(value, (float,)):
        if not math.isfinite(value):
            return "NULL"
        return str(value)

    # Escape special characters in strings
    value = str(value)
    value = value.replace("\\", "\\\\").replace("'", "''")

    return f"'{value}'"


def main():
    if not CSV_PATH.exists():
        print(f"CSV file not found: {CSV_PATH}")
        return

    # Load CSV
    df = pd.read_csv(CSV_PATH)

    # Convert Order_Date into date format
    df["Order_Date"] = pd.to_datetime(
        df["Order_Date"], errors="coerce"
    )

    print("CSV loaded successfully!")
    print("Rows:", len(df))
    print("Columns:", len(df.columns))

    # Generate CREATE TABLE statement
    column_definitions = []

    for column in df.columns:
        if column == "Order_ID":
            sql_type = "VARCHAR(50) PRIMARY KEY"
        elif column == "Order_Date":
            sql_type = "DATE"
        elif pd.api.types.is_integer_dtype(df[column]):
            sql_type = "INT"
        elif pd.api.types.is_numeric_dtype(df[column]):
            sql_type = "DOUBLE"
        else:
            sql_type = "VARCHAR(255)"

        column_definitions.append(
            f"`{column}` {sql_type}"
        )

    create_table = f"""
CREATE TABLE IF NOT EXISTS `{TABLE_NAME}` (
    {', '.join(column_definitions)}
);
"""

    # Generate INSERT statement
    columns = ", ".join(f"`{col}`" for col in df.columns)

    insert_statements = []

    for _, row in df.iterrows():
        values = ", ".join(sql_value(value) for value in row)

        insert_statements.append(
            f"({values})"
        )

    insert_values = ",\n".join(insert_statements)

    insert_sql = f"""
INSERT IGNORE INTO `{TABLE_NAME}` ({columns})
VALUES
{insert_values};
"""

    # Write SQL file
    with open(SQL_PATH, "w", encoding="utf-8") as file:
        file.write("-- Generated from online_sale_data.csv\n")
        file.write("CREATE DATABASE IF NOT EXISTS online_sales_db;\n")
        file.write("USE online_sales_db;\n\n")
        file.write(create_table)
        file.write(insert_sql)

    print("\nSQL file generated successfully!")
    print("Output:", SQL_PATH)
    print("Total records:", len(df))


if __name__ == "__main__":
    main()

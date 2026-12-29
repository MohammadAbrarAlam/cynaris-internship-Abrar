import os
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL
from sqlalchemy.exc import SQLAlchemyError

# ==========================================
# 1. PROJECT CONFIGURATION
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "meesho_sales_data.csv"
SQL_PATH = BASE_DIR / "meesho_sales.sql"

DATABASE_NAME = "meesho_db"
TABLE_NAME = "meesho_sales_table"

# ==========================================
# 2. MYSQL CONNECTION CONFIGURATION
# ==========================================

load_dotenv(BASE_DIR / ".env")

DB_USER = os.getenv("DB_USER", "root")
DB_PASSWORD = os.getenv("DB_PASSWORD", "")
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = os.getenv("DB_PORT", "3306")
DB_NAME = os.getenv("DB_NAME", DATABASE_NAME)

DATABASE_URL = URL.create(
    "mysql+pymysql",
    username=DB_USER,
    password=DB_PASSWORD,
    host=DB_HOST,
    port=int(DB_PORT),
    database=DB_NAME,
)

engine = create_engine(DATABASE_URL, pool_pre_ping=True)

# ==========================================
# 3. LOAD CSV
# ==========================================


def load_csv():

    df = pd.read_csv(DATA_PATH)

    print("CSV loaded successfully!")
    print("Dataset shape:", df.shape)

    return df


# ==========================================
# 4. SQL DATA TYPE CONVERSION
# ==========================================


def get_sql_type(dtype):

    if pd.api.types.is_integer_dtype(dtype):
        return "BIGINT"

    elif pd.api.types.is_float_dtype(dtype):
        return "DOUBLE"

    elif pd.api.types.is_bool_dtype(dtype):
        return "BOOLEAN"

    else:
        return "TEXT"


# ==========================================
# 5. GENERATE SQL FILE
# ==========================================


def generate_sql_file():

    df = load_csv()

    columns = []

    for column, dtype in df.dtypes.items():
        sql_type = get_sql_type(dtype)

        columns.append(f"`{column}` {sql_type}")

    create_database = f"CREATE DATABASE IF NOT EXISTS `{DATABASE_NAME}`;\n"

    use_database = f"USE `{DATABASE_NAME}`;\n"

    create_table = f"""
DROP TABLE IF EXISTS `{TABLE_NAME}`;

CREATE TABLE `{TABLE_NAME}` (
    {", ".join(columns)}
);
"""

    def sql_value(value):

        if pd.isna(value):
            return "NULL"

        if isinstance(value, (bool,)):
            return "TRUE" if value else "FALSE"

        if isinstance(value, (int, float)):
            return str(value)

        value = str(value)

        value = value.replace("\\", "\\\\").replace("'", "''")

        return f"'{value}'"

    insert_queries = []

    column_names = ", ".join(f"`{column}`" for column in df.columns)

    for row in df.itertuples(index=False, name=None):
        values = ", ".join(sql_value(value) for value in row)

        query = f"INSERT INTO `{TABLE_NAME}` ({column_names}) VALUES ({values});"

        insert_queries.append(query)

    sql_content = (
        create_database + use_database + create_table + "\n" + "\n".join(insert_queries)
    )

    SQL_PATH.write_text(sql_content, encoding="utf-8")

    print("\nSQL file created successfully!")
    print("Output:", SQL_PATH)
    print("Total INSERT statements:", len(insert_queries))
    print("Total rows exported:", len(df))


# ==========================================
# 6. TEST MYSQL CONNECTION
# ==========================================


def test_connection():

    try:
        with engine.connect() as connection:
            result = connection.execute(text("SELECT DATABASE()"))

            print("\nMySQL connected successfully!")

            print("Connected database:", result.scalar())

        return True

    except SQLAlchemyError as error:
        print("\nMySQL connection failed!")
        print("Error:", error)

        return False


# ==========================================
# 7. MAIN EXECUTION
# ==========================================

if __name__ == "__main__":
    generate_sql_file()

    test_connection()

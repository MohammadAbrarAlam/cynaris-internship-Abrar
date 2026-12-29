from sqlalchemy import inspect
from sqlalchemy.exc import SQLAlchemyError

if __package__:
    from .db_connection import engine
else:
    from db_connection import engine


def get_database_schema():
    """
    Retrieve database schema information from MySQL.
    """

    inspector = inspect(engine)

    schema_info = {}

    # Get all table names
    tables = inspector.get_table_names()

    for table in tables:
        columns = inspector.get_columns(table)

        column_info = []

        for column in columns:
            column_info.append(
                {
                    "column_name": column["name"],
                    "data_type": str(column["type"]),
                    "nullable": column["nullable"],
                    "primary_key": column.get("primary_key", False),
                }
            )

        schema_info[table] = column_info

    return schema_info


# ==========================================
# DISPLAY DATABASE SCHEMA
# ==========================================

if __name__ == "__main__":
    try:
        schema = get_database_schema()

        print("\n========== DATABASE SCHEMA ==========\n")

        for table, columns in schema.items():
            print(f"\nTable Name: {table}")
            print("-" * 50)

            for column in columns:
                print(
                    f"Column: {column['column_name']} | "
                    f"Type: {column['data_type']} | "
                    f"Nullable: {column['nullable']} | "
                    f"Primary Key: {column['primary_key']}"
                )

    except SQLAlchemyError as error:
        print("Unable to retrieve database schema.")
        print("Error:", error)

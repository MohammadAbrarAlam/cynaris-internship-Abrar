ONLINE_SALES_DDL = """
CREATE TABLE online_sales (
    Order_ID VARCHAR(50) PRIMARY KEY,
    Order_Date DATE,
    Customer_ID VARCHAR(50),
    Customer_Name VARCHAR(255),
    City VARCHAR(100),
    State VARCHAR(100),
    Product_Name VARCHAR(255),
    Category VARCHAR(100),
    Quantity INT,
    Unit_Price DOUBLE,
    Discount_Percent DOUBLE,
    Discount_Amount DOUBLE,
    Total_Amount DOUBLE,
    Payment_Mode VARCHAR(100),
    Order_Status VARCHAR(100),
    Sales_Channel VARCHAR(100),
    Shipping_Days INT,
    Customer_Rating DOUBLE
);
"""

# Examples included in each SQL-generation prompt.
TRAINING_DATA = [
    {
        "question": "What is the total sales amount?",
        "sql": """
            SELECT SUM(Total_Amount) AS total_sales
            FROM online_sales;
        """,
    },
    {
        "question": "How many orders are there?",
        "sql": """
            SELECT COUNT(*) AS total_orders
            FROM online_sales;
        """,
    },
    {
        "question": "Show total sales by city.",
        "sql": """
            SELECT City, SUM(Total_Amount) AS total_sales
            FROM online_sales
            GROUP BY City
            ORDER BY total_sales DESC;
        """,
    },
    {
        "question": "Which products have the highest sales?",
        "sql": """
            SELECT Product_Name,
                   SUM(Total_Amount) AS total_sales
            FROM online_sales
            GROUP BY Product_Name
            ORDER BY total_sales DESC
            LIMIT 10;
        """,
    },
    {
        "question": "Show the number of orders by payment mode.",
        "sql": """
            SELECT Payment_Mode, COUNT(*) AS total_orders
            FROM online_sales
            GROUP BY Payment_Mode
            ORDER BY total_orders DESC;
        """,
    },
]


def train_vanna():
    """Verify local SQL generation using schema and examples in the prompt."""

    from Vanna_AI.sql_generator import generate_sql

    sql = generate_sql(TRAINING_DATA[0]["question"])
    print("Local Ollama SQL generation succeeded:")
    print(sql)
    return True


if __name__ == "__main__":
    train_vanna()

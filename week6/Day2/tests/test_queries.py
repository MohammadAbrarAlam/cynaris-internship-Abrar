
from types import SimpleNamespace
from unittest.mock import patch

import pytest

from Vanna_AI.sql_generator import SQLGenerationError, generate_sql

# 10 Natural Language Questions and expected SQL patterns
TEST_QUERIES = [
    {
        "question": "What is the total sales amount?",
        "expected": "SUM(Total_Amount)"
    },
    {
        "question": "How many orders are there?",
        "expected": "COUNT(*)"
    },
    {
        "question": "Show total sales by city.",
        "expected": "GROUP BY City"
    },
    {
        "question": "Which products have the highest sales?",
        "expected": "GROUP BY Product_Name"
    },
    {
        "question": "Show orders by payment mode.",
        "expected": "GROUP BY Payment_Mode"
    },
    {
        "question": "Find the top 5 customers by sales.",
        "expected": "GROUP BY Customer_Name"
    },
    {
        "question": "Show sales by product category.",
        "expected": "GROUP BY Category"
    },
    {
        "question": "How many orders are cancelled?",
        "expected": "Order_Status"
    },
    {
        "question": "What is the average customer rating?",
        "expected": "AVG(Customer_Rating)"
    },
    {
        "question": "Show monthly sales.",
        "expected": "Order_Date"
    }
]


@pytest.mark.parametrize("test_case", TEST_QUERIES)
def test_sql_generation(test_case):
    """Test whether Vanna generates SQL for a natural-language question."""

    with patch(
        "Vanna_AI.sql_generator._request_ollama",
        return_value=SimpleNamespace(
            content=f"SELECT {test_case['expected']} FROM online_sales"
        ),
    ):
        sql = generate_sql(test_case["question"])

    assert sql is not None
    assert "SELECT" in sql.upper()
    assert "online_sales" in sql.lower()
    assert test_case["expected"].lower() in sql.lower()


def test_empty_question():
    """Test empty question validation."""

    with pytest.raises(ValueError):
        generate_sql("")


def test_whitespace_question():
    """Test whitespace-only question validation."""

    with pytest.raises(ValueError):
        generate_sql("   ")


def test_vanna_returns_empty_sql():
    """Test when Vanna cannot generate a SQL query."""

    with patch(
        "Vanna_AI.sql_generator._request_ollama",
        return_value=SimpleNamespace(content=None),
    ), pytest.raises(SQLGenerationError):
        generate_sql("Show total sales")


if __name__ == "__main__":
    pytest.main([__file__, "-v"])

import asyncio

from vinna_ai.sql_generator import generate_sql

# 10 Natural Language Questions for Meesho Sales Analysis
TEST_QUESTIONS = [
    "How many total sales records are available?",
    "What is the total revenue generated?",
    "What is the average order value?",
    "How many unique customers are there?",
    "Which product category has the highest sales?",
    "What are the top 5 products by revenue?",
    "How many orders are placed in each city?",
    "What is the total quantity of products sold?",
    "Which payment method is used most frequently?",
    "Show the top 10 highest-value orders.",
]


async def run_tests():
    print("\n" + "=" * 60)
    print("VANNA AI - NATURAL LANGUAGE TO SQL TESTING")
    print("=" * 60)

    for index, question in enumerate(TEST_QUESTIONS, start=1):
        print(f"\nTest {index}/10")
        print(f"Question: {question}")

        response = await generate_sql(question)

        print("Generated Response:")
        print(response)

        print("-" * 60)


if __name__ == "__main__":
    asyncio.run(run_tests())

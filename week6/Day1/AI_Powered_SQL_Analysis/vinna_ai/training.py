import asyncio
from uuid import uuid4

from database.db_connection import engine
from sqlalchemy import inspect
from vanna.capabilities.agent_memory import ToolMemory
from vanna.core.tool import ToolContext
from vanna.core.user import User

from .vanna_setup import agent

# ==========================================
# 1. CONFIGURATION
# ==========================================

TABLE_NAME = "meesho_sales_table"

admin_user = User(
    id="local_admin", email="admin@localhost", group_memberships=["admin", "user"]
)

# ==========================================
# 2. GET DATABASE SCHEMA
# ==========================================


def get_schema_description():

    inspector = inspect(engine)

    columns = inspector.get_columns(TABLE_NAME)

    schema = [f"Table: {TABLE_NAME}", "Columns:"]

    for column in columns:
        schema.append(f"- {column['name']}: {column['type']}")

    return "\n".join(schema)


# ==========================================
# 3. TRAINING EXAMPLES
# ==========================================

training_examples = [
    ToolMemory(
        question="How many records are in the Meesho sales table?",
        tool_name="run_sql",
        args={
            "sql": f"""
                SELECT COUNT(*) AS total_records
                FROM `{TABLE_NAME}`;
            """
        },
    ),
    ToolMemory(
        question="Show me the first 10 sales records.",
        tool_name="run_sql",
        args={
            "sql": f"""
                SELECT *
                FROM `{TABLE_NAME}`
                LIMIT 10;
            """
        },
    ),
    ToolMemory(
        question="Give me a preview of 5 records.",
        tool_name="run_sql",
        args={
            "sql": f"""
                SELECT *
                FROM `{TABLE_NAME}`
                LIMIT 5;
            """
        },
    ),
    ToolMemory(
        question="Display 20 sample records from Meesho sales.",
        tool_name="run_sql",
        args={
            "sql": f"""
                SELECT *
                FROM `{TABLE_NAME}`
                LIMIT 20;
            """
        },
    ),
    ToolMemory(
        question="What is the total number of sales table entries?",
        tool_name="run_sql",
        args={
            "sql": f"""
                SELECT COUNT(*) AS total_entries
                FROM `{TABLE_NAME}`;
            """
        },
    ),
]


# ==========================================
# 4. TRAIN VANNA AGENT
# ==========================================


async def train_vanna():

    print("\n========== VANNA AI TRAINING ==========\n")

    context = ToolContext(
        user=admin_user,
        conversation_id=str(uuid4()),
        request_id=str(uuid4()),
        agent_memory=agent.agent_memory,
    )

    # Train database schema as text memory
    schema_description = get_schema_description()

    await agent.agent_memory.save_text_memory(
        content=schema_description, context=context
    )

    print("Database schema training completed!")

    # Train question-SQL examples
    for index, example in enumerate(training_examples, start=1):
        await agent.agent_memory.save_tool_usage(
            question=example.question,
            tool_name=example.tool_name,
            args=example.args,
            context=context,
            success=True,
        )

        print(f"Training example {index} saved successfully!")

    print("\n======================================")
    print("VANNA TRAINING COMPLETED SUCCESSFULLY!")
    print("Total Q&A examples:", len(training_examples))
    print("Database table:", TABLE_NAME)
    print("======================================")


# ==========================================
# 5. MAIN EXECUTION
# ==========================================

if __name__ == "__main__":
    asyncio.run(train_vanna())

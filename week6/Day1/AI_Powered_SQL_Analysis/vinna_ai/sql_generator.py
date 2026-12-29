import asyncio
from threading import Lock
from typing import Any
from uuid import uuid4

from vanna.core.user import RequestContext

from vinna_ai.training import get_schema_description, train_vanna
from vinna_ai.vanna_setup import agent

_training_lock = Lock()
_agent_trained = False


def ensure_agent_trained() -> None:
    global _agent_trained
    if _agent_trained:
        return

    with _training_lock:
        if not _agent_trained:
            asyncio.run(train_vanna())
            _agent_trained = True


# ==========================================
# 1. SQL GENERATOR
# ==========================================


async def generate_sql(question: str) -> list[dict[str, Any]]:
    """
    Convert natural-language questions into SQL
    using the Vanna AI Agent.
    """

    schema_description = get_schema_description()
    agent_message = (
        "Use MySQL and only the exact table and column names in this schema. "
        "Do not invent or rename identifiers.\n\n"
        f"{schema_description}\n\n"
        f"User question: {question}"
    )
    response = []
    async for component in agent.send_message(
        request_context=RequestContext(),
        message=agent_message,
        conversation_id=str(uuid4()),
    ):
        serialized = component.rich_component.serialize_for_frontend()
        component_data = serialized["data"]

        if (
            serialized["type"] == "status_card"
            and component_data.get("status") == "error"
        ):
            raise RuntimeError(
                component_data.get("description") or "Vanna agent failed."
            )

        if serialized["type"] == "status_card":
            continue

        if serialized["type"] not in {
            "status_bar_update",
            "task_tracker_update",
            "chat_input_update",
        }:
            response.append(serialized)

    return response


# ==========================================
# 2. INTERACTIVE SQL ANALYST
# ==========================================


async def main():

    print("\n======================================")
    print("       MEESHO AI SQL ANALYST")
    print("======================================")

    print("Type 'exit' to quit.")

    while True:
        question = input("\nAsk your question: ").strip()

        if question.lower() in ["exit", "quit"]:
            print("Closing AI SQL Analyst...")
            break

        if not question:
            print("Please enter a valid question.")
            continue

        await generate_sql(question)


# ==========================================
# 3. MAIN EXECUTION
# ==========================================

if __name__ == "__main__":
    ensure_agent_trained()
    asyncio.run(main())

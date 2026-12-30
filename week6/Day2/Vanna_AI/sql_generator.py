import asyncio

from sqlalchemy import text
from vanna.core.llm import LlmMessage, LlmRequest
from vanna.core.user import User
from vanna.integrations.ollama import OllamaLlmService

from database.db_connection import get_engine
from Vanna_AI.config import (
    OLLAMA_HOST,
    OLLAMA_MODEL,
)
from Vanna_AI.training import ONLINE_SALES_DDL, TRAINING_DATA


class SQLGenerationError(RuntimeError):
    """Raised when the configured local model cannot produce SQL."""


EXAMPLES = "\n\n".join(
    f"Question: {item['question']}\nSQL: {item['sql'].strip()}"
    for item in TRAINING_DATA
)
SYSTEM_PROMPT = f"""You translate questions into MySQL queries for this database.
Return exactly one read-only SELECT statement. Do not return Markdown or explanations.
Use only this table and its columns:
{ONLINE_SALES_DDL}

Examples:
{EXAMPLES}
"""


def _request_ollama(question):
    """Request a SQL completion from the configured local Ollama model."""

    if not OLLAMA_MODEL:
        raise SQLGenerationError("OLLAMA_MODEL is missing in .env")

    llm = OllamaLlmService(
        model=OLLAMA_MODEL,
        host=OLLAMA_HOST,
        temperature=0,
    )
    request = LlmRequest(
        messages=[LlmMessage(role="user", content=question)],
        user=User(id="local-sql-analyst", group_memberships=["user"]),
        system_prompt=SYSTEM_PROMPT,
        temperature=0,
    )

    return asyncio.run(llm.send_request(request))


def generate_sql(question):
    """Generate SQL query from natural-language question."""

    if not question or not question.strip():
        raise ValueError("Question cannot be empty.")

    try:
        response = _request_ollama(question.strip())
    except RuntimeError as error:
        raise SQLGenerationError(
            "Ollama request failed. Check that Ollama is running and "
            "OLLAMA_MODEL is installed."
        ) from error

    sql_query = (response.content or "").strip()
    if sql_query.startswith("```") and sql_query.endswith("```"):
        sql_query = "\n".join(sql_query.splitlines()[1:-1]).strip()

    if not sql_query.upper().startswith("SELECT "):
        raise SQLGenerationError(
            "Ollama did not return a valid SELECT query. Try rephrasing the question."
        )

    return sql_query


def execute_sql(sql_query):
    """
    Execute read-only SQL SELECT queries.
    Do not execute AI-generated INSERT, UPDATE or DELETE queries.
    """

    normalized_sql = sql_query.strip().rstrip(";")

    if not normalized_sql.upper().startswith("SELECT "):
        raise ValueError("Only SELECT queries are allowed.")

    forbidden = [
        "INSERT ",
        "UPDATE ",
        "DELETE ",
        "DROP ",
        "ALTER ",
        "TRUNCATE ",
        "CREATE ",
        "REPLACE ",
    ]

    upper_sql = normalized_sql.upper()

    if any(keyword in upper_sql for keyword in forbidden):
        raise ValueError("Unsafe SQL query detected.")

    engine = get_engine()

    try:
        with engine.connect() as connection:
            result = connection.execute(text(normalized_sql))
            rows = [dict(row) for row in result.mappings().all()]

        return rows

    finally:
        engine.dispose()



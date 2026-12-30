import logging

from flask import Blueprint, jsonify, request
from requests.exceptions import RequestException

from Vanna_AI.sql_generator import SQLGenerationError, generate_sql

logger = logging.getLogger(__name__)

# Create Flask Blueprint
analysis_bp = Blueprint("analysis", __name__)


@analysis_bp.route("/cia/sql-analyst", methods=["POST"])
def sql_analyst():
    """
    Generate SQL queries from natural-language questions.
    Endpoint: POST /cia/sql-analyst
    """

    try:
        # Get JSON request data
        data = request.get_json(silent=True) or {}

        question = data.get("question", "").strip()

        # Validate input
        if not question:
            return jsonify({"success": False, "error": "Please enter a question."}), 400

        # Generate SQL using the configured local Ollama model
        sql_query = generate_sql(question)

        if not sql_query:
            raise SQLGenerationError(
                "Ollama did not return a valid SELECT query. Try rephrasing the question."
            )

        # Return generated SQL
        return jsonify(
            {
                "success": True,
                "question": question,
                "sql": sql_query,
                "message": "SQL query generated successfully.",
            }
        ), 200

    except SQLGenerationError as error:
        logger.warning("Local SQL generation failed: %s", error)
        return jsonify({"success": False, "error": str(error)}), 502

    except RequestException:
        logger.exception("Ollama API request failed")
        return jsonify(
            {
                "success": False,
                "error": "Ollama API request failed. Check the local service and model configuration.",
            }
        ), 502

    except ValueError as error:
        return jsonify({"success": False, "error": str(error)}), 400

    except Exception:
        # Keep internal exception details in server logs.
        logger.exception("SQL Analyst endpoint failed")

        return jsonify(
            {"success": False, "error": "SQL generation failed. Check server logs."}
        ), 500

import asyncio

from flask import Blueprint, jsonify, request
from sqlalchemy.exc import SQLAlchemyError
from vinna_ai.sql_generator import ensure_agent_trained, generate_sql

# ==========================================
# 1. CREATE BLUEPRINT
# ==========================================

analysis_bp = Blueprint("analysis", __name__)


# ==========================================
# 2. SQL ANALYST API
# ==========================================


@analysis_bp.route("/cia/sql-analyst", methods=["POST"])
def sql_analyst():
    """
    Accept natural-language questions
    and process them using Vanna AI.
    """

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify(
            {"success": False, "error": "Request body must contain valid JSON."}
        ), 400

    question = data.get("question")

    if not isinstance(question, str) or not question.strip():
        return jsonify(
            {"success": False, "error": "Please provide a question."}
        ), 400

    question = question.strip()

    try:
        ensure_agent_trained()
        response = asyncio.run(generate_sql(question))
    except SQLAlchemyError as error:
        return jsonify({"success": False, "error": str(error)}), 503
    except RuntimeError as error:
        return jsonify({"success": False, "error": str(error)}), 500

    if not response:
        return jsonify({"success": False, "error": "Unable to generate SQL."}), 500

    return jsonify(
        {"success": True, "question": question, "result": response}
    ), 200


import logging

from flask import Flask, jsonify, render_template

from routes.analysis import analysis_bp

# Configure logging
logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)

# Initialize Flask application
app = Flask(__name__)

# Register API Blueprint
app.register_blueprint(analysis_bp)


@app.route("/", methods=["GET"])
def home():
    """Render the SQL Analyst frontend."""

    return render_template("index.html")


@app.route("/health", methods=["GET"])
def health_check():
    """Check whether the Flask application is running."""

    return jsonify(
        {"success": True, "message": "Vanna SQL Analyst API is running."}
    ), 200


@app.errorhandler(404)
def page_not_found(error):
    return jsonify({"success": False, "error": "Requested endpoint not found."}), 404


@app.errorhandler(500)
def internal_server_error(error):
    return jsonify({"success": False, "error": "Internal server error."}), 500


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)

from database.db_connection import TABLE_NAME, engine
from flask import Flask, render_template
from routes.analysis import analysis_bp
from sqlalchemy import inspect, text
from sqlalchemy.exc import SQLAlchemyError

app = Flask(__name__)
app.register_blueprint(analysis_bp)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/dashboard")
def dashboard():
    try:
        inspector = inspect(engine)

        # Database tables
        tables = inspector.get_table_names()

        # Selected table information
        columns = []
        total_records = 0
        sample_records = []

        if TABLE_NAME in tables:
            columns = inspector.get_columns(TABLE_NAME)

            with engine.connect() as connection:
                total_records = (
                    connection.execute(
                        text(f"SELECT COUNT(*) FROM `{TABLE_NAME}`")
                    ).scalar()
                    or 0
                )

                # Fetch only 10 sample records
                result = connection.execute(
                    text(f"SELECT * FROM `{TABLE_NAME}` LIMIT 10")
                )

                sample_records = [dict(row._mapping) for row in result]

        return render_template(
            "dashboard.html",
            tables=tables,
            table_name=TABLE_NAME,
            columns=columns,
            total_records=total_records,
            total_columns=len(columns),
            sample_records=sample_records,
            error=None,
        )

    except SQLAlchemyError as error:
        return render_template(
            "dashboard.html",
            tables=[],
            table_name=TABLE_NAME,
            columns=[],
            total_records=0,
            total_columns=0,
            sample_records=[],
            error=str(error),
        )


@app.route("/health")
def health():
    return {"status": "running"}


if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)

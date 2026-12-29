import os
from pathlib import Path

from dotenv import load_dotenv

# ==========================================
# 1. PROJECT DIRECTORY
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

load_dotenv(BASE_DIR / ".env")


# ==========================================
# 2. FLASK CONFIGURATION
# ==========================================


class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-key-change-before-production")

    DEBUG = os.getenv("FLASK_DEBUG", "False").lower() == "true"

    HOST = os.getenv("FLASK_HOST", "127.0.0.1")

    PORT = int(os.getenv("FLASK_PORT", "5000"))


# ==========================================
# 3. DATABASE CONFIGURATION
# ==========================================


class DatabaseConfig:
    DB_USER = os.getenv("DB_USER", "root")

    DB_PASSWORD = os.getenv("DB_PASSWORD", "")

    DB_HOST = os.getenv("DB_HOST", "localhost")

    DB_PORT = int(os.getenv("DB_PORT", "3306"))

    DB_NAME = os.getenv("DB_NAME", "meesho_db")

    TABLE_NAME = os.getenv("DB_TABLE", "meesho_sales_table")


# ==========================================
# 4. OLLAMA CONFIGURATION
# ==========================================


class OllamaConfig:
    MODEL = os.getenv("OLLAMA_MODEL", "gemma3:4b")

    HOST = os.getenv("OLLAMA_HOST", "http://localhost:11434")


# ==========================================
# 5. PROJECT FILE PATHS
# ==========================================


class ProjectPaths:
    DATASET_PATH = BASE_DIR / "meesho_sales_data.csv"

    SQL_FILE_PATH = BASE_DIR / "meesho_sales.sql"

    TEMPLATE_DIR = BASE_DIR / "templates"

    STATIC_DIR = BASE_DIR / "static"

    OUTPUT_DIR = BASE_DIR / "outputs"


# ==========================================
# 6. APPLICATION SETTINGS
# ==========================================


class AppConfig:
    APP_NAME = "Meesho AI SQL Analyst"

    VERSION = "1.0.0"

    MAX_SQL_RESULTS = 100

    REQUEST_TIMEOUT = 120

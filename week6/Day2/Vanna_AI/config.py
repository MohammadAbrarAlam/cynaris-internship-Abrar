import os
from pathlib import Path

from dotenv import load_dotenv

# Project root directory: Day2/
BASE_DIR = Path(__file__).resolve().parent.parent

# Load environment variables from Day2/.env
load_dotenv(BASE_DIR / ".env")


# Local Ollama configuration
OLLAMA_HOST = os.getenv("OLLAMA_HOST") or "http://localhost:11434"
OLLAMA_HOST = OLLAMA_HOST.rstrip("/")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL")


# MySQL configuration
MYSQL_HOST = os.getenv("MYSQL_HOST", "localhost")
MYSQL_PORT = int(os.getenv("MYSQL_PORT", "3306"))
MYSQL_USER = os.getenv("MYSQL_USER")
MYSQL_PASSWORD = os.getenv("MYSQL_PASSWORD")
MYSQL_DATABASE = os.getenv("MYSQL_DATABASE", "online_sales_db")

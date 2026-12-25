import os
import time
from pathlib import Path

from dotenv import load_dotenv
from pandasai import SmartDataframe
from pandasai.llm import GoogleGemini
from pandasai.schemas.df_config import Config
from src.analysis import perform_eda
from src.data_loader import load_data

# ==========================================
# 1. PROJECT CONFIGURATION
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

OUTPUT_DIR = BASE_DIR / "outputs"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

GEMINI_MIN_REQUEST_INTERVAL_SECONDS = 16


# ==========================================
# 2. GEMINI MODEL CONFIGURATION
# ==========================================


class GeminiFlash(GoogleGemini):
    """Use Gemini Flash instead of the unavailable gemini-pro model."""

    model: str = "models/gemini-3.8-flash"


# ==========================================
# 3. LOAD ENVIRONMENT VARIABLES
# ==========================================

load_dotenv(BASE_DIR / ".env")

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY not found. Please check your .env file.")


# ==========================================
# 4. LOAD DATASET
# ==========================================

print("\nLoading Sales Dataset...")

df = load_data()

print("\nDataset loaded successfully!")


# ==========================================
# 5. BASIC PANDAS EDA
# ==========================================

perform_eda(df)


# ==========================================
# 6. INITIALIZE GEMINI
# ==========================================

print("\nInitializing Gemini Flash...")

llm = GeminiFlash(api_key=API_KEY)

print("Gemini Flash initialized successfully!")


# ==========================================
# 7. INITIALIZE PANDASAI
# ==========================================

sdf = SmartDataframe(
    df,
    config=Config(
        llm=llm,
        save_charts=True,
        save_charts_path=str(OUTPUT_DIR),
    ),
)

print("\nPandasAI initialized successfully!")


# ==========================================
# 8. NATURAL LANGUAGE ANALYSIS
# ==========================================


def ask_question():

    print("\n" + "=" * 50)
    print("       PANDASAI SALES ANALYSIS")
    print("=" * 50)

    print("\nYou can ask questions in natural language.")
    print("Type 'exit' to stop.")
    print("Type 'help' to see example questions.")

    last_request_at: float | None = None

    while True:
        question = input("\nAsk your question: ").strip()

        if question.lower() == "exit":
            print("\nThank you! Analysis completed.")
            break

        elif question.lower() == "help":
            print("\nExample Questions:")
            print("1. What is the total sales revenue?")
            print("2. Which product has the highest sales?")
            print("3. Which city generates the most revenue?")
            print("4. Show monthly sales.")
            print("5. What is the average order value?")
            print("6. Which payment mode is most popular?")
            print("7. Show sales by category.")
            print("8. Create a bar chart of product sales.")

            continue

        elif not question:
            print("Please enter a question.")
            continue

        if last_request_at is not None:
            elapsed = time.monotonic() - last_request_at
            wait_seconds = GEMINI_MIN_REQUEST_INTERVAL_SECONDS - elapsed
            if wait_seconds > 0:
                print(
                    f"\nWaiting {wait_seconds:.0f} seconds to respect "
                    "Gemini's free-tier rate limit..."
                )
                time.sleep(wait_seconds)

        print("\nAnalyzing your question...")

        last_request_at = time.monotonic()
        response = sdf.chat(question)

        print("\nAnswer:")
        print(response)


# ==========================================
# 9. MAIN FUNCTION
# ==========================================


def main():
    ask_question()


if __name__ == "__main__":
    main()

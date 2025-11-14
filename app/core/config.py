import os
from dotenv import load_dotenv

load_dotenv()


class Settings:

    # ---------- Logs Settings ----------
    # Logs Directory
    LOG_DIR = "logs"
    os.makedirs(LOG_DIR, exist_ok=True)

    # Log File Path
    LOG_FILE = os.path.join(LOG_DIR, "app.log")

    # Custom Format
    LOG_FORMAT = (
        "%(levelname)s | %(asctime)s | %(name)s | "
        "%(filename)s:%(lineno)d | %(message)s"
    )

    # Color Mapping for Console
    COLOR_RESET = "\033[0m"
    COLORS = {
        "DEBUG": "\033[94m",     # Blue
        "INFO": "\033[92m",      # Green
        "WARNING": "\033[93m",   # Yellow
        "ERROR": "\033[91m",     # Red
        "CRITICAL": "\033[95m",  # Magenta
    }
    # ----------------------------------------

    # ---------- LLM Settings ----------
    # Provider
    LLM_PROVIDER = os.getenv("LLM_PROVIDER", "google-genai")
    # Model
    LLM_MODEL = os.getenv("LLM_MODEL", "gemini-2.5-flash-lite")
    # ----------------------------------------
    
    

settings = Settings()

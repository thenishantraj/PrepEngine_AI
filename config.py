import os
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
DATABASE_PATH = "prepengine.db"

# Streamlit config constants
PAGE_TITLE = "PrepEngine AI"
PAGE_ICON = "🚀"
LAYOUT = "wide"

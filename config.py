import os
import streamlit as st
from dotenv import load_dotenv

load_dotenv()


def get_gemini_api_key() -> str:
    """Resolve API key from Streamlit Secrets first, then environment variables."""
    for key_name in ("GEMINI_API_KEY", "GOOGLE_API_KEY"):
        try:
            if hasattr(st, "secrets") and key_name in st.secrets:
                val = str(st.secrets[key_name]).strip()
                if val:
                    return val
        except Exception:
            pass
        val = os.getenv(key_name, "").strip()
        if val:
            return val
    return ""


GEMINI_API_KEY = get_gemini_api_key()
DATABASE_PATH = "prepengine.db"

PAGE_TITLE = "PrepEngine AI | Technical Interview & Exam Prep"
PAGE_ICON = "🚀"
LAYOUT = "wide"

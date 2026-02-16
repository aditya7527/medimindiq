import os
from dotenv import load_dotenv

# Load environment variables FIRST, before any Streamlit imports
load_dotenv()

# --- API Keys ---
# Use environment variables primarily, don't call st.secrets during import
TOGETHER_API_KEY = os.getenv("TOGETHER_API_KEY")
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
GOOGLE_CX = os.getenv("GOOGLE_CX")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Function to check Streamlit secrets (called at runtime, not import time)
def get_secrets_or_env(secret_name, env_name):
    """Get value from environment first, then try Streamlit secrets if available."""
    # Try environment first
    env_val = os.getenv(env_name)
    if env_val:
        return env_val
    
    # Try Streamlit secrets if in app context
    try:
        import streamlit as st
        if hasattr(st, 'secrets'):
            return st.secrets.get(secret_name)
    except Exception:
        pass
    
    return None

# --- UI Constants ---
APP_TITLE = "MediMind"
APP_SUBTITLE = "Advanced Emotion Detection & AI Analysis"

# Theme Colors (Deep Violet/Blue Gradient System)
COLORS = {
    "background_gradient": "linear-gradient(135deg, #0f172a 0%, #1e1b4b 50%, #312e81 100%)",
    "accent_gradient": "linear-gradient(90deg, #7c3aed 0%, #f472b6 100%)",
    "glass_bg": "rgba(255, 255, 255, 0.08)",
    "glass_border": "rgba(255, 255, 255, 0.1)",
    "text_primary": "#f8fafc",
    "text_secondary": "#cbd5e1",
    "success": "#10b981",
    "warning": "#f59e0b",
    "error": "#ef4444"
}

# --- Emoji Map ---
EMOTION_EMOJI_MAP = {
    "anger": "😠", "disgust": "🤮", "fear": "😨", "happy": "🤗", 
    "joy": "😂", "neutral": "😐", "sad": "😔", "sadness": "😔", 
    "shame": "😳", "surprise": "😮", "love": "❤️", "grief": "😢", 
    "anxiety": "😰", "hope": "🌈", "determination": "💪", 
    "frustration": "😩", "confusion": "😕", "stressed": "😫"
}

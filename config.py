import os

# Gemini (via Google AI Python SDK or OpenAI-like wrapper)
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Choose model
PRIMARY_MODEL = "models/gemini-2.5-flash"
FALLBACK_MODEL = "models/sentence-transformers/all-MiniLM-L6-v2"  # open-source

# Directories
INPUT_DIR = "INPUT"
OUTPUT_DIR = "OUTPUT"
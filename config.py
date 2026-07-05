import os
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

MODEL_NAME = "gemini-2.5-flash"

# Base directory of the project
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

RESUME_FOLDER = os.path.join(BASE_DIR, "resumes")
JD_FOLDER = os.path.join(BASE_DIR, "jd")
CHROMA_DB_PATH = os.path.join(BASE_DIR, "chroma_db")
import os
from dotenv import load_dotenv

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

CLOUDINARY_CONFIG = {
    "cloud_name": os.getenv("CLOUD_NAME"),
    "api_key": os.getenv("CLOUD_API_KEY"),
    "api_secret": os.getenv("CLOUD_API_SECRET")
}
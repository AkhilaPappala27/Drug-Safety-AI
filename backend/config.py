import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

RAPID_API_KEY = os.getenv("RAPID_API_KEY")
RAPID_API_HOST = os.getenv("RAPID_API_HOST")

BASE_URL = "https://mortar-drug-interaction-api3.p.rapidapi.com"
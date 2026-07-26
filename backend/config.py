import os
from dotenv import load_dotenv

load_dotenv()


class Config:

    # -------------------------------------------------
    # API Configuration
    # -------------------------------------------------

    RAPID_API_KEY = os.getenv("RAPID_API_KEY", "")
    RAPID_API_HOST = os.getenv("RAPID_API_HOST", "")
    RXNAV_BASE_URL = "https://rxnav.nlm.nih.gov/REST"

    # -------------------------------------------------
    # Dataset Configuration
    # -------------------------------------------------

    DATASET_FOLDER = "datasets"

    # -------------------------------------------------
    # Logging
    # -------------------------------------------------

    LOG_LEVEL = "INFO"

    # -------------------------------------------------
    # API Settings
    # -------------------------------------------------

    REQUEST_TIMEOUT = 10


config = Config()
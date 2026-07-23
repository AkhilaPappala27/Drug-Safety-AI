import requests
import os
from dotenv import load_dotenv

# Load variables from .env
load_dotenv()

url = "https://mortar-drug-interaction-api3.p.rapidapi.com/interactions"

payload = {
    "drugs": [
        "warfarin",
        "aspirin",
        "simvastatin"
    ]
}

headers = {
    "Content-Type": "application/json",
    "x-rapidapi-key": os.getenv("RAPID_API_KEY"),
    "x-rapidapi-host": os.getenv("RAPID_API_HOST")
}

response = requests.post(url, json=payload, headers=headers)

print(response.status_code)
print(response.json())
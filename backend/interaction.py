import requests
from config import RAPID_API_KEY, RAPID_API_HOST, BASE_URL


def check_drug_interactions(drugs):
    url = f"{BASE_URL}/interactions"

    payload = {
        "drugs": drugs
    }

    headers = {
        "Content-Type": "application/json",
        "x-rapidapi-key": RAPID_API_KEY,
        "x-rapidapi-host": RAPID_API_HOST
    }

    response = requests.post(url, json=payload, headers=headers)
    data = response.json()

    interactions = []

    try:
        groups = data.get("fullInteractionTypeGroup", [])

        for group in groups:
            for interaction_type in group.get("fullInteractionType", []):
                for pair in interaction_type.get("interactionPair", []):

                    concepts = pair.get("interactionConcept", [])

                    drug1 = concepts[0]["minConceptItem"]["name"] if len(concepts) > 0 else "Unknown"
                    drug2 = concepts[1]["minConceptItem"]["name"] if len(concepts) > 1 else "Unknown"

                    interactions.append({
                        "drug1": drug1,
                        "drug2": drug2,
                        "severity": pair.get("severity", "Unknown"),
                        "description": pair.get("description", "No description available")
                    })

    except Exception as e:
        return {
            "error": str(e),
            "raw_response": data
        }

    return {
        "interactions": interactions
    }
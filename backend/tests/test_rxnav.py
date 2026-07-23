import requests

# Drug name
drug_name = "Ibuprofen"

# RxNav API URL
url = f"https://rxnav.nlm.nih.gov/REST/rxcui.json?name={drug_name}"

# Send GET request
response = requests.get(url)

# Convert response to JSON
data = response.json()

# Print the complete response
print(data)
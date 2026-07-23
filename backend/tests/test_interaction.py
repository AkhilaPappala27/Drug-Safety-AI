import requests

# RxCUIs
drug1 = "11289"   # Warfarin
drug2 = "5640"    # Ibuprofen

url = f"https://rxnav.nlm.nih.gov/REST/interaction/list.json?rxcuis={drug1}+{drug2}"

response = requests.get(url)

print(response.status_code)
print(response.json())
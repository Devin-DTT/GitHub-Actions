import requests

URL = "https://www.eltiempo.es/"

response = requests.get(URL)

if response.status_code == 200:
    print("SUCCESS: Connection established to eltiempo.es")
else:
    print(f"ERROR: Connection failed with status code: {response.status_code}")

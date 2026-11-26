import os
import requests

API_KEY = os.environ.get("MB_API_KEY")

if not API_KEY:
    raise SystemExit("MalwareBazaar API key is missing.")

url = "https://mb-api.abuse.ch/api/v1/"

headers = {
    "Auth-Key": API_KEY
}

payload = {
    "query": "get_recent",
    "selector": "100"
}

response = requests.post(
    url,
    headers=headers,
    data=payload,
    timeout=30
)

response.raise_for_status()
result = response.json()

if result.get("query_status") != "ok":
    raise SystemExit(f"API response: {result.get('query_status')}")

hashes = list(dict.fromkeys(
    item["sha256_hash"]
    for item in result.get("data", [])
    if item.get("sha256_hash")
))[:50]

if len(hashes) < 50:
    raise SystemExit(f"Only {len(hashes)} hashes retrieved.")

with open("data/malwarebazaar_hashes.txt", "w") as file:
    file.write("\n".join(hashes) + "\n")

print(f"Successfully retrieved {len(hashes)} SHA-256 hashes.")
print("Saved to data/malwarebazaar_hashes.txt")

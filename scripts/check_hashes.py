import os
import requests
import time

# Retrieve API key securely
API_KEY = os.environ.get("VT_API_KEY")

if not API_KEY:
    print("VirusTotal API key is missing.")
    exit()

# Authentication header
headers = {
    "x-apikey": API_KEY
}

# Load SHA-256 hashes from MalwareBazaar dataset
with open("data/malwarebazaar_hashes.txt", "r") as file:
    hashes = [line.strip() for line in file if line.strip()]


# Check one hash against VirusTotal
def check_hash(file_hash):
    url = f"https://www.virustotal.com/api/v3/files/{file_hash}"

    try:
        response = requests.get(
            url,
            headers=headers,
            timeout=30
        )

        if response.status_code == 200:
            data = response.json()
            stats = data["data"]["attributes"]["last_analysis_stats"]

            print(f"\nHash: {file_hash}")
            print(f"Malicious: {stats.get('malicious', 0)}")
            print(f"Suspicious: {stats.get('suspicious', 0)}")
            print(f"Harmless: {stats.get('harmless', 0)}")
            print(f"Undetected: {stats.get('undetected', 0)}")

        elif response.status_code == 404:
            print(f"\nHash not found: {file_hash}")

        elif response.status_code == 429:
            print("\nVirusTotal rate limit reached.")

        else:
            print(f"\nRequest failed: {response.status_code}")

    except requests.exceptions.RequestException as error:
        print(f"\nConnection error: {error}")


# Process each hash
if not hashes:
    print("No hashes have been added yet.")

else:
    for file_hash in hashes:
        check_hash(file_hash)
        time.sleep(16)

import os
import json
import time
import requests
from datetime import datetime, timezone

API_KEY = os.environ.get("VT_API_KEY")

if not API_KEY:
    raise SystemExit("VirusTotal API key is missing.")

headers = {"x-apikey": API_KEY}

with open("data/malwarebazaar_hashes.txt", "r") as file:
    hashes = [line.strip() for line in file if line.strip()]

os.makedirs("reports", exist_ok=True)
os.makedirs("evidence", exist_ok=True)

log_path = "reports/vt-scan-results.log"
summary_path = "reports/hash-triage-summary.md"
json_path = "evidence/malicious-hash-vt-response.json"

results = []
malicious_result = None

with open(log_path, "w") as log:
    log.write(f"VirusTotal scan started: {datetime.now(timezone.utc).isoformat()}\n")
    log.write(f"Total hashes: {len(hashes)}\n\n")

    for index, file_hash in enumerate(hashes, start=1):
        url = f"https://www.virustotal.com/api/v3/files/{file_hash}"

        try:
            response = requests.get(url, headers=headers, timeout=30)

            if response.status_code == 200:
                data = response.json()
                attributes = data["data"]["attributes"]
                stats = attributes.get("last_analysis_stats", {})
                results.append((file_hash, stats))

                message = (
                    f"Hash: {file_hash}\n"
                    f"Malicious: {stats.get('malicious', 0)}\n"
                    f"Suspicious: {stats.get('suspicious', 0)}\n"
                    f"Harmless: {stats.get('harmless', 0)}\n"
                    f"Undetected: {stats.get('undetected', 0)}\n"
                )

                log.write(message + "\n")
                print(message)

                if stats.get("malicious", 0) > 0 and malicious_result is None:
                    malicious_result = data

            elif response.status_code == 404:
                log.write(f"{file_hash}: Not found on VirusTotal\n")
                print(f"{file_hash}: Not found")

            elif response.status_code == 429:
                log.write(f"{file_hash}: Rate limit reached\n")
                print("Rate limit reached. Waiting 60 seconds...")
                time.sleep(60)
                continue

            else:
                log.write(f"{file_hash}: HTTP {response.status_code}\n")
                print(f"{file_hash}: HTTP {response.status_code}")

        except requests.exceptions.RequestException as error:
            log.write(f"{file_hash}: Connection error: {error}\n")
            print(f"Connection error: {error}")

        if index % 4 == 0 and index < len(hashes):
            print("Processed 4 hashes. Pausing for 60 seconds...")
            time.sleep(60)
        elif index < len(hashes):
            time.sleep(16)

if malicious_result:
    attributes = malicious_result["data"]["attributes"]

    with open(json_path, "w") as file:
        json.dump(malicious_result, file, indent=4)

    stats = attributes.get("last_analysis_stats", {})
    vendors = attributes.get("last_analysis_results", {})

    with open(summary_path, "w") as file:
        file.write("# VirusTotal Hash Triage Summary\n\n")
        file.write(f"Scan date: {datetime.now(timezone.utc).isoformat()}\n\n")
        file.write(f"**SHA-256:** `{attributes.get('sha256', 'Unknown')}`\n\n")
        file.write(f"**Malicious detections:** {stats.get('malicious', 0)}\n\n")
        file.write(f"**Suspicious detections:** {stats.get('suspicious', 0)}\n\n")
        file.write(f"**First seen:** {attributes.get('first_submission_date', 'Not available')}\n\n")
        file.write(f"**Submission count:** {attributes.get('times_submitted', 'Not available')}\n\n")
        file.write(f"**Reputation:** {attributes.get('reputation', 'Not available')}\n\n")
        file.write("## Detecting vendors and threat labels\n\n")

        for vendor, result in vendors.items():
            if result.get("category") in ("malicious", "suspicious"):
                file.write(
                    f"- **{vendor}:** {result.get('result', 'No label')} "
                    f"({result.get('category')})\n"
                )

    print(f"\nMalicious hash saved to {json_path}")
    print(f"Triage summary saved to {summary_path}")

else:
    print("\nNo malicious hash was identified in the returned results.")

print(f"\nScan log saved to {log_path}")

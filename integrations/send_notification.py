import json
from pathlib import Path
from datetime import datetime, timezone

BASE_DIR = Path(__file__).resolve().parent.parent

INCIDENT_FILE = BASE_DIR / "incidents/NB-CTI-001.json"
NOTIFICATION_DIR = BASE_DIR / "notifications"

with open(INCIDENT_FILE) as file:
    incident = json.load(file)

vt = incident["virustotal"]

notification = {
    "notification_type": "SOC incident alert",
    "created_at": datetime.now(timezone.utc).isoformat(),
    "delivery_status": "Simulated - not sent",
    "recipient": "SOC distribution list (not configured)",
    "incident_id": incident["incident_id"],
    "subject": "New malware detection - NorthByte",
    "message": (
        f"YARA detected a matching file.\n"
        f"Incident: {incident['incident_id']}\n"
        f"SHA-256: {incident['sha256']}\n"
        f"VirusTotal malicious detections: {vt['malicious']}\n"
        f"Incident status: {incident['status']}"
    )
}

NOTIFICATION_DIR.mkdir(exist_ok=True)

output = NOTIFICATION_DIR / "NB-CTI-001-notification.json"

with open(output, "w") as file:
    json.dump(notification, file, indent=4)

print("SOC notification record created.")
print(f"Incident: {incident['incident_id']}")
print(f"Delivery status: {notification['delivery_status']}")
print(f"Saved to: {output}")

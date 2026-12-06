import json
import subprocess
import sys
from pathlib import Path
from datetime import datetime, timezone

BASE_DIR = Path(__file__).resolve().parent.parent

YARA_RULE = BASE_DIR / "yara/malware_detection.yara"
VT_FILE = BASE_DIR / "evidence/malicious-hash-vt-response.json"
INCIDENT_DIR = BASE_DIR / "incidents"


def run_yara(target_file):
    result = subprocess.run(
        ["yara", str(YARA_RULE), str(target_file)],
        capture_output=True,
        text=True
    )
    return result.stdout.strip()


def load_virustotal():
    with open(VT_FILE) as file:
        data = json.load(file)

    return data["data"]["attributes"]


def create_incident(target_file, yara_result, vt):
    stats = vt.get("last_analysis_stats", {})
    vendors = vt.get("last_analysis_results", {})

    incident = {
        "incident_id": "NB-CTI-001",
        "created_at": datetime.now(timezone.utc).isoformat(),
        "source": "Local Helix workflow simulation",
        "detection": yara_result,
        "file_scanned": str(target_file),
        "sha256": vt.get("sha256"),
        "file_type": vt.get("type_description"),
        "virustotal": {
            "malicious": stats.get("malicious", 0),
            "suspicious": stats.get("suspicious", 0),
            "undetected": stats.get("undetected", 0),
            "reputation": vt.get("reputation"),
            "names": vt.get("names", [])
        },
        "malicious_vendor_detections": [
            {
                "vendor": name,
                "result": details.get("result")
            }
            for name, details in vendors.items()
            if details.get("category") == "malicious"
        ],
        "status": "New",
        "environment": "Local simulation"
    }

    INCIDENT_DIR.mkdir(exist_ok=True)

    output = INCIDENT_DIR / "NB-CTI-001.json"

    with open(output, "w") as file:
        json.dump(incident, file, indent=4)

    print("\nIncident created successfully.")
    print(f"Incident ID: {incident['incident_id']}")
    print(f"VirusTotal malicious detections: {stats.get('malicious', 0)}")
    print(f"Incident saved to: {output}")


def main():
    if len(sys.argv) != 2:
        print("Usage: python integrations/helix_workflow.py <file>")
        sys.exit(1)

    target = Path(sys.argv[1])

    if not target.is_file():
        print("Error: Test file not found.")
        sys.exit(1)

    yara_result = run_yara(target)

    if not yara_result:
        print("No YARA match. No incident created.")
        return

    print("YARA match detected:")
    print(yara_result)

    vt = load_virustotal()
    create_incident(target, yara_result, vt)


if __name__ == "__main__":
    main()

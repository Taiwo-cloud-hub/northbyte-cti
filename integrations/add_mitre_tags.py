import json
from pathlib import Path

incident_file = Path("incidents/NB-CTI-001.json")

with open(incident_file) as file:
    incident = json.load(file)

incident["mitre_attack"] = [
    {
        "technique_id": "T1027",
        "technique_name": "Obfuscated Files or Information",
        "evidence": "VirusTotal tag: obfuscated",
        "assessment": "Tentative"
    },
    {
        "technique_id": "T1622",
        "technique_name": "Debugger Evasion",
        "evidence": "VirusTotal tag: detect-debug-environment",
        "assessment": "Tentative"
    }
]

with open(incident_file, "w") as file:
    json.dump(incident, file, indent=4)

print("MITRE ATT&CK candidate tags added.")

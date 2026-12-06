import json
from pathlib import Path
from html import escape

BASE = Path(__file__).resolve().parent.parent
INCIDENT = BASE / "incidents/NB-CTI-001.json"
OUTPUT = BASE / "dashboards/helix_dashboard.html"

with open(INCIDENT) as file:
    data = json.load(file)

vt = data["virustotal"]
mitre = data.get("mitre_attack", [])

vendors = data.get("malicious_vendor_detections", [])

vendor_rows = "".join(
    f"<tr><td>{escape(v['vendor'])}</td><td>{escape(v['result'])}</td></tr>"
    for v in vendors
)

mitre_rows = "".join(
    f"<tr><td>{escape(t['technique_id'])}</td>"
    f"<td>{escape(t['technique_name'])}</td>"
    f"<td>{escape(t['assessment'])}</td></tr>"
    for t in mitre
)

html = f"""
<!DOCTYPE html>
<html>
<head>
<title>NorthByte SOC Dashboard</title>
<style>
body {{font-family:Arial;background:#eef2f7;margin:30px;color:#172033}}
h1 {{color:#17365d}}
.cards {{display:flex;gap:15px;flex-wrap:wrap}}
.card {{background:white;padding:22px;border-radius:10px;
        min-width:150px;box-shadow:0 2px 6px #ccd}}
.value {{font-size:28px;font-weight:bold;color:#176b87}}
table {{width:100%;background:white;border-collapse:collapse;margin-bottom:25px}}
th,td {{padding:12px;border:1px solid #ddd;text-align:left}}
th {{background:#17365d;color:white}}
section {{margin-top:30px}}
.small {{color:#667085}}
</style>
</head>
<body>
<h1>NorthByte SOC Dashboard</h1>
<p class="small">Local Helix workflow simulation | Incident {escape(data['incident_id'])}</p>

<div class="cards">
<div class="card">YARA detections<div class="value">1</div></div>
<div class="card">Malicious detections<div class="value">{vt['malicious']}</div></div>
<div class="card">Suspicious<div class="value">{vt['suspicious']}</div></div>
<div class="card">Incident status<div class="value">{escape(data['status'])}</div></div>
<div class="card">MITRE candidates<div class="value">{len(mitre)}</div></div>
</div>

<section>
<h2>VirusTotal vendor results</h2>
<table>
<tr><th>Vendor</th><th>Detection</th></tr>
{vendor_rows}
</table>
</section>

<section>
<h2>MITRE ATT&CK candidate techniques</h2>
<table>
<tr><th>Technique ID</th><th>Technique</th><th>Assessment</th></tr>
{mitre_rows}
</table>
</section>

<section>
<h2>Incident information</h2>
<p><b>SHA-256:</b> {escape(data['sha256'])}</p>
<p><b>File type:</b> {escape(data['file_type'])}</p>
<p><b>Reputation:</b> {vt['reputation']}</p>
<p><b>Environment:</b> Local simulation</p>
</section>
</body>
</html>
"""

OUTPUT.write_text(html)
print(f"Dashboard created: {OUTPUT}")

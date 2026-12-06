# NorthByte Threat Intelligence Project

## Project Overview
NorthByte is a threat intelligence project focused on collecting,
analysing and documenting indicators of compromise (IOCs).

The project uses MalwareBazaar, VirusTotal, YARA and MISP to support
threat intelligence analysis and vulnerability investigation.

## Tools Used
- Kali Linux
- Python
- VirusTotal API
- MalwareBazaar API
- YARA
- MISP
- Docker

## Project Structure
- scripts/ - Python collection and analysis scripts
- yara/ - YARA detection rules
- evidence/ - Saved threat intelligence evidence
- reports/ - Investigation reports and documentation
- integrations/ - Local workflow simulation
- incidents/ - Locally generated incident records
- notifications/ - Simulated notification records
- dashboards/ - Local dashboard output

## Running the Scripts

Collect recent malware hashes:

    python scripts/get_hashes.py

Run VirusTotal hash enrichment:

    python scripts/check_hashes.py

API credentials must be configured locally as environment
variables. Never commit API keys or passwords to Git.

## YARA
The project includes a YARA rule in:

    yara/malware_detection.yara

The rule uses the investigated SHA-256 hash and illustrative
string indicators. Validate against the original sample before
using it operationally.

## MISP
MISP was deployed locally using Docker. NorthByte event 2123
contains the SHA-256 indicator, VirusTotal enrichment and YARA rule.

## Helix Workflow
A local Helix-style workflow simulation was developed.
It is not a live FireEye Helix integration.

## Limitations
- Original malware binary was not available for full analysis.
- MITRE ATT&CK mappings are tentative.
- Live FireEye Helix integration was not configured.
- External MISP synchronisation has not been verified.

## Security
Do not commit API keys, passwords, private tokens or sensitive
environment configuration files.

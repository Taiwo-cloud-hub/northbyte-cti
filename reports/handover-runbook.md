# NorthByte – SOC Handover Runbook

**Project:** NorthByte Threat Intelligence
**Date:** 6 December 2026
**Purpose:** Provide instructions for another analyst to understand, operate and maintain the NorthByte threat intelligence project.

## 1. Project Overview

NorthByte is a threat intelligence project that collects and analyses malware indicators using MalwareBazaar, VirusTotal, YARA and MISP.

The project includes Python scripts for hash collection and VirusTotal enrichment, a YARA detection rule, saved investigation evidence, MISP event records and a local demonstration of an automated SOC workflow.

The project was developed and tested in Kali Linux.

## 2. Project Structure

The main project directory is:

`~/northbyte-cti`

Important folders and files:

| Location | Purpose |
|---|---|
| `scripts/` | Python scripts for hash collection and VirusTotal enrichment |
| `data/` | MalwareBazaar hash dataset |
| `yara/` | YARA detection rules |
| `evidence/` | Saved VirusTotal JSON evidence |
| `reports/` | Investigation reports, scan logs and handover documents |
| `integrations/` | Local workflow simulation scripts |
| `incidents/` | Locally generated incident records |
| `notifications/` | Simulated notification records |
| `dashboards/` | Local HTML dashboard |

## 3. Prerequisites

The environment requires:

- Kali Linux
- Python 3
- Required Python packages used by the scripts
- MalwareBazaar API access for fresh hash collection
- VirusTotal API access for hash enrichment
- YARA
- Docker and Docker Compose for the local MISP environment

Check Python:

```bash
python --version
```

Check YARA:

```bash
yara --version
```

Check Docker:

```bash
sudo docker --version
```

## 4. API Credential Configuration

The project uses API credentials stored as environment variables.

The expected variable names are:

- `MALWAREBAZAAR_API_KEY`
- `VT_API_KEY`

Check whether they are configured without displaying the actual credentials:

```bash
echo ${MALWAREBAZAAR_API_KEY:+Configured}
echo ${VT_API_KEY:+Configured}
```

If a variable is blank, the corresponding key is not available in the current terminal session.

Configure credentials securely using the organisation's approved secrets-management process. Do not put API keys in scripts, reports, screenshots or Git commits.

**Handover status:** VirusTotal was configured during the final validation. MalwareBazaar was not configured in that terminal session, so fresh MalwareBazaar collection could not be tested.

## 5. Hash Collection

The collection script is:

` scripts/get_hashes.py `

Run:

```bash
python scripts/get_hashes.py
```

The script requires a valid MalwareBazaar API key.

The collected hashes are stored in:

`data/malwarebazaar_hashes.txt`

The project dataset contained 50 hashes at the time of handover.

If the API key is missing, the script reports that the MalwareBazaar API key is missing and stops.

## 6. VirusTotal Enrichment

The enrichment script is:

` scripts/check_hashes.py `

Run:

```bash
python scripts/check_hashes.py
```

The script reads hashes from:

`data/malwarebazaar_hashes.txt`

It queries VirusTotal and records the detection statistics. It also handles rate limits by pausing when required.

Expected output files include:

- `reports/vt-scan-results.log`
- `reports/hash-triage-summary.md`
- `evidence/malicious-hash-vt-response.json`

### Final validation result

A controlled single-hash test was completed on 6 December 2026.

The script successfully queried the sample hash and returned:

- 15 malicious detections
- 0 suspicious detections
- 0 harmless detections
- 49 undetected results

The script saved the expected JSON evidence, triage summary and scan log.

The original 50-hash dataset was restored after the test.

**Important:** VirusTotal detection counts can change as vendors update their results. Always record the date and preserve the raw response. Do not assume that an earlier detection count will remain the same.

## 7. YARA Detection

The NorthByte YARA rule is located at:

`yara/malware_detection.yara`

Check the installed version:

```bash
yara --version
```

Run the rule against an available test file:

```bash
yara yara/malware_detection.yara /path/to/test-file
```

Replace `/path/to/test-file` with the actual file being tested.

The rule checks the known SHA-256 hash and includes illustrative registry, mutex and URL strings.

**Important limitation:** The original malware binary was not available for full testing. The string indicators are examples, not confirmed behaviours of the original JAR. The rule must be validated against the original sample and checked for false positives before operational deployment.

## 8. MISP Access and Event Reference

MISP was deployed locally using Docker Compose from:

`~/northbyte-cti/misp-docker`

Check container status:

```bash
cd ~/northbyte-cti/misp-docker
sudo docker compose ps
```

Start the services if required:

```bash
sudo docker compose up -d
```

The local MISP interface was accessed through:

`http://localhost`

### NorthByte MISP event

- **Event title:** NorthByte – Malicious Java Sample Investigation
- **Event ID:** 2123
- **UUID:** `03e61f7e-8f75-44e7-919b-adfbfe92e428`
- **Threat level:** High
- **Analysis:** Initial
- **TLP marking:** TLP:AMBER
- **Attributes:** SHA-256 hash, VirusTotal enrichment comment and YARA rule

The event distribution was changed from Your Organisation Only to Connected Communities to address the assignment's wider-sharing objective.

**Important handover check:** Changing an event's distribution can cause MISP to mark it unpublished again. Verify the current Published status and publish the event again if required. Also verify that synchronisation partners are configured and authorised before claiming that partner SOCs have received the event. Selecting Connected Communities alone does not prove delivery.

## 9. Local Helix-Style Workflow Demonstration

The project includes a local workflow simulation. It is not a live FireEye Helix integration.

The main workflow script is:

`integrations/run_full_workflow.py`

The demonstration was run using a controlled test file:

```bash
python integrations/run_full_workflow.py /tmp/helix-test.txt
```

The local workflow demonstrates:

1. YARA scanning of a controlled test file.
2. Use of saved VirusTotal enrichment.
3. Creation of a local incident record.
4. Addition of tentative MITRE mappings.
5. Creation of a simulated notification record.
6. Generation of a local dashboard.

Generated outputs are stored in:

- `incidents/`
- `notifications/`
- `dashboards/`

**Limitation:** No FireEye Helix tenant, service account or live connector was available. No live Helix playbook, Helix incident ticket or external notification delivery was configured or tested.

## 10. Reports and Evidence

Important project documentation is stored in `reports/`.

Key files include:

- `threat-intel-dossier.md`
- `hash-triage-summary.md`
- `vt-scan-results.log`
- `helix-integration.md`
- `tuning-backlog.md`
- `handover-runbook.md`

The saved VirusTotal response is in:

`evidence/malicious-hash-vt-response.json`

The detailed investigation report and executive report should also be retained with the final handover package.

## 11. Troubleshooting

| Issue | Recommended check |
|---|---|
| MalwareBazaar API key missing | Check `MALWAREBAZAAR_API_KEY` in the current session |
| VirusTotal rate limit | Allow the script to pause and retry; avoid unnecessary large scans |
| MISP returns 502 Bad Gateway | Check container health using `sudo docker compose ps` and review MISP Core logs |
| MISP containers unhealthy | Review logs and allow the services time to initialise |
| YARA returns no match | Check the file path, rule syntax and whether the file contains a matching condition |
| Dashboard or incident not generated | Review the local workflow output and check the `incidents/`, `notifications/` and `dashboards/` folders |

## 12. Outstanding Work

The next analyst should prioritise:

1. Configure and test MalwareBazaar API access.
2. Validate the YARA rule against the original sample if it becomes available.
3. Review false-positive behaviour before deploying the rule.
4. Confirm MISP Connected Communities synchronisation and publication status.
5. Add MITRE ATT&CK Galaxy techniques to MISP if supported and backed by sufficient evidence.
6. Obtain authorised FireEye Helix access before attempting a live integration.
7. Keep API credentials and sensitive configuration files out of the repository.

## 13. Handover Summary

The NorthByte project includes working hash enrichment, saved threat intelligence evidence, a YARA rule, MISP event 2123 and a local workflow simulation.

The final single-hash VirusTotal validation was successful, and the original 50-hash dataset was restored.

The project is suitable for continued development and controlled testing. However, the original malware sample, MalwareBazaar API access, external MISP synchronisation and live FireEye Helix integration remain outstanding dependencies.

The next analyst should use this runbook alongside the README, investigation reports and tuning backlog when taking over the project.

**End of Runbook**

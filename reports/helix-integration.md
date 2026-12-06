# NorthByte CTI – FireEye Helix Integration Report

## 1. Introduction

The aim of this task was to demonstrate how YARA detection, VirusTotal enrichment, incident creation and SOC notifications can work together in a security operations workflow.

As access to the FireEye Helix tenant was not available, I created a local simulation using Python and the existing NorthByte project files. This allowed me to demonstrate the main stages of the intended workflow.

## 2. Existing Resources Used

The implementation reused work completed during previous tasks:

- The YARA rule in `yara/malware_detection.yara`.
- VirusTotal investigation results in `evidence/malicious-hash-vt-response.json`.
- The threat intelligence findings in `reports/threat-intel-dossier.md`.

The SHA-256 hash used was:

`8828061d6f519407511eed2f0d493550b66b0f4dfe7900a284bba7367061d463`

VirusTotal recorded three malicious detections, zero suspicious detections and a reputation score of -12.

## 3. Local Workflow Implementation

I created a local workflow to demonstrate the intended integration.

The following scripts were developed:

- `integrations/helix_workflow.py` – runs the YARA scan, reads the saved VirusTotal results and creates an incident record.
- `integrations/add_mitre_tags.py` – adds candidate MITRE ATT&CK techniques to the incident.
- `integrations/send_notification.py` – generates a SOC notification record.
- `integrations/run_full_workflow.py` – runs the different stages together.
- `dashboards/helix_dashboard.py` – generates a local HTML dashboard.

## 4. YARA Detection and VirusTotal Enrichment

A controlled test file containing the illustrative registry string `Software\MalwareKey` was created.

The YARA rule successfully detected the file. The workflow then retrieved the previously saved VirusTotal investigation results.

The enrichment included:

- SHA-256 hash.
- File type.
- Malicious and suspicious detection counts.
- VirusTotal reputation.
- Vendor detection names.

The three malicious vendor results were:

- Kingsoft – `Win32.Troj.Undef.a`
- Avast-Mobile – `FileRepMalware [Drp]`
- Tencent – `Java.Trojan.Agent.Majl`

The VirusTotal information came from the existing investigation file rather than a new live API request.

## 5. Incident Creation

Following the YARA match, the workflow generated a local incident record:

`incidents/NB-CTI-001.json`

The incident contains the detection result, file information, SHA-256 hash, VirusTotal enrichment and incident status.

The incident was assigned the reference `NB-CTI-001` and its initial status was set to New.

## 6. MITRE ATT&CK Mapping

Two candidate techniques were added to the incident:

- T1027 – Obfuscated Files or Information.
- T1622 – Debugger Evasion.

These mappings were based on the VirusTotal tags `obfuscated` and `detect-debug-environment`.

Both were marked as tentative because the tags alone do not confirm that the sample performed these behaviours.

## 7. SOC Notification

A notification record was generated and saved as:

`notifications/NB-CTI-001-notification.json`

The record contains the incident reference, SHA-256 hash, VirusTotal detection count and notification message.

Actual email delivery was not configured because no SOC distribution list or email service was available. The notification was therefore recorded as simulated rather than sent.

## 8. Dashboard

A local HTML dashboard was created at:

`dashboards/helix_dashboard.html`

The dashboard displays:

- YARA detection count.
- VirusTotal malicious and suspicious detection counts.
- Incident status.
- Vendor detection results.
- Candidate MITRE ATT&CK techniques.
- Incident information.

The dashboard was opened and checked in Firefox.

## 9. End-to-End Testing

The complete workflow was executed using:

```bash
python integrations/run_full_workflow.py /tmp/helix-test.txt
```

The test completed successfully.

The following stages were confirmed:

1. YARA detected the controlled test file.
2. The incident record was created.
3. VirusTotal investigation results were added.
4. MITRE ATT&CK candidate tags were added.
5. A simulated SOC notification record was generated.
6. The local dashboard was regenerated.

All local workflow stages completed without errors.

## 10. Limitations

The actual FireEye Helix tenant was not available during this task. Therefore, the following activities were not completed inside the commercial platform:

- Service-account permission verification.
- Actual Helix connector configuration.
- Uploading the YARA rule into Helix.
- Deploying a native Helix playbook.
- Live VirusTotal API enrichment through Helix.
- Actual incident ticket creation inside Helix.
- Email delivery to a SOC distribution list.
- Deployment of a dashboard within Helix.

The local implementation demonstrates the intended workflow but should not be considered an actual FireEye Helix deployment.

## 11. Conclusion

This task provided practical experience in connecting malware detection, threat intelligence enrichment, incident creation, MITRE ATT&CK mapping and SOC notification processes.

Although the FireEye Helix environment was unavailable, I was able to build and test a local workflow using Python and the existing NorthByte project resources.

The successful test demonstrated how these different stages can be brought together to support a SOC investigation and incident response process.

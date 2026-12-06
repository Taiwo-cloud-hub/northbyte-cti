# NorthByte – SOC Pipeline Tuning Backlog

**Project:** NorthByte Threat Intelligence
**Date:** 6 December 2026
**Purpose:** Record known limitations, risks and improvements for the next analyst or SOC team.

## 1. Priority Improvements

| Priority | Area | Current limitation | Recommended improvement |
|---|---|---|---|
| High | MalwareBazaar collection | The MalwareBazaar API key is not currently configured in the terminal. | Configure and test the API key securely before running fresh hash collection. |
| High | VirusTotal enrichment | API requests are subject to rate limits. The script pauses between requests, but larger scans can take time. | Retain rate-limit handling, monitor failed requests and use controlled batch sizes. |
| High | YARA detection | The registry, mutex and URL strings are illustrative and have not been confirmed in the original sample. | Test against the original sample when available and review false positives before wider deployment. |
| High | MISP sharing | The event was changed to Connected Communities, but external synchronisation has not been verified. | Confirm authorised sharing arrangements and test synchronisation with an approved partner instance. |
| Medium | MITRE ATT&CK | T1027 and T1622 are tentative mappings based on VirusTotal metadata. | Validate the behaviours with additional evidence before treating the mappings as confirmed. |
| Medium | VirusTotal reporting | Detection counts can change as security vendors update their results. | Record the scan date and preserve the raw JSON response for each investigation. |
| Medium | Helix integration | Only a local workflow simulation was completed. No live FireEye Helix tenant was available. | Obtain authorised tenant access and configure and test the real connector and playbook. |
| Medium | Documentation | Some workflows depend on manually checking generated files and results. | Add clearer validation checks and document expected outputs for each stage. |

## 2. False-Positive Risks

The current YARA rule contains example strings that were used to demonstrate matching. They are not confirmed characteristics of the investigated Java sample.

Potential risks include:

- A legitimate file containing one of the example strings could trigger a match.
- A hash-only match will identify the exact known file but will not detect modified versions.
- A new or modified malware sample may not match the existing hash.
- VirusTotal metadata tags may suggest behaviour that has not been independently confirmed.

**Recommended action:** Test the rule against known benign files and the original sample, if available. Review every match before using the rule for automated blocking.

## 3. Operational Improvements

1. Keep API credentials in environment variables or another approved secrets-management solution.
2. Avoid committing credentials, tokens or private configuration files to Git.
3. Keep the original hash dataset unchanged during testing.
4. Save raw API responses and dated scan summaries.
5. Monitor API rate limits and record failed requests.
6. Review MISP distribution and TLP markings before sharing intelligence.
7. Test the complete workflow after any significant script or rule changes.

## 4. Outstanding Dependencies

- MalwareBazaar API key configuration.
- Access to the original Java sample for deeper analysis.
- Validation of external MISP synchronisation.
- Successful addition of MITRE ATT&CK Galaxy techniques where supported.
- Access to a real FireEye Helix environment for live integration testing.

## 5. Handover Recommendation

The next analyst should address the high-priority items first, validate the YARA rule before operational use, and confirm all sharing arrangements. The local Helix simulation should remain clearly identified as a proof of concept until a real integration is available.

**Backlog status:** Documented for future improvement. Items should be closed only after the recommended changes have been tested and verified.

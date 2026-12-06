# Framework mapping

Every ID below was checked against its source on 2026-12-06, at the level stated.

| Kit part | NIST AI RMF 1.0 | NIST SP 800-53 Rev. 5 | NIST CSF 2.0 | OWASP Top 10 for LLM Apps 2025 |
|---|---|---|---|---|
| Hunting rules for AI services (chat, DNS) | GOVERN 1.6 | CM-8, AC-20, SI-4 | ID.AM-02, DE.CM-01 | |
| Large upload rule and burst correlation | | SI-4, AC-20 | DE.CM-01 | LLM02:2025 |
| Model API rule | | CM-11, AC-20, SA-9 | ID.AM-02, ID.AM-04 | |
| Model download and local runtime rules | | CM-7, CM-11 | PR.PS-02, DE.CM-09 | |
| Acceptable use policy | GOVERN 1.2 | PL-4, CM-10 | GV.PO-01 | LLM02:2025 |
| Intake form and register | GOVERN 1.6, GOVERN 6.1 | CM-8, SA-9, RA-3 | ID.AM-02, ID.AM-04, GV.SC-04 | |
| Sanctioned-services filter | | CM-7(5) | | |

## Sources and what was checked

- **NIST AI RMF 1.0.** Statement text of GOVERN 1.2, 1.6 and 6.1 read on the NIST AI Resource Center playbook pages. GOVERN 1.6: "Mechanisms are in place to inventory AI systems and are resourced according to organizational risk priorities."
- **NIST SP 800-53 Rev. 5.** Control IDs and titles checked against NIST's OSCAL catalog (`usnistgov/oscal-content`, `NIST_SP-800-53_rev5_catalog.json`): AC-20 Use of External Systems, CM-7 Least Functionality, CM-7(5) Authorized Software (Allow-by-exception), CM-8 System Component Inventory, CM-10 Software Usage Restrictions, CM-11 User-installed Software, PL-4 Rules of Behavior, RA-3 Risk Assessment, SA-9 External System Services, SI-4 System Monitoring. Titles only; the mapping to each control's full text is judgment.
- **NIST CSF 2.0.** Subcategory IDs and statements checked against NIST's OSCAL CSF 2.0 catalog: GV.PO-01, GV.SC-04, ID.AM-02, ID.AM-04, PR.PS-02, DE.CM-01, DE.CM-09.
- **OWASP.** LLM02:2025 Sensitive Information Disclosure, checked on genai.owasp.org.
- **MITRE ATT&CK and ATLAS.** Not used. Shadow AI is mostly staff doing their jobs with the wrong tool, not an adversary technique, and tagging it as exfiltration would overstate it. The rules carry no ATT&CK tags.

This is a mapping for orientation, not a compliance claim.

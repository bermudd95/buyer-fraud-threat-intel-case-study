# Buyer Fraud Threat Intelligence Case Study

**Case ID:** BTIU-CS-2026-001  
**Focus:** Suspected account takeover (ATO) followed by possible return/refund abuse  
**Account:** ACC-78421 — Jordan M. Hale *(synthetic identity)*  
**Activity tracking label:** RIVER-77 *(simulated session / event-cluster label)*

---

## Overview

Case materials for a buyer-fraud investigation workflow:

1. Scenario and timeline
2. Public-source research notes (with source register)
3. Threat profile with observed / assessed / hypothesized indicators
4. ATT&CK-oriented mappings separated from fraud typologies
5. Intelligence report
6. Pattern analysis script on the event set

---

## Structure

```
├── README.md
├── docs/
│   ├── 01_scenario.md
│   ├── 02_osint_notes.md
│   ├── 03_threat_profile.md
│   ├── 04_attack_mapping.md
│   └── 05_intelligence_report.md
├── data/
│   ├── README.md
│   └── synthetic_events.csv
└── scripts/
    └── pattern_analysis.py
```

---

## Scope and limitations

- All case data is **synthetic**.
- Research is limited to lawful, publicly available sources. No dark-web access, no adversarial personas, no live targeting of accounts or marketplaces.
- RIVER-77 is a simulated tracking label for a suspicious session/event cluster — not a confirmed actor identity.
- Refund figures are **requested** amounts only; the dataset does not record approval or confirmed loss.
- Detection recommendations are illustrative.
- Confidence language separates observed evidence from assessment and hypothesis.

---

## Run the analysis script

```bash
cd scripts
python pattern_analysis.py
```

Requires Python 3.10+. Standard library only.

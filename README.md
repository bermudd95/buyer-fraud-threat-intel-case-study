# Buyer Fraud Threat Intelligence Case Study

**Case ID:** BTIU-CS-2026-001  
**Focus:** Account Takeover (ATO) followed by return/refund abuse  
**Account:** ACC-78421 — Jordan M. Hale  
**Threat tracking label:** RIVER-77

---

## Overview

Investigation of a linked buyer-fraud sequence:

1. Scenario and timeline
2. Public-source research notes on ATO and refund-abuse indicators
3. Threat profile with confidence levels
4. Technique mapping notes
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
│   └── synthetic_events.csv
└── scripts/
    └── pattern_analysis.py
```

---

## Scope and limitations

- Case data is synthetic.
- Research is limited to lawful, publicly available sources. No dark-web access, no adversarial personas, no live targeting of accounts or marketplaces.
- Detection recommendations are illustrative.
- Confidence language separates observed evidence from assessment.

---

## Run the analysis script

```bash
cd scripts
python pattern_analysis.py
```

Requires Python 3.10+. Standard library only.

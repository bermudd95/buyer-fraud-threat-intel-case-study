# Buyer Fraud Threat Intelligence Case Study

**Status:** Private / in progress  
**Focus:** Synthetic Account Takeover (ATO) followed by return/refund abuse  
**Purpose:** Portfolio demonstration of fraud investigation methodology, threat profiling, and detection recommendations for a Buyer Threat Intelligence–style role.

---

## What this is

A realistic, mid-level investigator case study that walks through:

1. A synthetic buyer-fraud scenario (ATO → refund/return abuse)
2. Lawful open-source research on the technique and common indicators
3. A structured threat profile with confidence levels
4. MITRE ATT&CK mapping where applicable
5. Practical detection / risk-indicator recommendations
6. A short intelligence-style report
7. A simple Python script for basic pattern analysis on synthetic event data

This is intentionally scoped to an investigator with strong fraud-case experience who is developing specialized threat-intelligence tradecraft — not a senior intelligence product or production detection-engineering deliverable.

---

## Project structure

```
├── README.md
├── docs/
│   ├── 01_scenario.md          # Synthetic case narrative
│   ├── 02_osint_notes.md       # Lawful public-source research notes
│   ├── 03_threat_profile.md    # Behavior, indicators, confidence
│   ├── 04_attack_mapping.md    # ATT&CK / technique notes
│   └── 05_intelligence_report.md  # Final report product
├── data/
│   └── synthetic_events.csv    # Small synthetic event set
└── scripts/
    └── pattern_analysis.py     # Simple enrichment / pattern script
```

---

## Scope and limitations (read this)

- All case data is **synthetic**.
- OSINT is limited to **lawful, publicly available** sources only. No dark-web access, no adversarial personas, no live targeting of real accounts or marketplaces.
- Detection logic is illustrative, not production-ready.
- Confidence language is used deliberately: observed evidence vs. assessment.

---

## How to run the script

```bash
cd scripts
python pattern_analysis.py
```

Requires Python 3.10+ and the standard library only (no external packages required for the initial version).

---

## Author note

Built as a learning and portfolio exercise to practice structured fraud-intelligence work: turning investigation findings into clear profiles, indicators, and recommendations that detection and enforcement partners can use.

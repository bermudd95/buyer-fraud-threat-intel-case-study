# Buyer Fraud Threat Intelligence Case Study

**Case ID:** BTIU-CS-2026-001  
**Focus:** Suspected account takeover (ATO) followed by possible return/refund abuse  
**Account:** ACC-78421 — Jordan M. Hale *(synthetic identity)*  
**Activity tracking label:** RIVER-77 *(simulated session / event-cluster label)*

Portfolio investigation materials: scenario, public-source notes, threat profile, technique/typology mapping, intelligence report, synthetic event data, and a pattern-analysis script.

---

## How to read this repo

| Order | Document | Purpose |
|-------|----------|---------|
| 1 | `docs/01_scenario.md` | Case narrative and high-level timeline |
| 2 | `data/synthetic_events.csv` | Event-level evidence |
| 3 | `docs/02_osint_notes.md` | Public indicator context + source register |
| 4 | `docs/03_threat_profile.md` | Observed / assessed / hypothesis tiers |
| 5 | `docs/04_attack_mapping.md` | ATT&CK concepts vs fraud typologies |
| 6 | `docs/05_intelligence_report.md` | Formal intelligence report |
| 7 | `scripts/pattern_analysis.py` | Reproducible timeline and correlation checks |

---

## Structure

```
├── README.md
├── LICENSE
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
python3 pattern_analysis.py
```

Requires Python 3.10+. Standard library only.

### Sample output (abbreviated)

```
============================================================
Case analysis: BTIU-CS-2026-001
Account: ACC-78421 (Jordan M. Hale, synthetic)
Activity tracking label: RIVER-77 (session/event cluster)
Events: 13
============================================================

Key intervals (observed)
------------------------------------------------------------
  Historical login → new login: 13 days 12 hours
  New login → password change: 17 minutes
  Password change → first address change: 7 minutes
  First → last post-login order span: 82 minutes (3 orders)

Order-level correlation
------------------------------------------------------------
  ORD-1006: order=True delivery=True refund=True amount=$89.00
    Discrepancy: 'did not receive' refund after delivery scan
  ORD-1007: order=True delivery=True refund=True amount=$124.00

Requested refund value
------------------------------------------------------------
  Total requested on refund_request rows: $213.00
  Note: requests only — dataset does not record approval, settlement, or confirmed loss.

These indicators support further investigation. They do not by themselves establish
account compromise, operator identity, credential source, or realized financial loss.
```

---

## License

MIT. See [LICENSE](LICENSE).

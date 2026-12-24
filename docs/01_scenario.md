# 01 — Scenario: Suspected ATO followed by Possible Return/Refund Abuse

**Case ID:** BTIU-CS-2026-001  
**Account:** ACC-78421 — Jordan M. Hale *(synthetic identity)*  
**Activity tracking label:** RIVER-77 *(simulated; assigned to the suspicious session and associated event cluster)*  
**Primary abuse types under assessment:** Suspected Account Takeover (ATO) → Possible Return / Refund Abuse

---

## Summary

Account ACC-78421 (Jordan M. Hale, synthetic) shows a sudden login from a new device and location after limited recent activity in this case file. Within a short window the password is changed, the primary shipping address is updated, and several moderate-value orders are placed. After carrier delivery scans, refund/return requests are filed, including one “did not receive” claim that conflicts with a delivery record.

The investigation treats the sequence as a candidate linked modus operandi: access → control changes → spend → possible monetization via refund/return requests. The available evidence supports an assessment of **suspected** account takeover followed by **possible** refund/return abuse. It does not independently establish the credential source, the identity of the session operator, or approved refunds / confirmed loss.

---

## Timeline (high level)

| Time (relative) | Event |
|-----------------|--------|
| T-14 days (approx.) | Historical login from prior device/location (dev-hist-01, US-WA) |
| T-12 days (approx.) | Low-value order from historical device |
| T-0 (Day 0) | Successful login from new device + new IP/geo (dev-new-77, US-NJ); password change within ~17 minutes |
| T+24 min | Primary shipping address changed |
| T+1–6 hrs | Three orders placed (apparel / electronics accessory) |
| T+2–3 days | Carrier delivery scans for two orders |
| T+5–6 days | Refund requests on those two orders; one “did not receive” claim despite delivery scan |
| T+7 days | Additional address change |

Event-level detail is in `data/synthetic_events.csv`.

---

## Notes

- All account, identity, device, IP, order, and event data in this case file are **synthetic**.
- No dark-web collection, adversarial persona activity, or live-account targeting was performed.
- **RIVER-77** is a simulated tracking label assigned to the suspicious session and associated activity cluster. It does not represent a confirmed individual, threat actor, or group.
- Geographic labels are scenario attributes. IP values use reserved documentation ranges and are not verified geolocation results.
- Refund rows record **requests** only. Approval, settlement, and confirmed loss are not in this dataset.
- The available evidence supports an assessment of suspected account takeover followed by possible refund/return abuse; it does not independently establish the credential source or identity of the session operator.

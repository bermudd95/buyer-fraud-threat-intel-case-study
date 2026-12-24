# 01 — Scenario: ATO followed by Return/Refund Abuse

**Case ID:** BTIU-CS-2026-001  
**Account:** ACC-78421 — Jordan M. Hale  
**Threat tracking label:** RIVER-77  
**Primary abuse types:** Account Takeover (ATO) → Return / Refund Abuse

---

## Summary

Account ACC-78421 (Jordan M. Hale) shows a sudden login from a new device and location after a quiet period. Within a short window the password is changed, the primary shipping address is updated, and several moderate-value orders are placed using a stored payment method. Shortly after delivery confirmation, refund/return requests are filed citing “item not as described” or “did not receive,” including at least one claim that conflicts with carrier delivery data.

The investigation treats the sequence as a linked modus operandi: compromise → control changes → spend → monetization via refunds/returns.

---

## Timeline (high level)

| Time (relative) | Event |
|-----------------|--------|
| T-14 days | Last normal login and low-value order from historical device/location (dev-hist-01, US-WA) |
| T-0 (Day 0) | Successful login from new device + new IP/geo (dev-new-77, US-NJ); password change within ~20 minutes |
| T+25 min | Primary shipping address changed |
| T+1–6 hrs | Three orders placed (apparel / electronics accessory), stored payment path |
| T+2–4 days | Carrier scans show delivered for at least two orders |
| T+5–8 days | Refund/return requests on multiple orders; one “did not receive” claim despite delivery scan |
| T+9 days | Additional address change |

Event-level detail is in `data/synthetic_events.csv`.

---

## Notes

- All account and event data in this case file is synthetic.
- No dark-web collection or live targeting was performed.
- RIVER-77 is an internal tracking label for the unattributed operator of the new session; no personal identity for the operator has been established.

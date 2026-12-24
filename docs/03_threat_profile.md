# 03 — Threat Profile

**Case ID:** BTIU-CS-2026-001  
**Account:** ACC-78421 — Jordan M. Hale *(synthetic identity)*  
**Activity tracking label:** RIVER-77 *(simulated; suspicious session / event cluster)*  
**Profile type:** Modus operandi / behavior profile

---

## Behavior summary

Observed sequence on ACC-78421:

1. New session from previously unseen device/IP after limited recent activity in this case file.
2. Password change shortly after the new login.
3. Shipping address change.
4. Multiple orders placed.
5. Refund/return requests after delivery events, including at least one claim inconsistent with carrier data.

**Assessment (moderate confidence on pattern only):** The sequence is consistent with **suspected** account takeover followed by **possible** refund/return abuse. RIVER-77 is a simulated tracking label for the suspicious session and associated activity; the identity of the session operator and the credential acquisition method remain unknown. Individual steps can occur in legitimate activity; the combination and timing increase concern and warrant further investigation.

---

## Indicators

### Observed (higher confidence)

| Indicator | Notes |
|-----------|--------|
| New device + new geo login | dev-new-77 / 198.51.100.23 (US-NJ synthetic label); first-seen in this case file |
| Password change within ~17 minutes of new login | Tight timing window |
| Shipping address change after password change | ~7 minutes later |
| Multiple orders in a short window after control changes | Three orders within ~82 minutes |
| Refund/return requests after delivery scans | Includes “did not receive” claim on a delivered order |

### Assessed / probable (medium confidence on association, not identity)

| Assessment | Basis |
|------------|--------|
| Session **may be** unauthorized | First-seen device and location, followed by credential and address changes |
| Refund activity **may be** associated with the same suspicious session | Same account and short time window after the control changes |
| Activity **may** represent attempted value extraction | Refund requests follow delivery scans, including one delivery-claim discrepancy |

### Possible / low confidence (hypotheses only)

| Hypothesis | Why low confidence |
|------------|---------------------|
| Credential obtained via stuffing or phishing | No direct evidence in this case file; common public technique only |
| Session operator is part of a larger ring | Single-account case; no cross-account linking performed |
| Same pattern will appear on additional accounts | Not observed in this dataset |
| Session operator identity | Not established |

---

## Infrastructure / technical notes

- Login IP (198.51.100.23) uses a reserved documentation range; geo label is synthetic.
- Device ID dev-new-77 is first-seen relative to events in this case file.
- No malware or host-forensic artifacts are included.
- No external infrastructure (C2, phishing kit, etc.) is asserted.

---

## Relationships

- **ACC-78421 → dev-new-77 / 198.51.100.23:** first-seen relationship in the case window.
- **ACC-78421 → new shipping address:** created after password change.
- **Orders → refund requests:** same `order_id` values appear on order, delivery, and refund rows where applicable.

No confirmed links to other customer accounts.

---

## Confidence statement

**Moderate confidence** that the observed event sequence is consistent with **suspected** account takeover followed by **possible** refund/return abuse, based on timeline correlation and indicator clustering.

**Low / undetermined confidence** regarding the identity of the session operator, credential acquisition method, and any broader threat-group affiliation.

Stronger pattern confidence would require additional internal signals (device graph, payment risk, historical refund rate, linked accounts, refund outcomes).

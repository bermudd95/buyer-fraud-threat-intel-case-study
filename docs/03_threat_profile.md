# 03 — Threat Profile

**Case ID:** BTIU-CS-2026-001  
**Account:** ACC-78421 — Jordan M. Hale  
**Threat tracking label:** RIVER-77  
**Profile type:** Modus operandi / behavior profile

---

## Behavior summary

Observed sequence on ACC-78421:

1. New session from previously unseen device/IP after a quiet period.
2. Password change shortly after the new login.
3. Shipping address change.
4. Multiple orders placed using a stored payment method.
5. Refund/return requests after delivery events, including at least one claim inconsistent with carrier data.

**Assessment (moderate confidence):** The sequence is consistent with account takeover by RIVER-77 followed by attempted monetization through refund/return abuse. Individual steps can occur in legitimate activity; the combination and timing increase concern.

---

## Indicators

### Observed (higher confidence)

| Indicator | Notes |
|-----------|--------|
| New device + new geo login | dev-new-77 / 198.51.100.23 (US-NJ); no prior history on this account |
| Password change within ~20 minutes of new login | Tight timing window |
| Shipping address change after password change | Control of delivery destination |
| Multiple orders in a short window after control changes | Velocity relative to prior account behavior |
| Refund/return requests after delivery scans | Includes “did not receive” claim on a delivered order |

### Assessed / probable (medium confidence)

| Assessment | Basis |
|------------|--------|
| Session is not the legitimate account holder (Jordan M. Hale) | New device, credential change, and rapid profile changes |
| Refund activity is linked to the same compromise | Same account, short time window, follows control changes |
| Intent includes extracting value via policy abuse | Orders + refund claims after delivery confirmation |

### Possible / low confidence (hypotheses only)

| Hypothesis | Why low confidence |
|------------|---------------------|
| Credential obtained via stuffing or phishing | No direct evidence in this case file; common public technique only |
| Operator is part of a larger ring | Single-account case; no cross-account linking performed |
| Same operator will target additional accounts | Not observed in this dataset |

---

## Infrastructure / technical notes

- Login IP (198.51.100.23) and device ID (dev-new-77) are first-seen relative to account history.
- No malware or host-forensic artifacts are included in this case file.
- No external infrastructure (C2, phishing kit, etc.) is asserted.

---

## Relationships

- **ACC-78421 → dev-new-77 / 198.51.100.23:** first-seen relationship in the case window.
- **ACC-78421 → new shipping address:** created after password change.
- **Orders → refund requests:** same order IDs appear in both purchase and refund events.

No confirmed links to other customer accounts.

---

## Confidence statement

Primary evidence is the **timeline and multi-event correlation**. Single events (a new login, a refund request) are weak in isolation. The clustered sequence supports a moderate-confidence assessment of ATO by RIVER-77 leading into refund/return abuse. Stronger confidence would require additional internal signals (device graph, payment risk, historical refund rate, linked accounts).

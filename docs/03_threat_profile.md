# 03 — Threat Profile (Synthetic Case)

**Case ID:** BTIU-CS-2026-001  
**Profile type:** Modus operandi / behavior profile (not a named threat actor)  
**Last updated:** Draft

---

## Behavior summary

Observed sequence on a single synthetic customer account:

1. New session from previously unseen device/IP after a quiet period.
2. Password change shortly after the new login.
3. Shipping address change.
4. Multiple orders placed using a stored payment method.
5. Refund/return requests after delivery events, including at least one claim inconsistent with carrier data.

**Assessment (moderate confidence):** The sequence is consistent with account takeover followed by attempted monetization through refund/return abuse. Individual steps can occur in legitimate activity; the combination and timing increase concern.

---

## Indicators

### Observed (higher confidence)

| Indicator | Notes |
|-----------|--------|
| New device + new geo login | No prior history of this device/IP on the account in the synthetic data |
| Password change within ~20 minutes of new login | Tight timing window |
| Shipping address change after password change | Control of delivery destination |
| Multiple orders in a short window after control changes | Velocity relative to prior account behavior |
| Refund/return requests after delivery scans | Includes at least one “did not receive”-style claim |

### Assessed / probable (medium confidence)

| Assessment | Basis |
|------------|--------|
| Session is not the legitimate account holder | Combination of new device, credential change, and rapid profile changes |
| Refund activity is linked to the same compromise | Same account, short time window, follows control changes |
| Intent includes extracting value via policy abuse | Orders + refund claims after delivery confirmation |

### Possible / low confidence (hypotheses only)

| Hypothesis | Why low confidence |
|------------|---------------------|
| Credential obtained via stuffing or phishing | No direct evidence in synthetic data; common public technique only |
| Actor is part of a larger ring | Single-account synthetic case; no cross-account linking performed |
| Same actor will target additional accounts | Not observed in this dataset |

---

## Infrastructure / technical notes (synthetic)

- Login IP and device ID are new relative to account history (see event data).
- No malware or host-forensic artifacts are part of this case study.
- No external infrastructure (C2, phishing kit, etc.) is asserted.

---

## Relationships

- **Account → new device/IP:** first-seen relationship in the synthetic window.
- **Account → new shipping address:** created after password change.
- **Orders → refund requests:** same order IDs appear in both purchase and refund events.

No confirmed links to other customer accounts in this exercise.

---

## Confidence statement

This profile treats the **timeline and multi-event correlation** as the primary evidence. Single events (a new login, a refund request) are weak in isolation. The clustered sequence supports a moderate-confidence assessment of ATO leading into refund/return abuse. Stronger confidence would require additional internal signals (device graph, payment risk, historical refund rate, linked accounts) that are outside the scope of this synthetic case.

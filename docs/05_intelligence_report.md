# Intelligence Report

**Case ID:** BTIU-CS-2026-001  
**Title:** Account Takeover Leading to Return/Refund Abuse  
**Subject account:** ACC-78421 (Jordan M. Hale)  
**Threat designator:** Unattributed session operator (tracking label: RIVER-77)  
**Report date:** 24 November 2026

---

## 1. Executive summary

Account ACC-78421, registered to Jordan M. Hale, shows a clustered sequence of a new-device login, password change, shipping address change, multiple orders, and refund/return requests—including a “did not receive” claim after carrier delivery confirmation.

**Assessment (moderate confidence):** The timeline is consistent with account takeover by an unattributed operator (RIVER-77) followed by attempted monetization through refund and return abuse. Individual events can occur in legitimate use; the combination and timing warrant investigative review and support detection design.

---

## 2. Scope and methodology

- Primary data: account event timeline for ACC-78421 (`data/synthetic_events.csv`)
- Methods: chronological reconstruction, multi-event correlation, comparison against publicly documented ATO and refund-abuse indicators, technique mapping
- Limitations: no host forensics, no credential-source attribution, no cross-account graph in this case file

---

## 3. Subject and threat identifiers

| Field | Value |
|-------|--------|
| Account ID | ACC-78421 |
| Account holder (name on file) | Jordan M. Hale |
| Historical device | dev-hist-01 (US-WA) |
| Suspect session device | dev-new-77 (US-NJ) |
| Suspect session IP | 198.51.100.23 |
| Threat tracking label | RIVER-77 |

RIVER-77 is an internal label for the unattributed operator of the new session. No personal identity for the operator has been established.

---

## 4. Timeline of observed activity

| Time (UTC) | Activity |
|------------|----------|
| 2026-11-01 14:22 | Successful login — historical device (dev-hist-01), US-WA |
| 2026-11-03 09:10 | Low-value order ($28.50) from historical device |
| 2026-11-15 02:41 | Successful login — new device (dev-new-77), US-NJ |
| 2026-11-15 02:58 | Password change from new device |
| 2026-11-15 03:05 | Primary shipping address updated |
| 2026-11-15 03:40 | Order — apparel ($89.00) |
| 2026-11-15 04:15 | Order — electronics accessory ($124.00) |
| 2026-11-15 05:02 | Order — apparel ($67.50) |
| 2026-11-17 18:00 | Carrier delivery scan — order E006 |
| 2026-11-18 12:30 | Carrier delivery scan — order E007 |
| 2026-11-20 10:05 | Refund request — “did not receive” on E006 ($89.00) |
| 2026-11-21 16:40 | Refund request — “item not as described” on E007 ($124.00) |
| 2026-11-22 09:15 | Additional shipping address change |

---

## 5. Modus operandi

Assessed sequence:

1. Access the existing account (credential source not established in this file).
2. Change password and shipping address to establish control.
3. Place multiple orders using account trust and stored payment capability.
4. Submit refund/return claims after delivery activity, including at least one claim inconsistent with carrier data.

The activity is treated as a single linked modus operandi rather than isolated incidents.

---

## 6. Key indicators

Stronger when observed together:

- First-seen device and geo on an account with prior quiet or low-velocity history
- Password change within a short window of the new session
- Shipping address change after the credential change
- Order velocity above the account’s recent baseline
- Refund or return claims that conflict with delivery confirmation

Detailed confidence breakdown (observed vs. assessed vs. hypothesis) is in `docs/03_threat_profile.md`.

---

## 7. Estimated impact

Refund-related order value in this case file totals **$213.00** across two claims (E006 and E007).  
Actual loss depends on refund approval, return inspection, and whether the pattern appears on linked accounts. No cross-account linking was completed in this file.

---

## 8. Recommended actions

**Detection / risk**

- Prioritize sequence review: new-device login → password change → address change → elevated order velocity → refund claim
- Elevate cases where refund claims conflict with carrier delivery scans
- Evaluate first-seen device and short-window credential/address changes as supporting risk features

**Investigations / enforcement**

- Preserve full login, device, address, order, delivery, and refund timelines for ACC-78421
- Document claim language against delivery evidence
- If the same device, IP, or address pattern appears on additional accounts, package for Legal and policy enforcement review

**Collection gaps**

- Credential acquisition method (phishing, stuffing, purchase, or other) not established
- No multi-account linkage in this file
- No production device-intelligence or payment-risk score fields included

---

## 9. Technique notes

Primary themes: use of valid accounts, account manipulation (credential and address control), and monetization through refund/return policy abuse. See `docs/04_attack_mapping.md`.

---

## 10. Confidence statement

Moderate confidence that the observed sequence represents account takeover by RIVER-77 followed by refund/return abuse, based on timeline correlation and indicator clustering. Higher confidence would require additional internal signals (device graph, payment risk, linked accounts, or credential-source evidence).

---

*End of report*

# Intelligence Report

**Case ID:** BTIU-CS-2026-001  
**Title:** Suspected Account Takeover Leading to Possible Return/Refund Abuse  
**Subject account:** ACC-78421 (Jordan M. Hale — *synthetic identity*)  
**Activity tracking label:** RIVER-77 (*simulated; assigned to the suspicious session and associated event cluster*)  
**Report date:** 24 November 2026 (*simulated report date*)

---

## 1. Executive summary

Account ACC-78421, registered to Jordan M. Hale (synthetic), shows a clustered sequence of a new-device login, password change, shipping address change, multiple orders, and refund/return requests—including a “did not receive” claim after carrier delivery confirmation.

**Assessment (moderate confidence on pattern only):** The timeline is consistent with **suspected** account takeover followed by **possible** monetization through refund and return abuse. RIVER-77 is a simulated tracking label for the suspicious session and associated activity cluster; it does not identify a confirmed individual or group. Individual events can occur in legitimate use; the combination and timing warrant investigative review. This case file does not establish confirmed compromise, session-operator identity, credential source, or realized financial loss.

---

## 2. Scope and methodology

- Primary data: account event timeline for ACC-78421 (`data/synthetic_events.csv`)
- Methods: chronological reconstruction, multi-event correlation via `order_id`, interval analysis, comparison against publicly documented ATO and refund-abuse indicators, technique/typology mapping
- Limitations: no host forensics, no credential-source attribution, no cross-account graph, no refund approval/settlement records

---

## 3. Subject and activity identifiers

| Field | Value |
|-------|--------|
| Account ID | ACC-78421 |
| Account holder (name on file) | Jordan M. Hale *(synthetic)* |
| Historical device | dev-hist-01 (US-WA synthetic label) |
| Suspicious session device | dev-new-77 (US-NJ synthetic label) |
| Suspicious session IP | 198.51.100.23 (documentation-range address) |
| Activity tracking label | RIVER-77 *(simulated session/event-cluster label)* |

Geographic labels are scenario attributes, not verified IP geolocation. RIVER-77 does not represent a confirmed threat actor identity.

---

## 4. Timeline of observed activity

| Time (UTC) | Activity |
|------------|----------|
| 2026-11-01 14:22 | Successful login — historical device (dev-hist-01), US-WA |
| 2026-11-03 09:10 | Low-value order ORD-1002 ($28.50) from historical device |
| 2026-11-15 02:41 | Successful login — new device (dev-new-77), US-NJ |
| 2026-11-15 02:58 | Password change from new device (**17 minutes** after login) |
| 2026-11-15 03:05 | Primary shipping address updated (**7 minutes** after password change) |
| 2026-11-15 03:40 | Order ORD-1006 — apparel ($89.00) |
| 2026-11-15 04:15 | Order ORD-1007 — electronics accessory ($124.00) |
| 2026-11-15 05:02 | Order ORD-1008 — apparel ($67.50) |
| 2026-11-17 18:00 | Carrier delivery scan — ORD-1006 |
| 2026-11-18 12:30 | Carrier delivery scan — ORD-1007 |
| 2026-11-20 10:05 | Refund request — “did not receive” on ORD-1006 ($89.00) |
| 2026-11-21 16:40 | Refund request — “item not as described” on ORD-1007 ($124.00) |
| 2026-11-22 09:15 | Additional shipping address change |

Post-login order span (ORD-1006 through ORD-1008): **82 minutes**.  
Prior observed activity in this file shows a login on 1 Nov and a low-value order on 3 Nov as **separate** events. The file does not establish full account dormancy outside these recorded events.

---

## 5. Modus operandi (assessed)

1. Access the existing account using credentials; the source and legitimacy of those credentials are not established.
2. Change the password and shipping address.
3. Place multiple orders using the account’s stored payment capability.
4. Submit refund/return requests after delivery activity, including a claim inconsistent with a carrier delivery scan.

Treated as a candidate linked sequence rather than isolated incidents.

---

## 6. Key indicators

Stronger when observed together:

- First-seen device in the case window on an account with limited recent activity in this file
- Password change within a short window of the new session (17 minutes)
- Shipping address change shortly after the credential change (7 minutes)
- Three orders within 82 minutes after control changes
- Refund requests after delivery scans, including one “did not receive” claim on a delivered order

Confidence breakdown: `docs/03_threat_profile.md`.

---

## 7. Impact

The two refund requests total **$213.00** in **claimed / requested** order value (ORD-1006 + ORD-1007).  
This figure represents requested refunds, **not** confirmed financial loss. Refund approval, payment reversal, recovery, and return-inspection outcomes are not included in the available dataset.

---

## 8. Recommended actions

**Detection / risk**

- Prioritize sequence review: new-device login → password change → address change → elevated order velocity → refund claim
- Elevate cases where refund claims conflict with carrier delivery scans
- Evaluate first-seen device and short-window credential/address changes as supporting risk features

**Investigations / enforcement**

- Preserve full login, device, address, order, delivery, and refund timelines for ACC-78421
- Document claim language against delivery evidence (especially ORD-1006)
- If the same device, IP, or address pattern appears on additional accounts, package for Legal and policy enforcement review

**Collection gaps**

- Credential acquisition method not established
- No multi-account linkage in this file
- No production device-intelligence or payment-risk score fields
- No refund outcome records

---

## 9. Technique and typology notes

ATT&CK-oriented concepts (valid accounts; possible account manipulation) are documented separately from fraud typologies (suspected ATO; possible return/refund abuse). See `docs/04_attack_mapping.md`.

---

## 10. Confidence statement

**Moderate confidence** that the observed sequence is consistent with **suspected** account takeover followed by **possible** refund/return abuse, based on timeline correlation and indicator clustering.

**Low / undetermined confidence** regarding session-operator identity, credential source, and any broader group affiliation.

The case file does not establish account compromise, operator identity, credential source, or realized loss. Higher pattern confidence would require additional internal signals (device graph, payment risk, linked accounts, credential-source evidence, and refund outcomes).

---

*End of report*

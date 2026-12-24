# Intelligence Report (Draft)

**Case ID:** BTIU-CS-2026-001  
**Title:** Synthetic Account Takeover Leading to Return/Refund Abuse  
**Report type:** Fraud modus operandi investigation (portfolio / training)  
**Classification:** Synthetic — not a live case  
**Prepared as:** Practice intelligence product

---

## 1. Executive summary

A synthetic customer account shows a clustered sequence of: new-device login, password change, shipping address change, multiple orders, and subsequent refund/return requests (including a “did not receive” claim after a delivery scan).  

**Assessment (moderate confidence):** The timeline is consistent with account takeover followed by attempted monetization through refund/return abuse. Individual events can be legitimate; the combination and timing support further review and are useful for detection design discussions.

---

## 2. Scope and methodology

- Data: small synthetic event set (`data/synthetic_events.csv`)
- Methods: timeline reconstruction, multi-event correlation, public research on common ATO and refund-abuse indicators, light technique mapping
- Limitations: no live account access, no dark-web collection, no production device/payment graphs

---

## 3. Timeline of observed activity

| Time | Activity |
|------|----------|
| Historical | Prior login and low-value order from historical device/geo |
| Day 0 ~02:41 | New device + new geo login |
| Day 0 ~02:58 | Password change |
| Day 0 ~03:05 | Shipping address change |
| Day 0 ~03:40–05:02 | Three orders placed (stored payment path assumed in scenario) |
| Day +2 to +3 | Carrier delivery scans on at least two orders |
| Day +5 to +6 | Refund requests, including “did not receive” and “item not as described” |
| Day +7 | Additional address change |

---

## 4. Modus operandi (as assessed)

1. Obtain access to an existing account (method not proven in synthetic data).  
2. Change credentials and shipping control.  
3. Place orders using account trust / stored payment.  
4. Attempt value extraction via refund or return claims after delivery activity.  

This is framed as a **linked MO**, not isolated incidents.

---

## 5. Key indicators

**Stronger when seen together:**

- First-seen device/IP on a quiet or low-velocity account  
- Password change within a short window of the new session  
- Shipping address change after credential change  
- Order velocity relative to prior behavior  
- Refund/return claims that conflict with delivery data  

See `docs/03_threat_profile.md` for confidence breakdown (observed vs. assessed vs. hypothesis).

---

## 6. Estimated impact (illustrative)

In the synthetic set, refund-related order value totals **$213.00** across two claims.  
Real impact would depend on refund approval, return inspection outcomes, and whether the same pattern repeats across accounts. No cross-account linking was performed here.

---

## 7. Recommended actions

### For detection / risk partners (illustrative)

- Review sequences: new device login → password change → address change → order velocity → refund claim  
- Elevate cases where refund claims conflict with carrier delivery scans  
- Consider velocity and first-seen device features in existing risk models (conceptual only)

### For investigations / enforcement

- Preserve full login, device, address, order, and refund timelines  
- Document claim language vs. delivery evidence  
- If pattern repeats on linked accounts, package for Legal / policy enforcement review  

### Collection gaps (honest)

- No credential-source evidence (phishing, stuffing, purchase, etc.)  
- No multi-account graph in this exercise  
- No production fraud-score or device-intelligence fields

---

## 8. ATT&CK / technique notes

See `docs/04_attack_mapping.md`. Primary themes: valid account use, account manipulation, and policy-abuse monetization. Mapping is illustrative.

---

## 9. Source and confidence note

All events are synthetic. Public research informed indicator language only. Confidence is moderate for the linked ATO → refund assessment based on timeline correlation; higher confidence would require additional internal signals.

---

*End of draft report*

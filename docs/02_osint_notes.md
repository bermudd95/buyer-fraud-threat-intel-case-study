# 02 — OSINT / Public Research Notes

**Collection scope:** Lawful, publicly available sources only.  
**No dark-web access, no personas, no targeting of live accounts.**

Public research provides **context for indicators**. It does not independently validate the simulated account activity in this case file.

---

## Account Takeover (ATO) — common public indicators

From public industry writing on e-commerce ATO:

- Login from a new device or location after a quiet or low-activity period
- Password reset or password change closely followed by profile changes (email, phone, shipping address)
- Rapid use of stored payment methods or loyalty balances after the new session starts
- Mismatch signals: IP/geo vs. historical pattern, device changes
- Velocity: multiple orders in a short window after the suspicious login

These patterns are stronger when several appear together in a short time window. Alone, none is proof of compromise.

---

## Refund / return abuse — common public indicators

Public reporting on refund and return abuse frequently describes:

- Claims of “did not receive” or “item not as described” shortly after carrier delivery confirmation
- Serial or repeated refund behavior on the same account or linked accounts
- Returns that do not match the original item (wrong item, empty/light package)
- Address changes near the time of order or return activity
- Exploitation of generous or lightly verified refund policies

Refund abuse can be first-party (legitimate account holder) or can follow account takeover. In this case, the sequence is assessed as **consistent with suspected ATO followed by possible refund/return abuse**. Public-source material provides context for the indicators; it does not independently validate the simulated account activity.

---

## How ATO and refund abuse are often linked (public discussion)

Public sources note that once an account is controlled by someone other than the legitimate holder, that party may:

1. Change recovery and shipping details
2. Place orders using stored payment methods or account credit
3. Attempt to extract value through refunds, returns, or loyalty redemption before the legitimate owner notices

Investigation value comes from treating login/control changes and later refund behavior as one candidate modus operandi, not isolated events.

---

## Source register

| Source ID | Publisher | Title | Publication / access note | URL | Relevant finding | Reliability / limitations |
|-----------|-----------|-------|---------------------------|-----|------------------|---------------------------|
| OSINT-01 | Signifyd | What is Account Takeover Fraud: 6 Strategies to Stop ATO | Industry blog; accessed for indicator themes | https://www.signifyd.com/blog/account-takeover-fraud/ | Describes ATO playbook themes: dormant/quiet accounts, password reset followed by orders, shipping address change, stored payment use, velocity | Secondary / vendor. Not primary evidence for this case. |
| OSINT-02 | Ravelin | First-party fraud & friendly fraud: Ecommerce guide | Industry guide | https://www.ravelin.com/blog/first-party-friendly-fraud-in-ecommerce-guide | Describes refund abuse patterns including false non-receipt or damaged-item claims after delivery | Secondary / vendor. Contextual only. |
| OSINT-03 | Merchant Fraud Journal | Refund Fraud: What It Is and How Refunding Services Work | Industry article | https://www.merchantfraudjournal.com/refund-fraud/ | Describes “delivered not received” claims and related refund abuse methods | Secondary / vendor. Contextual only. |
| OSINT-04 | NHIMG / Sift-related coverage | Refund hack economy / refund abuse as digital commerce threat | Industry analysis pieces | https://nhimg.org/articles/refund-hack-economy-is-driving-a-chargeback-surge-in-2025/ ; https://nhimg.org/articles/refund-abuse-is-now-the-top-digital-commerce-fraud-threat/ | Discusses refund/dispute abuse trends and behavioral patterns | Secondary. Trend context, not case evidence. |
| OSINT-05 | Stripe | Analyzing first-party fraud trends: Account, free trial, and refund abuse | Company blog / analysis | https://stripe.com/blog/analyzing-first-party-fraud-trends-account-free-trial-and-refund-abuse | Discusses refund abuse scale and multi-account / policy-abuse themes | Secondary / company research. Contextual only. |

---

## Limitations

- No underground marketplace or encrypted-channel collection
- Sources are secondary industry publications; they are not primary evidence for ACC-78421
- Indicators are generalized from public writing; not tuned to a specific merchant’s production data
- Live cases would also use internal logs, device graphs, payment risk scores, and full case history

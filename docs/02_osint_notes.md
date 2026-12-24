# 02 — OSINT / Public Research Notes

**Collection scope:** Lawful, publicly available sources only (vendor blogs, industry reports, public articles).  
**No dark-web access, no personas, no targeting of live accounts.**

---

## Account Takeover (ATO) — common public indicators

From public industry writing on e-commerce ATO:

- Login from a new device or location after a quiet period (dormant or low-activity account).
- Password reset or password change closely followed by account profile changes (email, phone, shipping address).
- Rapid use of stored payment methods or loyalty balances after the new session starts.
- Mismatch signals: IP/geo vs. historical pattern, device fingerprint changes, time-zone inconsistencies.
- Velocity: multiple orders in a short window after the suspicious login.

These are **commonly reported patterns**, not proof by themselves. They become stronger when several appear together in a short time window.

---

## Refund / return abuse — common public indicators

Public reporting on refund and return abuse frequently describes:

- Claims of “did not receive” or “item not as described” shortly after carrier delivery confirmation.
- Serial or repeated refund behavior on the same account or linked accounts.
- Returns that do not match the original item (wrong item, empty/light package, etc.) — often discovered only after inspection.
- Address changes near the time of order or return activity.
- Exploitation of generous or lightly verified refund policies.

Refund abuse can be first-party (the legitimate account holder) or can follow an account takeover. In the synthetic scenario used here, the sequence is framed as **ATO followed by refund/return activity**, which is a pattern discussed in public fraud literature.

---

## How ATO and refund abuse are often linked (public discussion)

Public sources note that once an attacker controls an account they may:

1. Change recovery and shipping details.
2. Place orders using stored payment methods or account credit.
3. Attempt to extract value through refunds, returns, or loyalty redemption before the legitimate owner notices.

The investigation value is in treating the login/control changes and the later refund behavior as **one modus operandi**, not isolated events.

---

## Sources consulted (examples of public material)

- Industry blog posts and reports discussing ATO signals (new device/login, password change, address change, velocity).
- Public articles on refund abuse, “did not receive” claims, and return fraud patterns.
- High-level descriptions of first-party vs. compromised-account abuse in e-commerce.

(Exact URLs and titles can be expanded in a later revision; this note focuses on the indicator themes used in the case study.)

---

## Limitations of this research

- No underground marketplace or encrypted-channel collection was performed.
- Indicators listed above are generalized from public writing; they are not tuned to any specific merchant’s production data.
- Real investigations would also use internal logs, device graphs, payment risk scores, and case history that are not available in a synthetic exercise.

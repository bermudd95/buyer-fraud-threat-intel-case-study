# 04 — Technique Mapping Notes

**Purpose:** Light mapping of the synthetic ATO + refund sequence to commonly referenced adversary techniques.  
**Level:** Illustrative for an investigator learning structured mapping — not a full ATT&CK navigator export.

---

## Relevant techniques (high level)

| Area | Technique (conceptual) | How it shows up in this case |
|------|------------------------|------------------------------|
| Initial access / credential use | Valid Accounts | New session uses existing account credentials |
| Persistence / account control | Account Manipulation | Password change; shipping address change |
| Impact / monetization | Fraudulent Transactions / Policy Abuse | Orders placed, then refund/return claims |
| Defense evasion (light) | Use of legitimate account & stored payment | Activity can look like a real customer until correlated |

Exact ATT&CK IDs can be refined later (e.g., Valid Accounts, Account Manipulation). For buyer-fraud work, the important part is showing the **chain**: access → control changes → spend → cash-out attempt via refunds.

---

## Notes for detection partners

When mapping this MO for detection conversations, emphasize **sequences** rather than single events:

1. New device/IP login on a previously quiet account  
2. + credential or recovery change within a short window  
3. + shipping address change  
4. + order velocity  
5. + refund/return claims (especially those conflicting with delivery data)

A single password change or a single refund is weak. The clustered pattern is what supports investigation and detection design.

---

## Limitations

- This is not a complete enterprise ATT&CK mapping exercise.
- No malware, phishing kit, or external infrastructure techniques are asserted in the synthetic data.
- Buyer-fraud MOs often sit across identity, payments, and policy-abuse domains; classic ATT&CK coverage is partial and should be supplemented with internal fraud typologies.

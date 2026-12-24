# 04 — Technique Mapping Notes

Mapping of the ATO + refund sequence on ACC-78421 (RIVER-77) to commonly referenced adversary techniques.

---

## Relevant techniques

| Area | Technique (conceptual) | How it appears in this case |
|------|------------------------|-----------------------------|
| Initial access / credential use | Valid Accounts | New session uses existing account credentials |
| Account control | Account Manipulation | Password change; shipping address change |
| Monetization | Fraudulent Transactions / Policy Abuse | Orders placed, then refund/return claims |
| Defense evasion (light) | Use of legitimate account and stored payment | Activity can resemble a real customer until correlated |

For buyer-fraud work, the useful view is the **chain**: access → control changes → spend → cash-out attempt via refunds.

---

## Notes for detection partners

Emphasize sequences rather than single events:

1. New device/IP login on a previously quiet account  
2. Credential or recovery change within a short window  
3. Shipping address change  
4. Order velocity  
5. Refund/return claims (especially those conflicting with delivery data)

A single password change or a single refund is weak. The clustered pattern supports investigation and detection design.

---

## Limitations

- No malware, phishing kit, or external infrastructure techniques are asserted in this case file.
- Buyer-fraud MOs often span identity, payments, and policy-abuse domains; classic ATT&CK coverage is partial and should be paired with internal fraud typologies.

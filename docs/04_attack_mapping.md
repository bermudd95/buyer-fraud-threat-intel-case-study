# 04 — Technique and Typology Mapping

Mapping for the suspected ATO + possible refund/return sequence on ACC-78421 (activity label RIVER-77).

ATT&CK entries describe technology-oriented adversary techniques. Fraud typologies are listed separately and are **not** presented as ATT&CK techniques.

---

## ATT&CK-oriented mappings (qualified)

| Area | Mapping | How it appears in this case |
|------|---------|-----------------------------|
| Valid account use | ATT&CK **T1078 — Valid Accounts** (conceptual) | The suspicious session successfully accesses an existing account using valid credentials. Credential legitimacy/source is not established. |
| Account modification | ATT&CK **T1098 — Account Manipulation** (potentially relevant) | Password change and shipping-address change may be relevant depending on platform mechanism and context. Not asserted as confirmed adversary tooling. |

These are illustrative mappings for discussion with detection partners. They are not a complete ATT&CK Navigator layer.

---

## Fraud typologies (not ATT&CK techniques)

| Typology | How it appears in this case |
|----------|-----------------------------|
| Account takeover (suspected) | New device/session, credential change, and control changes consistent with possible unauthorized account control |
| Return / refund abuse (possible) | Refund requests follow purchases and delivery events, including one claim inconsistent with a delivery scan |
| Use of stored payment capability (operational characteristic) | Orders occur after control changes on an existing account relationship |

---

## Sequence view for detection partners

Emphasize sequences rather than single events:

1. New device/IP login after limited recent activity in the observable window  
2. Credential change within a short window  
3. Shipping address change  
4. Order velocity  
5. Refund/return requests (especially claims conflicting with delivery data)

A single password change or a single refund is weak. The clustered pattern supports investigation and detection design.

---

## Limitations

- No malware, phishing kit, or external infrastructure techniques are asserted in this case file.
- Buyer-fraud activity often spans identity, payments, and policy-abuse domains; ATT&CK coverage is partial and should be paired with internal fraud typologies.
- Do not treat fraud typologies as formal ATT&CK techniques.

# 01 — Synthetic Scenario: ATO followed by Return/Refund Abuse

**Case ID (synthetic):** BTIU-CS-2026-001  
**Classification:** Synthetic training / portfolio case  
**Primary abuse types:** Account Takeover (ATO) → Return / Refund Abuse

---

## Scenario summary

A previously quiet customer account shows a sudden login from a new device and location. Within a short window the account password is changed, the primary shipping address is updated, and several moderate-value orders are placed using a stored payment method. Shortly after delivery confirmation, the account files return/refund requests citing “item not as described” or “did not receive,” including at least one claim that conflicts with carrier delivery data.

The goal of this case study is to practice investigating the sequence as a linked modus operandi (compromise → monetization via refunds/returns), document indicators with confidence levels, and produce practical recommendations for detection and enforcement partners.

---

## Synthetic timeline (high level)

| Time (relative) | Event |
|-----------------|--------|
| T-14 days | Last normal login and low-value order from historical device/location |
| T-0 (Day 0) | Successful login from new device + new IP/geo; password change within 20 minutes |
| T+25 min | Primary shipping address changed to a new address |
| T+1–6 hrs | Three orders placed (apparel / consumer electronics accessories), using stored card |
| T+2–4 days | Carrier scans show delivered for at least two orders |
| T+5–8 days | Refund/return requests opened on multiple orders; one “did not receive” claim despite delivery scan |
| T+9 days | Additional address change attempt / new return label activity |

Exact synthetic event rows live in `data/synthetic_events.csv`.

---

## Why this scenario was chosen

- Combines two abuse types that frequently appear together in buyer-risk discussions: **account takeover** and **refund/return abuse**.
- Creates a clear investigation narrative (access → control changes → spend → cash-out via policy abuse).
- Maps well to skills already used in retail fraud investigations (pattern recognition, multi-source correlation, evidence packaging) while adding structured intelligence-style output.
- Stays within lawful, synthetic data — no live accounts or underground access required.

---

## What this case study is not

- Not a claim of dark-web collection or live threat-actor tracking.
- Not a production detection rule pack.
- Not a full digital-forensics or malware analysis exercise.

It is a structured practice product showing how an investigator can turn a linked ATO + refund sequence into a clear profile, indicators, and recommendations.

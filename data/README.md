# Data notes — synthetic_events.csv

**Case:** BTIU-CS-2026-001  
**Account:** ACC-78421 — Jordan M. Hale *(synthetic identity)*  
**Activity tracking label:** RIVER-77 *(simulated; suspicious session / event cluster)*

## Schema

| Column | Description |
|--------|-------------|
| event_id | Unique event identifier |
| account_id | Customer account |
| timestamp | UTC event time (ISO 8601) |
| event_type | login, password_change, address_change, order, delivery_scan, refund_request |
| order_id | Present for order, delivery_scan, and refund_request rows; empty otherwise |
| device_id | Buyer-session device when applicable; empty for carrier delivery scans |
| ip_address | Session IP when applicable; empty for carrier delivery scans |
| geo | Synthetic geographic label for the session; empty for carrier delivery scans |
| detail | Short event description |
| amount_usd | Order or requested refund amount when applicable |

## Synthetic field notes

- **IP addresses** use reserved documentation ranges (TEST-NET-2 / TEST-NET-3). They are not routable internet addresses.
- **Geographic labels** (US-WA, US-NJ) are scenario attributes. They are not verified geolocation results derived from the IP values.
- **Delivery scans** are carrier-event records. They are not buyer-session telemetry. Device, IP, and geo are left blank on those rows on purpose.
- **Refund rows** record *requests* only. The dataset does not include approval, rejection, settlement, return shipment, or confirmed loss.

## What this file supports

- Timeline reconstruction for one account
- Order-level correlation (order → delivery → refund request) via `order_id`
- Calculation of intervals, order velocity, and delivery/refund discrepancies

## What this file does not establish

- Confirmed account compromise or session-operator identity
- Credential acquisition method
- Cross-account linkage
- Approved refunds or realized financial loss

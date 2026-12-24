#!/usr/bin/env python3
"""
Pattern analysis for BTIU-CS-2026-001 (ACC-78421).

Reads synthetic_events.csv and reports:
- Chronological timeline
- Device / geo observations
- Key time intervals
- Order velocity
- Order-level delivery and refund correlation
- Delivery vs "did not receive" discrepancy
- Requested refund total (not confirmed loss)

Standard library only. Does not determine compromise or approve fraud findings.

Simulation metadata (fixed for this case file):
  account holder display name = Jordan M. Hale (synthetic)
  activity tracking label = RIVER-77 (suspicious session / event cluster)
"""

from __future__ import annotations

import csv
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "synthetic_events.csv"

# Fixed simulation metadata for this case file (not derived from CSV columns)
CASE_ID = "BTIU-CS-2026-001"
ACCOUNT_HOLDER_SYNTHETIC = "Jordan M. Hale"
ACTIVITY_LABEL = "RIVER-77"


def parse_ts(value: str) -> datetime:
    if value.endswith("Z"):
        value = value[:-1] + "+00:00"
    return datetime.fromisoformat(value).astimezone(timezone.utc)


def fmt_delta(seconds: float) -> str:
    seconds = int(seconds)
    if seconds < 60:
        return f"{seconds} seconds"
    minutes, sec = divmod(seconds, 60)
    if minutes < 60:
        return f"{minutes} minutes" if sec == 0 else f"{minutes} minutes {sec} seconds"
    hours, minutes = divmod(minutes, 60)
    if hours < 48:
        return f"{hours} hours {minutes} minutes"
    days, hours = divmod(hours, 24)
    return f"{days} days {hours} hours"


def load_events(path: Path) -> list[dict]:
    with path.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for row in rows:
        row["_ts"] = parse_ts(row["timestamp"])
        amt = (row.get("amount_usd") or "").strip()
        row["_amount"] = float(amt) if amt else None
    rows.sort(key=lambda r: r["_ts"])
    return rows


def first(events: list[dict], event_type: str):
    for e in events:
        if e["event_type"] == event_type:
            return e
    return None


def main() -> None:
    events = load_events(DATA_PATH)
    if not events:
        print("No events found.")
        return

    account = events[0].get("account_id", "unknown")
    print("=" * 60)
    print(f"Case analysis: {CASE_ID}")
    print(f"Account: {account} ({ACCOUNT_HOLDER_SYNTHETIC}, synthetic)")
    print(f"Activity tracking label: {ACTIVITY_LABEL} (session/event cluster)")
    print(f"Events: {len(events)}")
    print("=" * 60)
    print()

    print("Timeline")
    print("-" * 60)
    for e in events:
        oid = e.get("order_id") or ""
        detail = e.get("detail") or ""
        amount = e.get("amount_usd") or ""
        parts = [e["timestamp"], e["event_type"]]
        if oid:
            parts.append(oid)
        if detail:
            parts.append(detail)
        if amount:
            parts.append(f"${amount}")
        print("  " + " | ".join(parts))
    print()

    session_events = [e for e in events if e.get("device_id")]
    devices = sorted({e["device_id"] for e in session_events})
    geos = sorted({e["geo"] for e in session_events if e.get("geo")})
    print("Session observations")
    print("-" * 60)
    print(f"  Devices: {devices}")
    print(f"  Geos (synthetic labels): {geos}")
    print()

    hist_login = None
    new_login = None
    for e in events:
        if e["event_type"] == "login":
            if e.get("device_id") == "dev-hist-01":
                hist_login = e
            elif e.get("device_id") == "dev-new-77":
                new_login = e

    pw = first(events, "password_change")
    addr_changes = [e for e in events if e["event_type"] == "address_change"]
    first_addr = addr_changes[0] if addr_changes else None
    post_login_orders = [
        e for e in events
        if e["event_type"] == "order" and new_login and e["_ts"] >= new_login["_ts"]
    ]

    print("Key intervals (observed)")
    print("-" * 60)
    if hist_login and new_login:
        print(f"  Historical login → new login: {fmt_delta((new_login['_ts'] - hist_login['_ts']).total_seconds())}")
    if new_login and pw:
        print(f"  New login → password change: {fmt_delta((pw['_ts'] - new_login['_ts']).total_seconds())}")
    if pw and first_addr:
        print(f"  Password change → first address change: {fmt_delta((first_addr['_ts'] - pw['_ts']).total_seconds())}")
    if new_login and first_addr:
        print(f"  New login → first address change: {fmt_delta((first_addr['_ts'] - new_login['_ts']).total_seconds())}")
    if first_addr and post_login_orders:
        print(f"  First address change → first post-login order: {fmt_delta((post_login_orders[0]['_ts'] - first_addr['_ts']).total_seconds())}")
    if len(post_login_orders) >= 2:
        span = (post_login_orders[-1]["_ts"] - post_login_orders[0]["_ts"]).total_seconds()
        print(f"  First → last post-login order span: {fmt_delta(span)} ({len(post_login_orders)} orders)")
    print()

    by_order: dict[str, dict[str, list]] = defaultdict(lambda: defaultdict(list))
    for e in events:
        oid = (e.get("order_id") or "").strip()
        if not oid:
            continue
        by_order[oid][e["event_type"]].append(e)

    print("Order-level correlation")
    print("-" * 60)
    refund_total = 0.0
    discrepancy_count = 0
    for oid in sorted(by_order.keys()):
        bucket = by_order[oid]
        order_rows = bucket.get("order", [])
        delivery_rows = bucket.get("delivery_scan", [])
        refund_rows = bucket.get("refund_request", [])
        amount = order_rows[0]["_amount"] if order_rows and order_rows[0]["_amount"] is not None else None
        amount_s = f"${amount:.2f}" if amount is not None else "n/a"
        print(f"  {oid}: order={bool(order_rows)} delivery={bool(delivery_rows)} refund={bool(refund_rows)} amount={amount_s}")
        for r in refund_rows:
            if r["_amount"] is not None:
                refund_total += r["_amount"]
            detail = (r.get("detail") or "").lower()
            if delivery_rows and "did_not_receive" in detail:
                discrepancy_count += 1
                d_ts = delivery_rows[0]["_ts"]
                r_ts = r["_ts"]
                print(f"    Discrepancy: 'did not receive' refund after delivery scan ({fmt_delta((r_ts - d_ts).total_seconds())} later)")
    print()

    print("Requested refund value")
    print("-" * 60)
    print(f"  Total requested on refund_request rows: ${refund_total:.2f}")
    print("  Note: requests only — dataset does not record approval, settlement, or confirmed loss.")
    print()

    print("Sequence indicators (observed)")
    print("-" * 60)
    if new_login:
        print(f"  First-seen device in case window: {new_login.get('device_id')}")
    if new_login and pw:
        print(f"  Password change: {fmt_delta((pw['_ts'] - new_login['_ts']).total_seconds())} after new login")
    if pw and first_addr:
        print(f"  Address change: {fmt_delta((first_addr['_ts'] - pw['_ts']).total_seconds())} after password change")
    if post_login_orders:
        print(f"  Post-login orders: {len(post_login_orders)}")
    print(f"  Delivery/refund order links: {sum(1 for oid, b in by_order.items() if b.get('delivery_scan') and b.get('refund_request'))}")
    print(f"  Did-not-receive after delivery: {discrepancy_count}")
    print()
    print("These indicators support further investigation. They do not by themselves establish")
    print("account compromise, operator identity, credential source, or realized financial loss.")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
Pattern analysis for BTIU-CS-2026-001 (ATO + refund abuse).

Reads the case event CSV and prints a timeline summary plus basic sequence flags.
Standard library only.
"""

from __future__ import annotations

import csv
from collections import Counter
from pathlib import Path

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "synthetic_events.csv"


def load_events(path: Path) -> list[dict]:
    with path.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main() -> None:
    events = load_events(DATA_PATH)
    if not events:
        print("No events found.")
        return

    account = events[0].get("account_id", "unknown")
    print(f"Account: {account} (Jordan M. Hale)")
    print(f"Threat label: RIVER-77")
    print(f"Total events: {len(events)}")
    print()

    type_counts = Counter(e["event_type"] for e in events)
    print("Event type counts:")
    for event_type, count in sorted(type_counts.items()):
        print(f"  {event_type}: {count}")
    print()

    print("Timeline (chronological):")
    for e in events:
        detail = e.get("detail") or ""
        amount = e.get("amount_usd") or ""
        extra = f" | {detail}" if detail else ""
        if amount:
            extra += f" | ${amount}"
        print(f"  {e['timestamp']}  {e['event_type']}{extra}")
    print()

    devices = {e["device_id"] for e in events if e.get("device_id")}
    geos = {e["geo"] for e in events if e.get("geo")}
    print("Observations:")
    print(f"  Distinct devices: {len(devices)} -> {sorted(devices)}")
    print(f"  Distinct geos: {len(geos)} -> {sorted(geos)}")

    has_password_change = any(e["event_type"] == "password_change" for e in events)
    has_address_change = any(e["event_type"] == "address_change" for e in events)
    has_refund = any(e["event_type"] == "refund_request" for e in events)
    has_delivery = any(e["event_type"] == "delivery_scan" for e in events)

    print(f"  Password change present: {has_password_change}")
    print(f"  Address change present: {has_address_change}")
    print(f"  Delivery scan present: {has_delivery}")
    print(f"  Refund request present: {has_refund}")

    if has_password_change and has_address_change and has_refund:
        print()
        print("Flag: password change + address change + refund activity in the same account window.")
        print("Combination is consistent with a possible ATO -> refund abuse sequence (RIVER-77).")


if __name__ == "__main__":
    main()

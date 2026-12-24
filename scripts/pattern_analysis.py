#!/usr/bin/env python3
"""
Simple pattern analysis for the synthetic ATO + refund abuse case study.

Intentional scope:
- Standard library only
- Read a small CSV of synthetic events
- Print a short timeline summary and basic flags
- Not a production detection system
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
    print(f"Account: {account}")
    print(f"Total events: {len(events)}")
    print()

    # Event type counts
    type_counts = Counter(e["event_type"] for e in events)
    print("Event type counts:")
    for event_type, count in sorted(type_counts.items()):
        print(f"  {event_type}: {count}")
    print()

    # Simple timeline
    print("Timeline (chronological):")
    for e in events:
        detail = e.get("detail") or ""
        amount = e.get("amount_usd") or ""
        extra = f" | {detail}" if detail else ""
        if amount:
            extra += f" | ${amount}"
        print(f"  {e['timestamp']}  {e['event_type']}{extra}")
    print()

    # Basic flags an investigator might notice
    devices = {e["device_id"] for e in events if e.get("device_id")}
    geos = {e["geo"] for e in events if e.get("geo")}
    print("Quick observations:")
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
        print("Flag: password change + address change + refund activity appear in the same account window.")
        print("This combination is worth reviewing as a possible ATO -> refund abuse sequence.")


if __name__ == "__main__":
    main()

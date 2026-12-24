"""Onboard triage reference demo.

Plain Python, no external packages, no network calls.
Every reading, priority, and power value below is invented for illustration.
This processes no real satellite data and sends no transmission.
"""


KNOWN_PRIORITIES = ["critical", "routine", "bulk"]
POWER_BUDGET = 40

SAMPLE_READINGS = [
    {"id": "reading 1", "priority": "critical", "power": 10},
    {"id": "reading 2", "priority": "critical", "power": 15},
    {"id": "reading 3", "priority": "routine", "power": 10},
    {"id": "reading 4", "priority": "routine", "power": 20},
    {"id": "reading 5", "priority": "bulk", "power": 5},
    {"id": "reading 6", "priority": "bulk", "power": 5},
    {"id": "reading 7", "priority": "routine", "power": 10},
    {"id": "reading 7", "priority": "routine", "power": 10},
    {"id": "", "priority": "critical", "power": 5},
    {"id": "reading 9", "priority": "urgent", "power": 5},
    {"id": "reading 10", "priority": "", "power": 5},
]


def triage(readings, power_budget):
    accepted = []
    rejections = []
    seen_ids = set()

    for item in readings:
        item_id = item.get("id", "")
        if not item_id:
            rejections.append("missing identifier")
            continue
        if item_id in seen_ids:
            rejections.append("duplicate item")
            continue
        priority = item.get("priority", "")
        if not priority:
            rejections.append("missing priority")
            continue
        if priority not in KNOWN_PRIORITIES:
            rejections.append("unknown priority")
            continue
        seen_ids.add(item_id)
        accepted.append(item)

    rank = {name: index for index, name in enumerate(KNOWN_PRIORITIES)}
    ordered = sorted(accepted, key=lambda entry: rank[entry["priority"]])

    onboard = []
    queued = []
    power_used = 0
    for item in ordered:
        if item["priority"] == "bulk":
            queued.append(item["id"])
            continue
        if power_used + item["power"] <= power_budget:
            onboard.append(item["id"])
            power_used += item["power"]
        else:
            queued.append(item["id"])

    return {
        "received": len(readings),
        "accepted": len(accepted),
        "rejections": sorted(rejections),
        "onboard": onboard,
        "queued": sorted(queued),
        "power_used": power_used,
        "power_budget": power_budget,
        "transmissions_sent": 0,
    }


def main():
    result = triage(SAMPLE_READINGS, POWER_BUDGET)

    print("Onboard triage reference demo")
    print("All sample readings, priorities, and power values are invented.")
    print(f"Readings received: {result['received']}")
    print(f"Readings accepted: {result['accepted']}")
    print(f"Rejection reasons: {', '.join(result['rejections'])}")
    print(f"Processed onboard: {', '.join(result['onboard'])}")
    print(f"Queued for later handling: {', '.join(result['queued'])}")
    print(f"Power used: {result['power_used']} of {result['power_budget']}")
    print(f"Transmissions sent: {result['transmissions_sent']}")

    assert result["received"] == 11
    assert result["accepted"] == 7
    assert result["rejections"] == [
        "duplicate item",
        "missing identifier",
        "missing priority",
        "unknown priority",
    ]
    assert result["onboard"] == ["reading 1", "reading 2", "reading 3"]
    assert result["queued"] == ["reading 4", "reading 5", "reading 6", "reading 7"]
    assert result["power_used"] == 35
    assert result["transmissions_sent"] == 0

    print("All checks passed.")


if __name__ == "__main__":
    main()

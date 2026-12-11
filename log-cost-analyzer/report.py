from collections import Counter


def summarize_logs(entries):
    summary = {}
    for entry in entries:
        svc = entry["service"]
        lvl = entry["level"]
        summary.setdefault(svc, {"ERROR": 0, "WARNING": 0})
        if lvl in ("ERROR", "WARNING"):
            summary[svc][lvl] += 1
    return [
        {"Service": svc, "ERROR": counts["ERROR"], "WARNING": counts["WARNING"]}
        for svc, counts in summary.items()
    ]


def summarize_billing(rows):
    teams = {}
    for row in rows:
        team = row["team"]
        teams.setdefault(team, {"cost": 0.0, "budget": 0.0})
        teams[team]["cost"] += row["cost"]
        teams[team]["budget"] += row["budget"]
    return [
        {
            "Team": team,
            "Total cost": f"{vals['cost']:.2f}",
            "Total budget": f"{vals['budget']:.2f}",
            "Over budget?": "Yes" if vals["cost"] > vals["budget"] else "No",
        }
        for team, vals in teams.items()
    ]


def peak_log_minute(entries):
    if not entries:
        return None
    counts = Counter(e["time"][:5] for e in entries)
    return counts.most_common(1)[0]

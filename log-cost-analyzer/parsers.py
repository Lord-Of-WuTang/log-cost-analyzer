import csv


def parse_log(filepath):
    entries = []
    skipped = 0
    with open(filepath, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                date, time, level, service, message = line.split(" ", 4)
                entries.append({
                    "date": date,
                    "time": time,
                    "level": level,
                    "service": service,
                    "message": message,
                })
            except ValueError:
                skipped += 1
    return entries, skipped


def parse_billing(filepath):
    rows = []
    with open(filepath, "r", encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            row["cost"] = float(row["cost"])
            row["budget"] = float(row["budget"])
            rows.append(row)
    return rows

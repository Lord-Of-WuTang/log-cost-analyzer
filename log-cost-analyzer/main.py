import csv
import json
import sys
from tabulate import tabulate
from parsers import parse_log, parse_billing
from report import summarize_logs, summarize_billing


def main():
    if len(sys.argv) < 3:
        print("Usage: python main.py <app.log> <billing.csv>")
        sys.exit(1)

    log_path, billing_path = sys.argv[1], sys.argv[2]

    try:
        entries, skipped = parse_log(log_path)
        billing_rows = parse_billing(billing_path)
    except FileNotFoundError as e:
        print(f"Error: {e.filename} not found.")
        sys.exit(1)

    service_summary = summarize_logs(entries)
    team_summary = summarize_billing(billing_rows)

    print(tabulate(service_summary, headers="keys", tablefmt="github"))
    print()
    print(tabulate(team_summary, headers="keys", tablefmt="github"))
    print(f"\nMalformed log lines skipped: {skipped}")

    with open("report.json", "w", encoding="utf-8") as f:
        json.dump(
            {
                "services": service_summary,
                "teams": team_summary,
                "malformed_lines_skipped": skipped,
            },
            f,
            indent=2,
        )

    with open("report.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Team", "Total cost", "Total budget", "Over budget?"])
        for row in team_summary:
            writer.writerow([row["Team"], row["Total cost"], row["Total budget"], row["Over budget?"]])


if __name__ == "__main__":
    main()

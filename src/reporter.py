from datetime import datetime
import csv

def generate_report(events, alerts):

    filename = "reports/security_report.csv"

    with open(filename, "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([
            "Timestamp",
            "Event Type",
            "Username",
            "IP Address"
        ])

        timestamp = datetime.now().isoformat(
            timespec="seconds"
        )

        for event in events:
            writer.writerow([
                timestamp,
                event["type"],
                event["username"],
                event["ip"]
            ])

    print(f"\n[+] Report saved: {filename}")

    print("\n[+] Security Alerts:")

    for alert in alerts:
        print(
            alert["severity"],
            alert["ip"],
            alert["attempts"]
        )


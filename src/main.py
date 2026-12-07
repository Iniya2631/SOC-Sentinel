from reporter import generate_report
from log_parser import parse_logs
from detector import detect_suspicious_ips

print("=" * 45)
print("       SOC SENTINEL - LOG ANALYZER")
print("=" * 45)

log_file = "logs/sample_auth.log"

events = parse_logs(log_file)

print("\n[+] Total Events:", len(events))

print("\n[+] Authentication Events")

for event in events:
    print(
        event["type"],
        "| User:", event["username"],
        "| IP:", event["ip"]
    )

alerts = detect_suspicious_ips(events)

print("\n[!] SECURITY ALERTS")

if alerts:
    for alert in alerts:
        print(
            "[", alert["severity"], "]",
            "IP:", alert["ip"],
            "| Failed Attempts:", alert["attempts"]
        )
else:
    print("No suspicious activity detected.")

print("\nAnalysis completed.")
generate_report(events, alerts)

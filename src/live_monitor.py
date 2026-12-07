import subprocess
import json
import re
from collections import Counter
from datetime import datetime

failed_counts = Counter()
alerted_ips = set()

print("=" * 50)
print("       SOC SENTINEL - LIVE MONITOR")
print("=" * 50)
print("[+] Monitoring system authentication events...")
print("[+] Press CTRL+C to stop\n")

patterns = {
    "FAILED_LOGIN": re.compile(
        r"Failed password for (?:invalid user )?(\S+) from ([\d.]+)"
    ),
    "INVALID_USER": re.compile(
        r"Invalid user (\S+) from ([\d.]+)"
    ),
    "SUCCESSFUL_LOGIN": re.compile(
        r"Accepted (?:password|publickey) for (\S+) from ([\d.]+)"
    )
}

try:
    process = subprocess.Popen(
        ["journalctl", "-f", "-n", "0", "-o", "json"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )

    for line in process.stdout:
        try:
            record = json.loads(line)
            message = record.get("MESSAGE", "")

            event = None

            for event_type, pattern in patterns.items():
                match = pattern.search(message)

                if match:
                    event = {
                        "type": event_type,
                        "username": match.group(1),
                        "ip": match.group(2)
                    }
                    break

            if event is None:
                continue

            timestamp = record.get("__REALTIME_TIMESTAMP")

            if timestamp:
                event_time = datetime.fromtimestamp(
                    int(timestamp) / 1_000_000
                )
                time_text = event_time.strftime("%Y-%m-%d %H:%M:%S")
            else:
                time_text = "Unknown"

            print(
                f"[{time_text}] {event['type']} | "
                f"User: {event['username']} | IP: {event['ip']}",
                flush=True
            )

            if event["type"] == "FAILED_LOGIN":
                ip = event["ip"]
                failed_counts[ip] += 1

                if failed_counts[ip] >= 3 and ip not in alerted_ips:
                    alerted_ips.add(ip)

                    print(
                        f"\n[HIGH ALERT] {ip} has "
                        f"{failed_counts[ip]} failed attempts!\n",
                        flush=True
                    )

        except json.JSONDecodeError:
            continue

except KeyboardInterrupt:
    print("\n[+] Monitoring stopped.")

finally:
    if "process" in locals():
        process.terminate()
        process.wait()

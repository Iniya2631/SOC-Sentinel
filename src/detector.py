from collections import Counter

def detect_suspicious_ips(events, threshold=3):

    failed_events = [
        event for event in events
        if event["type"] == "FAILED_LOGIN"
    ]

    ip_counts = Counter(
        event["ip"] for event in failed_events
    )

    alerts = []

    for ip, count in ip_counts.items():

        if count >= threshold:
            alerts.append({
                "ip": ip,
                "attempts": count,
                "severity": "HIGH"
            })

    return alerts

# SOC Sentinel 🛡️

**Python-based Linux Log Analyzer for Security Operations Center (SOC) Monitoring**

SOC Sentinel is a Python-based cybersecurity tool designed to analyze Linux authentication logs, detect failed login attempts, identify suspicious IP addresses, and generate security alerts.

## Features

- Linux authentication log analysis
- Failed login detection
- Invalid user detection
- Suspicious IP identification
- Real-time journal monitoring
- CSV security reports
- Threshold-based alert generation

## Technologies

- Python 3
- Kali Linux
- Linux systemd-journald
- Regular Expressions
- Git and GitHub

## Project Structure

```text
SOC-Sentinel/
├── logs/
├── reports/
├── src/
│   ├── main.py
│   ├── log_parser.py
│   ├── detector.py
│   ├── reporter.py
│   └── live_monitor.py
├── README.md
└── .gitignore
```

## Installation

```bash
git clone https://github.com/Iniya2631/SOC-Sentinel.git
cd SOC-Sentinel

python3 -m venv venv
source venv/bin/activate
```

## Usage

Run the sample log analyzer:

```bash
python3 src/main.py
```

Start live journal monitoring:

```bash
sudo python3 src/live_monitor.py
```

## Detection Logic

The current prototype generates a HIGH alert when an IP address produces three or more failed login attempts.

## Project Status

**Version 1.2 – Prototype**

- Log parsing completed
- Failed login detection completed
- IP-based detection completed
- CSV report generation completed
- Live journal monitoring prototype completed

## Future Enhancements

- Time-window-based detection
- Real-time CSV alert storage
- Threat intelligence integration
- Interactive SOC dashboard
- Multi-Linux server monitoring

## Disclaimer

For educational purposes and authorized security monitoring only. Sample authentication events are simulated test data.

## Author

**Iniya K**


import re

def parse_logs(file_path):

    events = []

    with open(file_path, "r") as file:

        for line in file:

            failed = re.search(
                r"Failed password for (?:invalid user )?(\S+) from ([\d.]+)",
                line
            )

            invalid = re.search(
                r"Invalid user (\S+) from ([\d.]+)",
                line
            )

            accepted = re.search(
                r"Accepted (?:password|publickey) for (\S+) from ([\d.]+)",
                line
            )

            if failed:
                events.append({
                    "type": "FAILED_LOGIN",
                    "username": failed.group(1),
                    "ip": failed.group(2)
                })

            elif invalid:
                events.append({
                    "type": "INVALID_USER",
                    "username": invalid.group(1),
                    "ip": invalid.group(2)
                })

            elif accepted:
                events.append({
                    "type": "SUCCESSFUL_LOGIN",
                    "username": accepted.group(1),
                    "ip": accepted.group(2)
                })

    return events

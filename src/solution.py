import os
import json
import re

log_path = "logs"
summary = {
    "total_entries": 0,
    "warnings": 0,
    "errors": 0,
    "critical": 0,
    "failed_logins": 0
}

for file in os.listdir(log_path):
    if file.endswith(".log"):
        with open(os.path.join(log_path, file)) as f:
            for line in f:
                summary["total_entries"] += 1

                if "WARNING" in line:
                    summary["warnings"] += 1
                if "ERROR" in line:
                    summary["errors"] += 1
                if "CRITICAL" in line:
                    summary["critical"] += 1
                if re.search(r"Failed password", line):
                    summary["failed_logins"] += 1

print(json.dumps(summary))

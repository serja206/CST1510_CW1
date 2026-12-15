"""
RECORD CHECK  -  my version
===========================

Name  :  Yousef
Lane  :  Cyber
Date  :  15/10/2026

Run it:   python template.py
"""

# =================================================================== FUNCTIONS

def check_record(value, limit):
    """Return the successful logins, percent failed and status."""
    difference = limit - value
    percent = value / limit * 100
    if percent >= 100:
        status = "OVER LIMIT"
    elif percent >= 90:
        status = "WARNING"
    else:
        status = "OK"
    return difference, percent, status


def print_report(label, value, limit, difference, percent, status):
    """Print the report for one IP."""
    print()
    print("=" * 34)
    print(f"  RECORD CHECK  -  {label}")
    print("=" * 34)
    print(f"  Failed      : {value}")
    print(f"  Attempts    : {limit}")
    print(f"  Succeeded   : {difference}")
    print(f"  Failed %    : {percent:.2f} %")
    print(f"  Status      : {status}")
    print("=" * 34)


# ====================================================================== STORE
records = [
    {"label": "10.0.0.5", "value": 12.0, "limit": 400.0},
    {"label": "192.168.1.20", "value": 95.0, "limit": 100.0},
    {"label": "172.16.0.8", "value": 250.0, "limit": 250.0},
]


# =============================================================== PROCESS + OUTPUT
for record in records:
    difference, percent, status = check_record(record["value"], record["limit"])
    print_report(record["label"], record["value"], record["limit"], difference, percent, status)

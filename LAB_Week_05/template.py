"""
RECORD CHECK  -  my version
===========================

Name  :  Yousef
Lane  :  Cyber
Date  :  22/10/2026

Run it:   python template.py
"""

# ====================================================================== CLASS

class Record:
    def __init__(self, label, value, limit):
        """Store the IP, failed logins and total attempts."""
        self.label = label
        self.value = value
        self.limit = limit


# ==================================================================== RECORDS
r1 = Record("10.0.0.5", 12.0, 400.0)
r2 = Record("192.168.1.20", 95.0, 100.0)
records = [r1, r2]


# ==================================================================== OUTPUT
for record in records:
    print()
    print("=" * 34)
    print(f"  RECORD CHECK  -  {record.label}")
    print("=" * 34)
    print(f"  Failed      : {record.value}")
    print(f"  Attempts    : {record.limit}")
    print("=" * 34)

# checking r1 and r2 are separate
r1.value = 0.0
print()
print("r1 failed:", r1.value, "  r2 failed:", r2.value)

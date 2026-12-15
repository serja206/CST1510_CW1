"""
RECORD CHECK  -  my version
===========================

Name  :  Yousef
Lane  :  Cyber
Date  :  08/10/2026

Run it:   python template.py
"""

# =================================================================== FUNCTIONS

def status_of(percent):
    """Return OVER LIMIT, WARNING or OK for a percentage."""
    if percent >= 100:
        return "OVER LIMIT"
    elif percent >= 90:
        return "WARNING"
    else:
        return "OK"


# ==================================================================== INPUT
source_ip = input("Source IP: ")
failed_logins = float(input("Failed logins: "))
total_attempts = float(input("Total attempts: "))


# ================================================================== PROCESS
difference = total_attempts - failed_logins
percent = failed_logins / total_attempts * 100
status = status_of(percent)


# =================================================================== OUTPUT
print()
print("=" * 34)
print(f"  RECORD CHECK  -  {source_ip}")
print("=" * 34)
print(f"  Failed      : {failed_logins}")
print(f"  Attempts    : {total_attempts}")
print(f"  Status      : {status}")
print("=" * 34)

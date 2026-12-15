"""
RECORD CHECK  -  my version
===========================

Name  :  Yousef
Lane  :  Cyber
Date  :  01/10/2026

Run it:   python template.py
"""

# ==================================================================== INPUT
source_ip = input("Source IP: ")
failed_logins = float(input("Failed logins: "))
total_attempts = float(input("Total attempts: "))


# ================================================================== PROCESS
# if every attempt failed (or more) its over the limit
if failed_logins >= total_attempts:
    status = "OVER LIMIT"
else:
    status = "OK"


# =================================================================== OUTPUT
print()
print("=" * 34)
print(f"  RECORD CHECK  -  {source_ip}")
print("=" * 34)
print(f"  Failed      : {failed_logins}")
print(f"  Attempts    : {total_attempts}")
print(f"  Status      : {status}")
print("=" * 34)

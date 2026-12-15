"""
RECORD CHECK  -  my version
===========================

Name  :  Yousef
Lane  :  Cyber
Date  :  24/09/2026

Run it:   python template.py
"""

# ==================================================================== INPUT
# input() gives back text so the numbers need float()
source_ip = input("Source IP: ")
failed_logins = float(input("Failed logins: "))
total_attempts = float(input("Total attempts: "))


# =================================================================== OUTPUT
print()
print("=" * 34)
print(f"  RECORD CHECK  -  {source_ip}")
print("=" * 34)
print(f"  Failed      : {failed_logins}")
print(f"  Attempts    : {total_attempts}")
print("=" * 34)

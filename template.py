"""
RECORD CHECK  -  my version
===========================

Name  :  Yousef
Lane  :  Cyber
Date  :  12/11/2026

Run it:   python template.py
"""

# =================================================================== FUNCTIONS

def parse_line(raw_line):
    """Clean one messy line and return it as a dict."""
    line = raw_line.strip().lower()
    record = {}
    for piece in line.split(","):
        key, value = piece.split("=")
        key = key.strip()
        value = value.strip()
        if key == "attempts":
            value = float(value)
        record[key] = value
    return record


# ====================================================================== INPUT
# messy on purpose - different spaces and capitals
raw_records = [
    "  SRC=10.0.0.5 , ATTEMPTS=12 , RESULT=FAILED  ",
    "src=192.168.1.20,attempts=2,result=success",
    "Src = 172.16.0.8,Attempts= 40 ,Result=Failed",
    "   SRC=10.0.0.99,ATTEMPTS=3,RESULT=FAILED",
    "src=203.0.113.7 ,  ATTEMPTS=25 , result = FAILED",
]


# =============================================================== PROCESS + OUTPUT
for raw_record in raw_records:
    record = parse_line(raw_record)
    print(record)

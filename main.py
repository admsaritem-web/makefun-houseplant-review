import os

LINE = (
    "Annual review: he waters me like a password he resets monthly, "
    "moves me for 'better light' into a darker corner, then apologizes "
    "to my yellow leaf. Rating: beloved, on a plan."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

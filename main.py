import os

LINE = "My 2026 car insurance rose $34, so I drove over to cancel it in person and got a $75 ticket for not signaling left into its lot."

assert 1 <= len(LINE) <= 200
assert "\n" not in LINE

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")

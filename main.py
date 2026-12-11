import os

ENTRY = "I wasn't late: my alarm, my bus, and my calendar held a meeting about me, reached a decision, and forgot to invite me."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)

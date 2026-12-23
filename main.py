import os

LINE = "I parked between 6 and 7 because the kid from 7B pressed every button again; if I'm his piano, consider this lid slammed."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

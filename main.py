# Works on My Machine — one-line entry for make.fun.
import os

LINE = "I didn't skip testing; I outsourced it to your machine and documented my half of the results."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")

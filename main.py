import os

REVIEW = "Five stars for snacks, one star for life choices: she stays up editing fictional men while the real king waits by an empty bowl."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as fh:
    fh.write(REVIEW + "\n")

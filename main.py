import os

# Wi-Fi excuse entry: writes one excuse line to entry.txt.

ENTRY = "I dropped you because your dad's TV, your sister's tablet, and 14 mystery devices all asked at once, and I chose family peace."

assert 1 <= len(ENTRY) <= 200, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w") as f:
    f.write(ENTRY)

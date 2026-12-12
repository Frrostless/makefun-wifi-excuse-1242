import os

# Wi-Fi excuse entry: writes one excuse line to entry.txt.

ENTRY = "I am from 2016, I have one blinking eye left, and you asked me to carry a 4K wedding."

assert 1 <= len(ENTRY) <= 200, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w") as f:
    f.write(ENTRY)

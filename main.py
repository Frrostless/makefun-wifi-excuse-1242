import os

# Wi-Fi excuse entry: writes one excuse line to entry.txt.

ENTRY = "The password still has your ex's birthday in it; every login felt like a reunion I never agreed to attend."

assert 1 <= len(ENTRY) <= 200, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w") as f:
    f.write(ENTRY)

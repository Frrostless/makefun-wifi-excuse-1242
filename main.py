import os

# Wi-Fi excuse entry: writes one excuse line to entry.txt.

ENTRY = 'Your laptop said "just one more tab," then brought 47 friends, so I left the group chat.'

assert 1 <= len(ENTRY) <= 200, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w") as f:
    f.write(ENTRY)

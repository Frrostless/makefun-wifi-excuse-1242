import os

# Wi-Fi excuse entry: writes one excuse line to entry.txt.

ENTRY = "Sorry, the microwave was telling the same story louder, and on my channel, whoever screams at 2.4 gigahertz wins."

assert 1 <= len(ENTRY) <= 200, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w") as f:
    f.write(ENTRY)

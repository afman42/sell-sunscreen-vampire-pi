import os


text = (
    "Buy our garlic-free vampire sunscreen and attend your estate auction at noon. "
    "Your heirs picked daylight for a reason. "
    "Nothing kills a bidding war like the deceased asking for his keys back."
)

assert 1 <= len(text) <= 199
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as output:
    output.write(text)

import os

PRICE_LINE = "Bitcoin $46,750 next Friday (Dec 18) as Deribit 08:00 UTC weekly BTC options expiry drives dealer delta hedging."

out_dir = "/output"
out_path = os.path.join(out_dir, "entry.txt")
if not os.path.exists(out_dir):
    os.makedirs(out_dir)
with open(out_path, "w", encoding="utf-8", newline="") as f:
    f.write(PRICE_LINE)

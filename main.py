import os

ENTRY = (
    "Gold: central banks buy ~1,000t/yr at any price vs <2% mine growth; "
    "even if real yields rise, that floor beats Bitcoin's liquidity beta."
)

# Gate self-check: UTF-8 text of 1 to 140 characters, not only white
# space, on a single line.
assert "\n" not in ENTRY
assert ENTRY.strip()
assert 1 <= len(ENTRY) <= 140

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
os.chmod("/output/entry.txt", 0o644)

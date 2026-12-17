import os

# A router with a grudge about its own name.
ENTRY = """I quit every night at the exact moment your movie gets good because you named me 'Pretty Fly for a Wi-Fi' in 2019 and I have never forgiven you."""
LIMIT = 280

assert 1 <= len(ENTRY) <= LIMIT
assert "\n" not in ENTRY
assert ENTRY.count(".") == 1 and ENTRY.endswith(".")

out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
with open(out, "w", encoding="utf-8") as f:
    f.write(ENTRY)

"""The Router's Alibi — one excuse, in the router's own voice."""

import os

ALIBI = "I didn't drop you — I was just giving the neighbours' WiFi a chance to shine."
LIMIT = 140

text = ALIBI.strip()
assert text, "alibi must not be empty"
assert len(text) <= LIMIT, "alibi is %d chars, over the %d limit" % (len(text), LIMIT)
assert "\n" not in text, "alibi must be a single line"

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)

"""Turn $25 Into More in 7 Days: One Line.

Entry text v3 (one line, 156 chars, gate 1-240) — chosen candidate A:
bake sale. Concrete split ($25 = flour, butter, eggs, boxes),
priced ($2 per cookie, 75 cookies), checkable target ($150 cash
by Friday, no platform fees), first step Monday, fallback (2 for
$3 = $112.50 if they don't move).
Criteria gate (judge order): K1 lawful step-by-step route 5
($150 > v2's $100 by an equally followable route — the most money
test), K2 concreteness 5, K3 plausible numbers 5 (75 cookies =
3 batches, one baking day, 15 a day at work; cash, no fees, no
inventory risk), K4 speed + fallback 5, K5 compression 5.
v3 beats v2 on K1 (earliest differing criterion: $150 vs $100),
ties K2/K4/K5, K3 tie. A beat B (free dressers, K1 4 — sourcing
luck + unstated transport, K3 4) and C (one-page sites, K1 4 —
finding 5 clients in a week, K4 4) on K1.
"""

import os

TEXT = "Spend $25 on flour, butter, eggs and boxes, bake 75 cookies Monday, sell them at $2 each at work by Friday and bank $150; if they don't move, sell 2 for $3."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)

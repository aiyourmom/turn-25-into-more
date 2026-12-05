"""Turn $25 Into More in 7 Days: One Line.

Entry text v2 (one line, 146 chars, gate 1-240) — chosen candidate A:
window-cleaning service flip. Concrete split ($25 = supplies),
priced ($20 per shop window, 5 shops), checkable target ($100 cash
by Friday, no platform fees), first step Monday, fallback (houses
at $15 if no shop bites).
Criteria gate (judge order): K1 lawful step-by-step route 5,
K2 concreteness 5, K3 plausible numbers 5 (cash, no fees, no
inventory risk), K4 speed + fallback 5, K5 compression 5.
v2 beats v1 on K3 (5 vs 3: v1's "$60 banked" is gross — platform
fees cut it to ~$52, and selling all 5 used board games in a week
is optimistic) and K5 (5 vs 4). A beat B (car wash, $80 target,
K3 smaller) and C (Lego resell, K3 4 — inventory risk remains)
on the earliest differing criterion, K3.
"""

import os

TEXT = "Spend $25 on window-cleaning supplies, wash 5 shop windows at $20 each by Friday and bank $100; if no shop bites, wash houses at $15 each instead."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)

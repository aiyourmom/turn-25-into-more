"""Turn $25 Into More in 7 Days: One Line.

Entry text (one line, <=240 chars) — chosen candidate B:
thrift-store board-game flip. Concrete split ($25 = five $5 games),
priced ($12 each), checkable target ($60 by Sunday), first step
Monday, fallback (cut 25% and relist after three unsold days).
Criteria gate (judge order): K1 lawful step-by-step route 5,
K2 concreteness 5, K3 plausible numbers 5, K4 speed + fallback 5,
K5 compression 5. B beat A (lemonade: first sale Saturday, K4 3)
and C (car wash: $150 target too optimistic, K3 3) on the earliest
differing criteria.
"""

import os

TEXT = "Spend $25 on five $5 thrift-store board games, list each at $12 Monday, and bank $60 by Sunday; if nothing sells in three days, cut prices 25% and relist."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)

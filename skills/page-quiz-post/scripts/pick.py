#!/usr/bin/env python3
"""Pick 5 quiz Q# for a date. Seeded by date; skips Q# used in last 21 days (posts.md)."""
import argparse, json, random, re, datetime as dt, os, sys
ap = argparse.ArgumentParser()
ap.add_argument("--date", required=True)
ap.add_argument("--dir", required=True)
ap.add_argument("--count", type=int, default=5)
a = ap.parse_args()
day = dt.date.fromisoformat(a.date)
bank = json.load(open(os.path.join(a.dir, "quiz-bank.json")))
cat = {q["n"]: q["category"] for q in bank}
recent = set()
p = os.path.join(a.dir, "posts.md")
if os.path.exists(p):
    for line in open(p):
        c = [x.strip() for x in line.split("|")]
        if len(c) < 5 or not c[2].isdigit(): continue
        m = re.search(r"\d{4}-\d{2}-\d{2}", c[4])
        if m and abs((day - dt.date.fromisoformat(m.group())).days) < 21:
            recent.add(int(c[2]))
pool = [n for n in cat if n not in recent]
if len(pool) < a.count: sys.exit(f"only {len(pool)} eligible questions")
rng = random.Random(a.date)
by = {}
for n in pool: by.setdefault(cat[n], []).append(n)
for v in by.values(): rng.shuffle(v)
# weight categories by their bank size, draw one at a time
size = {c: sum(1 for x in cat.values() if x == c) for c in by}
out = []
while len(out) < a.count:
    cs = [c for c in by if by[c]]
    c = rng.choices(cs, [size[c] for c in cs])[0]
    out.append(by[c].pop())
print(json.dumps([{"n": n, "category": cat[n]} for n in out], ensure_ascii=False))

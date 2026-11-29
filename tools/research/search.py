#!/usr/bin/env python3
"""Search the page index. Terms are normalized; use | for spelling variants, quotes for phrases.
Usage: python3 search.py 'يوسف باشا|يوسف القرمانلي' 'قنصل' [--db research.db] [--ctx 300] [--limit 20]
Each hit prints: [doc title] p.<PDF page index> (method) + raw context. PDF page index != printed page number: verify the printed number in the raw text/header."""
import argparse, pathlib, sqlite3, sys, re
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from arnorm import norm

ap = argparse.ArgumentParser(); ap.add_argument('terms', nargs='+'); ap.add_argument('--db', default='research.db')
ap.add_argument('--ctx', type=int, default=300); ap.add_argument('--limit', type=int, default=20)
a = ap.parse_args()
groups = [[norm(v).strip() for v in t.split('|') if v.strip()] for t in a.terms]
q = ' AND '.join('(' + ' OR '.join('"' + v.replace('"','') + '"' for v in g) + ')' for g in groups)
c = sqlite3.connect(a.db)
rows = c.execute("SELECT d.title, d.source_id, p.page, p.method, p.text, p.raw FROM pages p JOIN docs d ON d.id=p.doc_id WHERE p.text MATCH ? ORDER BY rank LIMIT ?", (q, a.limit)).fetchall()
print(f"query: {q}\nhits: {len(rows)}")
for title, sid, page, method, ntext, raw in rows:
    first = groups[0]
    pos = min([ntext.find(v) for v in first if ntext.find(v) >= 0] or [0])
    # map position roughly onto raw text by ratio (raw keeps diacritics/line breaks)
    r = int(pos * len(raw) / max(len(ntext), 1))
    snip = re.sub(r'\s+', ' ', raw[max(0, r - a.ctx): r + a.ctx])
    print(f"\n--- [{title}] PDF p.{page} ({method}){' drive:'+sid if sid else ''}\n{snip}")

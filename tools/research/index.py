#!/usr/bin/env python3
"""Index PDFs/TXT into SQLite FTS5, one row per page. OCR (tesseract ara+eng) for pages with no usable text layer.
Usage: python3 index.py <file-or-dir>... [--db research.db] [--ocr auto|force|off] [--title "..."] [--source-id DRIVE_ID]"""
import argparse, pathlib, sqlite3, sys, io
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from arnorm import norm, arabic_ratio, looks_reversed

def db_open(p):
    c = sqlite3.connect(p)
    c.executescript("""
    CREATE TABLE IF NOT EXISTS docs(id INTEGER PRIMARY KEY, path TEXT UNIQUE, title TEXT, source_id TEXT, pages INT);
    CREATE VIRTUAL TABLE IF NOT EXISTS pages USING fts5(doc_id UNINDEXED, page UNINDEXED, method UNINDEXED, raw UNINDEXED, text, tokenize='unicode61 remove_diacritics 2');""")
    return c

def page_text(pg, ocr):
    raw = pg.get_text("text") or ''
    usable = len(raw.strip()) > 40 and not looks_reversed(raw) and (arabic_ratio(raw) > 0.3 or raw.isascii())
    # PDFs from Arabic e-book sites often have broken (presentation-form / reversed) text layers
    if ocr == 'off' or (ocr == 'auto' and usable):
        return raw, 'text'
    import pytesseract
    from PIL import Image
    pix = pg.get_pixmap(dpi=300)
    img = Image.open(io.BytesIO(pix.tobytes("png")))
    return pytesseract.image_to_string(img, lang='ara+eng'), 'ocr'

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('paths', nargs='+'); ap.add_argument('--db', default='research.db')
    ap.add_argument('--ocr', default='auto', choices=['auto','force','off']); ap.add_argument('--title'); ap.add_argument('--source-id')
    a = ap.parse_args(); c = db_open(a.db)
    files = [f for p in a.paths for f in (pathlib.Path(p).rglob('*') if pathlib.Path(p).is_dir() else [pathlib.Path(p)]) if f.suffix.lower() in ('.pdf','.txt','.md')]
    for f in files:
        c.execute("DELETE FROM pages WHERE doc_id IN (SELECT id FROM docs WHERE path=?)", (str(f),))
        c.execute("DELETE FROM docs WHERE path=?", (str(f),))
        cur = c.execute("INSERT INTO docs(path,title,source_id,pages) VALUES(?,?,?,0)", (str(f), a.title or f.stem, a.source_id))
        did, n, ocrn = cur.lastrowid, 0, 0
        if f.suffix.lower() == '.pdf':
            import pymupdf
            d = pymupdf.open(f)
            for i, pg in enumerate(d, 1):
                t, m = page_text(pg, a.ocr); ocrn += m == 'ocr'
                c.execute("INSERT INTO pages VALUES(?,?,?,?,?)", (did, i, m, t, norm(t))); n = i
        else:
            for i, chunk in enumerate(f.read_text(errors='ignore').split('\f'), 1):
                c.execute("INSERT INTO pages VALUES(?,?,?,?,?)", (did, i, 'text', chunk, norm(chunk))); n = i
        c.execute("UPDATE docs SET pages=? WHERE id=?", (n, did)); c.commit()
        print(f"indexed {f.name}: {n} pages ({ocrn} OCR)")
main()

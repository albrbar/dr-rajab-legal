#!/usr/bin/env python3
"""Render one PDF page to PNG for visual verification (numbers, dates, names that OCR may garble).
Usage: python3 page_image.py book.pdf 23 [--out page.png] [--dpi 150] [--crop top|bottom]"""
import argparse, pymupdf
ap = argparse.ArgumentParser(); ap.add_argument('pdf'); ap.add_argument('page', type=int)
ap.add_argument('--out'); ap.add_argument('--dpi', type=int, default=150); ap.add_argument('--crop', choices=['top','bottom'])
a = ap.parse_args(); pg = pymupdf.open(a.pdf)[a.page - 1]; r = pg.rect
clip = {'top': pymupdf.Rect(r.x0, r.y0, r.x1, r.y1/2), 'bottom': pymupdf.Rect(r.x0, r.y1/2, r.x1, r.y1)}.get(a.crop)
out = a.out or f"{a.pdf.rsplit('.',1)[0]}-p{a.page}.png"
pg.get_pixmap(dpi=a.dpi, clip=clip).save(out); print(out)

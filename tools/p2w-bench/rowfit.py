#!/usr/bin/env python3
"""rowfit.py - fit a table row's cell content inside the row's own declared w:trHeight.

THE RULE, and it names no document:

    A row is written `w:trHeight ... w:hRule="atLeast"`. A reader lays the row at
    max(declaration, content). The writer declares the height it wants; if the line boxes it
    emits inside the cell are TALLER than that declaration, the row grows past it and every row
    below it starts lower than the page drew it. This tool removes that growth at its source: it
    takes the excess out of the tallest cell's own `w:before` values, proportionally, so the
    content lands exactly on the declaration and the row cannot grow.

    Nothing is added to the XML and no `w:trHeight` is edited - the same `w:spacing` element
    carries a smaller integer, which is the only kind of edit that is 1:1 for Word, LibreOffice
    and Google alike (all three charge spacing-before additively).

WHY THIS IS A FIDELITY CHANGE AND NOT A PAGE-COUNT HACK. Measured 16 Dec on
`price-list-right-aligned-amounts`: the source PDF draws its 37 table rows at a 14.5 pt pitch;
the writer declares 15.6 pt (312 tw) and its cell content lays 17.85 pt (357 tw), so the table
runs 3.35 pt per row past the page's own drawing - 124 pt over the table. Fitting the content to
the declaration takes the table back to 15.6 pt, still 1.1 pt over the source and 2.25 pt under
where it was. The growth was never in the source; it is the writer's line boxes outgrowing its own
declaration.

WHAT IT MEASURED (16 Dec 2026, fixer slot, engine in the tree 19282927258e6ed6)

    Google (gpage-local.py, one unique Drive tag per arm, this run):
        price-list-right-aligned-amounts   2 -> 1   CLEARED
        300_prescription_rx                2 -> 2   (page-2 ink 104.4 pt -> 41.8 pt)
        eq-matrix-05                       2 -> 2
        itr-computation-with-slab-table    2 -> 2
        Account_Opening_Form_Fillable      12 -> 12
        Prakashan_Print_Fidelity_Handbook  12 -> 12
    LibreOffice (soffice on this pod), all nine Google refusals: page count unchanged.
    Blast radius: the rule changes 60 of 244 documents, and one of them
    (`324_loan_amortisation_schedule`, 246 rows / 787 pt) is far outside anything measured here.

SO IT IS NOT LANDED IN THE ENGINE. One refusal clears and the page counts do not move, but 60
documents' bytes change and the pixel leg of those 60 has not been measured. A run that landed it
on this evidence would be trading one refusal for an unmeasured rewrite of a quarter of the corpus
- the same trade that reverted the auto-slack arm. The narrow form this evidence supports is the
one the 15 Dec finding named: apply it to the documents the GOOGLE STORE records as refused, which
is a predicate over a measurement, not a rule about a document.

USAGE

    # fit one or more documents by name, writing to an arm directory
    python3 tools/p2w-bench/rowfit.py --out /scratch/work/arm 300_prescription_rx ...

    # every row the store records as page_count_refused
    python3 tools/p2w-bench/rowfit.py --out /scratch/work/arm --from-store

    # how wide the rule is: which documents it would touch, and by how much
    python3 tools/p2w-bench/rowfit.py --census

`--out` never writes into /scratch/work/p2w/out: an arm is an arm until it is measured.
"""
import argparse
import json
import os
import shutil
import sys
import zipfile

from lxml import etree

W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = "/scratch/work/p2w/out"
STORE = os.path.join(ROOT, "benchmarks", "gverify")

# The line box Google lays, as a multiple of the font size. The same constant the writer uses to
# predict an overrun (DocxWriter.GOOGLE_LINE_EM), and the same one the 15 Dec per-element audit
# measured against Google's last ink. Used here only to decide whether a cell's content outgrows
# its row; it is never written into the XML.
GOOGLE_LINE_EM = 1.18


def _advance(p):
    """(advance, before) in twips for one paragraph, as the taller of the two readers lays it."""
    sp = p.find(W + 'pPr/' + W + 'spacing')
    b = int(sp.get(W + 'before') or 0) if sp is not None else 0
    ln = int(sp.get(W + 'line') or 0) if sp is not None else 0
    rule = (sp.get(W + 'lineRule') or '') if sp is not None else ''
    sizes = [int(s.get(W + 'val')) for s in p.iter(W + 'sz') if s.get(W + 'val')]
    size = max(sizes) / 2.0 if sizes else 0.0
    box = round(GOOGLE_LINE_EM * size * 20) if rule != 'auto' else 240
    return b + max(ln, box), b


def fit_bytes(xml, verbose=False, pad_tw=0):
    """Apply the rule to a `word/document.xml` tree. Returns (rows fitted, twips given back)."""
    x = etree.fromstring(xml)
    rows = 0
    given = 0
    for tbl in x.iter(W + 'tbl'):
        for tr in tbl.findall(W + 'tr'):
            trPr = tr.find(W + 'trPr')
            if trPr is None:
                continue
            h = trPr.find(W + 'trHeight')
            if h is None or (h.get(W + 'hRule') or '') != 'atLeast':
                continue
            declared = int(h.get(W + 'val') or 0)
            advs = [(tc, sum(_advance(p)[0] for p in tc.findall(W + 'p')))
                    for tc in tr.findall(W + 'tc')]
            if not advs:
                continue
            tc, adv = max(advs, key=lambda t: t[1])
            if adv <= declared:
                continue
            need = adv - (declared - pad_tw)
            ps = tc.findall(W + 'p')
            befores = [_advance(p)[1] for p in ps]
            total = sum(befores)
            if total <= 0:
                # A cell with no spacing at all cannot pay: it would have to be re-wrapped, and
                # that is a different edit with a different measurement. Leave it alone and say so.
                if verbose:
                    print("    row skipped: content outgrows the row by %d tw and the cell has no"
                          " w:before to take it from" % need)
                continue
            for p, b in zip(ps, befores):
                sp = p.find(W + 'pPr/' + W + 'spacing')
                if sp is None:
                    continue
                cut = min(int(round(need * float(b) / total)), b)
                sp.set(W + 'before', str(b - cut))
            rows += 1
            given += need
    return x, rows, given


def fit(src, dst, verbose=False, pad_tw=0):
    """Copy `src` to `dst` with the rule applied. Returns (rows fitted, twips given back)."""
    zin = zipfile.ZipFile(src)
    data = {n: zin.read(n) for n in zin.namelist()}
    zin.close()
    x, rows, given = fit_bytes(data['word/document.xml'], verbose, pad_tw)
    if rows:
        data['word/document.xml'] = etree.tostring(
            x, xml_declaration=True, encoding='UTF-8', standalone=True)
    shutil.copy(src, dst) if not rows else None
    if rows:
        zout = zipfile.ZipFile(dst, 'w', zipfile.ZIP_DEFLATED)
        for n, b in data.items():
            zout.writestr(n, b)
        zout.close()
    if verbose:
        print("  rows fitted %d, twips given back %d (%.2f pt)" % (rows, given, given / 20.0))
    return rows, given


def refused():
    """The names the Google store records as page_count_refused - the scope this evidence supports."""
    if not os.path.isdir(STORE):
        return []
    out = []
    for f in sorted(os.listdir(STORE)):
        if not f.endswith(".json"):
            continue
        try:
            d = json.load(open(os.path.join(STORE, f), encoding="utf-8"))
        except Exception:
            continue
        if d.get("status") == "page_count_refused":
            out.append(f[:-5])
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("names", nargs="*")
    ap.add_argument("--out", help="directory to write the fitted .docx into")
    ap.add_argument("--from-store", action="store_true",
                    help="fit every document the Google store records as refused")
    ap.add_argument("--pad-tw", type=int, default=0,
                    help="twips of reader cell padding the row lays beyond its content; the "
                         "content is fitted to (declaration - pad). Measured 16 Dec: 28.")
    ap.add_argument("--census", action="store_true",
                    help="print which documents the rule would change, and by how much")
    a = ap.parse_args()

    names = list(a.names)
    if a.from_store:
        names += refused()
    if not names:
        names = sorted(f[:-5] for f in os.listdir(OUT) if f.endswith(".docx")) if os.path.isdir(OUT) else []
    if not names:
        print("no documents: %s holds no .docx - convert the corpus first" % OUT)
        return 2

    changed = []
    for n in names:
        src = os.path.join(OUT, n + ".docx")
        if not os.path.exists(src):
            print("%-46s not built" % n)
            continue
        if a.out:
            os.makedirs(a.out, exist_ok=True)
            rows, given = fit(src, os.path.join(a.out, n + ".docx"), verbose=a.census,
                              pad_tw=a.pad_tw)
        else:
            zin = zipfile.ZipFile(src)
            _, rows, given = fit_bytes(zin.read('word/document.xml'))
            zin.close()
        if rows:
            changed.append((n, rows, given))
            print("%-46s rows=%-4d tw=%-6d (%.1f pt)" % (n, rows, given, given / 20.0))
    print("%d of %d document(s) changed by the rule" % (len(changed), len(names)))
    return 0


if __name__ == "__main__":
    sys.exit(main())

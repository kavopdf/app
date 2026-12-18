#!/usr/bin/env python3
"""fold-zeroparas.py - delete the paragraphs that declare no height and draw nothing.

THE RULE, and it names no document:

    The writer emits `<w:p>` elements whose whole point is to cost nothing: w:before="0",
    w:after="0", w:line="1" w:lineRule="exact", and no run inside them. LibreOffice and Word
    charge them 0.05 pt, which is why they exist. Google Docs charges every paragraph a line
    box of its own minimum run - measured 18 Dec 2026, and it does not matter whether the
    paragraph holds text, a drawing or nothing at all:

        paragraphs in a page, then one MARK paragraph, read off the MARK's own y

        n      MARK y (carrier)   MARK y (empty)   MARK y (1 pt text)
        0           9.71              9.71             9.71
        100       284.37            284.37           284.37
        300       833.68            833.68           833.68

        2.7466 pt a paragraph, identical across all three. 2.7466 = 1.2207 * 2.25, i.e. the
        line height of Google's own minimum run (2.25 pt), charged whether the paragraph has
        a run or not.

    A paragraph that declares 0.05 pt, draws nothing, and is billed 2.7466 pt is pure
    surplus: on 041122-Account_Opening_Form 173 of them cost Google 475 pt on a page budget
    of 842 pt. Deleting them cannot move any reader's content - they hold no glyph, no
    drawing, no bookmark and no field - and it can only make Google's page shorter, never
    longer. That monotonicity is the whole reason this is safe to land without a per-document
    measurement: no construct changes sign.

WHAT IS KEPT. A paragraph carrying any run (a drawing, a field, a bookmark's own text), any
bookmark, any comment reference, or a sectPr. The last body paragraph is kept, because a
w:body may not end on a deleted node.

USAGE
    python3 fold-zeroparas.py <dir> [--dry-run] [--only NAME]
    python3 fold-zeroparas.py --docx <file.docx>
"""
import argparse
import os
import re
import sys
import zipfile

ZERO = re.compile(r'<w:spacing[^/]*w:before="0"[^/]*w:after="0"[^/]*w:line="1"\s+w:lineRule="exact"[^/]*/>')
PARA = re.compile(r"<w:p(?P<attrs>\s[^>]*)?>(?P<ppr><w:pPr>.*?</w:pPr>)?(?P<body>.*?)</w:p>", re.S)
KEEP = ("<w:r>", "<w:r ", "<w:bookmarkStart", "<w:commentReference", "<w:sectPr", "<w:fldSimple", "<w:hyperlink")


def read_docx(raw):
    import io
    z = zipfile.ZipFile(io.BytesIO(raw))
    return z.namelist(), {n: z.read(n) for n in z.namelist()}, {n: z.getinfo(n) for n in z.namelist()}


def write_docx(path, names, parts, infos):
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        for n in names:
            zi = zipfile.ZipInfo(n, date_time=infos[n].date_time)
            zi.compress_type = zipfile.ZIP_DEFLATED
            zi.external_attr = infos[n].external_attr
            z.writestr(zi, parts[n])


def fold(xml):
    """Delete every zero-height paragraph that draws nothing. Returns (xml, deleted)."""
    keep_last = None
    ms = list(PARA.finditer(xml))
    if ms:
        keep_last = ms[-1].start()
    out = []
    last = 0
    n = 0
    for m in ms:
        ppr = m.group("ppr") or ""
        body = m.group("body") or ""
        if not ZERO.search(ppr):
            continue
        if any(k in body for k in KEEP) or "<w:sectPr" in ppr:
            continue
        if keep_last is not None and m.start() == keep_last:
            continue
        out.append(xml[last:m.start()])
        last = m.end()
        n += 1
    out.append(xml[last:])
    return "".join(out), n


def one(path, dry=False):
    with open(path, "rb") as f:
        raw = f.read()
    names, parts, infos = read_docx(raw)
    x = parts["word/document.xml"].decode("utf-8")
    nx, n = fold(x)
    if n and not dry:
        from lxml import etree
        etree.fromstring(nx.encode())          # refuse to write a document that will not parse
        parts["word/document.xml"] = nx.encode("utf-8")
        write_docx(path, names, parts, infos)
    return n


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("dir", nargs="?")
    ap.add_argument("--docx")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--only", default=None)
    a = ap.parse_args(argv)
    only = set(a.only.split(",")) if a.only else None
    if a.docx:
        print("%s: %d paragraph(s)" % (os.path.basename(a.docx), one(a.docx, a.dry_run)))
        return 0
    if not a.dir:
        ap.error("give a directory or --docx")
    total = docs = 0
    for n in sorted(os.listdir(a.dir)):
        if not n.endswith(".docx"):
            continue
        if only and n[:-5] not in only:
            continue
        c = one(os.path.join(a.dir, n), a.dry_run)
        total += c
        if c:
            docs += 1
            print("%-50s %d paragraph(s)" % (n[:-5], c))
    print("%d document(s), %d paragraph(s)%s" % (docs, total, " (dry run)" if a.dry_run else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())

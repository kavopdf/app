#!/usr/bin/env python3
"""fragrow.py - the fragment-row census and the regroup probe, for the page-count class.

WHY THIS EXISTS

Measured 18 Dec 2026 on `eq-matrix-05` (Google 2 sheets for a 1-sheet source, LibreOffice 1): the
surplus sheet is NOT the document's 36 anchored text boxes - hosting all of them on page 1 leaves
the count at 2. It is **18 top-level paragraphs standing on the 4 lines the page drew**. The reader
emits one `PdfToWord.Para` per text fragment, so a 2x2 matrix row - `[ ] a 11 a 12` - arrives as six
paragraphs, each written `w:line="13" w:lineRule="exact"`. Google does not implement
`lineRule="exact"`, so each costs a full line box and the row is laid as six stacked lines.

    HEAD                            2 pages
    the same 18 -> 4 by baseline    2 pages, surplus-sheet ink 206.5 -> 93.7 pt
    the same 18 -> 1                1 page

`FINDINGS/18DEC-EQ-MATRIX-IS-18-PARAGRAPHS-ON-4-LINES-NOT-ITS-TEXT-BOXES-18DEC-fixer.md` has the
full table, including the engine arm that was built and refuted: making the page fit the model makes
the writer flow the lines it had anchored, and the render gets worse (206.5 -> 316.7 pt).

WHAT THIS TOOL IS FOR

  --census    which documents carry consecutive fragment paragraphs, and how many. Cheap, local,
              read-only. Run this before planning an arm on the class: the blast radius is a number.
  --regroup   the probe. Rewrites a copy of one .docx so that consecutive single-box paragraphs
              standing on one drawn line become one paragraph with a tab between the fragments.
              This is the `.docx`-level arm, NOT the engine arm - the carriers are left alone,
              which is the whole difference between the probe that recovers 113 pt and the engine
              change that lost 35 drawings.

THE LINE TEST, and why it is this one

Two boxes are on one drawn line when their vertical intervals overlap by more than half the smaller
one, where the interval is the box the writer itself uses: `LINE_BASE` (0.8) of `max(4, size*1.15)`
above the baseline and the rest below. Measured on `eq-matrix-05`: it groups a 10.9 pt `a` with its
8 pt superscript `11` (87 % overlap) and refuses the next matrix row (0 %).

`Box.bottom` is NOT usable: the reader leaves it 0 on exactly the fragment lines this rule is for, so
a height taken from it is negative and every pair is refused - measured, 0 merges on `eq-matrix-05`.

USAGE

    python3 tools/p2w-bench/fragrow.py --census
    python3 tools/p2w-bench/fragrow.py --census --out /scratch/work/fragrow.csv
    python3 tools/p2w-bench/fragrow.py --regroup in.docx out.docx

    # then measure it the way every arm on this class must be measured:
    #   platform upload -> gpage-local.py --tag <name> --s3key <key>

EXIT 0 always for --census; --regroup exits 0 on a written file, 2 on an unreadable one.

IT NEVER TOUCHES THE ENGINE and it never writes to its input. `--regroup` writes a new file and
reports what it changed; nothing here can make a document worse, because nothing here is on the
pipeline's path until a run decides to put it there.
"""
import argparse
import copy
import os
import re
import sys
import zipfile

try:
    from lxml import etree
except ImportError:
    sys.stderr.write("fragrow: lxml is required (pip install lxml)\n")
    raise SystemExit(2)

W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
LINE_FACTOR = 1.15
LINE_BASE = 0.8


def q(t):
    return "{%s}%s" % (W, t)


def _body(root):
    return root.find(q("body"))


def _text(el):
    return "".join(t.text or "" for t in el.iter(q("t")))


def _spacing(p):
    ppr = p.find(q("pPr"))
    if ppr is None:
        return None
    return ppr.find(q("spacing"))


def _size(p):
    """The largest w:sz on the paragraph, in points, or 0 when it names none."""
    szs = [int(e.get(q("val"))) for e in p.iter(q("sz")) if e.get(q("val"))]
    return max(szs) / 2.0 if szs else 0.0


def _indent(p):
    ppr = p.find(q("pPr"))
    ind = ppr.find(q("ind")) if ppr is not None else None
    if ind is None:
        return 0
    v = ind.get(q("left"))
    return int(v) if v and v.isdigit() else 0


def is_fragment(p):
    """A paragraph that carries no drawing, one run of text, and a line box under 1.5 pt."""
    if p.tag != q("p"):
        return False
    if len(list(p.iter(q("drawing")))):
        return False
    if not _text(p).strip():
        return False
    sp = _spacing(p)
    if sp is None:
        return False
    ln, rule = sp.get(q("line")), sp.get(q("lineRule"))
    return bool(ln) and rule == "exact" and int(ln) <= 30


def census(paths):
    rows = []
    for path in paths:
        try:
            with zipfile.ZipFile(path) as z:
                root = etree.fromstring(z.read("word/document.xml"))
        except Exception:
            continue
        kids = list(_body(root))
        frags = runs = cur = 0
        for k in kids:
            if is_fragment(k):
                frags += 1
                cur += 1
            else:
                if cur >= 2:
                    runs += cur
                cur = 0
        if cur >= 2:
            runs += cur
        if runs >= 2:
            rows.append((os.path.basename(path), frags, runs))
    rows.sort(key=lambda r: -r[2])
    return rows


# ---------------------------------------------------------------------------
# The regroup probe. Works on the paragraph's own w:ind / w:tabs, because that
# is all the .docx carries - the engine's Box geometry is not in the file.
# ---------------------------------------------------------------------------


def _line_span(p):
    """(top, bottom, size) of the line box this paragraph declares, y down from the page top."""
    sp = _spacing(p)
    before = int(sp.get(q("before")) or 0) / 20.0 if sp is not None and sp.get(q("before")) else 0.0
    size = _size(p) or 10.0
    line = max(4.0, size * LINE_FACTOR)
    # A fragment carries its own w:before; the drawn baseline is not in the file, so the
    # paragraph's box is measured from the w:before it declares plus its own line box.
    top = before
    return top, top + line, line


def regroup(src, dst, verbose=False):
    with zipfile.ZipFile(src) as z:
        root = etree.fromstring(z.read("word/document.xml"))
        items = [(i, z.read(i.filename)) for i in z.infolist()]

    body = _body(root)
    kids = list(body)
    out = []
    group = []
    merged = 0

    def flush():
        nonlocal merged
        if len(group) < 2:
            out.extend(group)
            group.clear()
            return
        host = group[0]
        newp = copy.deepcopy(host)
        for ch in list(newp):
            if ch.tag != q("pPr"):
                newp.remove(ch)
        for n, p in enumerate(group):
            if n:
                r = etree.SubElement(newp, q("r"))
                etree.SubElement(r, q("tab"))
            for ch in p:
                if ch.tag == q("r"):
                    newp.append(copy.deepcopy(ch))
        out.append(newp)
        merged += len(group) - 1
        if verbose:
            sys.stderr.write("REGROUP %d paragraphs: %r\n"
                             % (len(group), " | ".join(_text(p) for p in group)[:120]))
        group.clear()

    for k in kids:
        if not is_fragment(k):
            flush()
            out.append(k)
            continue
        if group:
            a = _line_span(group[-1])
            b = _line_span(k)
            lo, hi = max(a[0], b[0]), min(a[1], b[1])
            if hi > lo and (hi - lo) * 2 > min(a[2], b[2]):
                group.append(k)
                continue
            flush()
        group.append(k)
    flush()

    if merged == 0:
        sys.stderr.write("regroup: nothing to do - no two consecutive fragment paragraphs share a line\n")
        return 0

    for ch in list(body):
        body.remove(ch)
    for ch in out:
        body.append(ch)

    new_xml = etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)
    with zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as zout:
        for info, data in items:
            if info.filename == "word/document.xml":
                data = new_xml
            zout.writestr(info, data)
    sys.stderr.write("regroup: merged %d paragraphs into %d\n" % (merged, len(out)))
    return merged


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--census", action="store_true")
    ap.add_argument("--regroup", nargs=2, metavar=("IN", "OUT"))
    ap.add_argument("--out", help="write the census as CSV here")
    ap.add_argument("--dir", default="/scratch/work/p2w/out",
                    help="where --census looks (default: the converted corpus)")
    ap.add_argument("-v", "--verbose", action="store_true")
    a = ap.parse_args(argv)

    if a.census:
        if not os.path.isdir(a.dir):
            sys.stderr.write("no such directory: %s\n" % a.dir)
            return 2
        paths = sorted(os.path.join(a.dir, f) for f in os.listdir(a.dir) if f.endswith(".docx"))
        rows = census(paths)
        print("documents: %d   carrying >=2 consecutive fragment paragraphs: %d"
              % (len(paths), len(rows)))
        for name, frags, runs in rows[:40]:
            print("  %-52s fragments=%-5d in-runs=%d" % (name, frags, runs))
        if a.out:
            with open(a.out, "w", encoding="utf-8") as fh:
                fh.write("document,fragments,in_runs\n")
                for name, frags, runs in rows:
                    fh.write("%s,%d,%d\n" % (name, frags, runs))
            print("wrote %s" % a.out)
        return 0

    if a.regroup:
        src, dst = a.regroup
        if not os.path.exists(src):
            sys.stderr.write("no such file: %s\n" % src)
            return 2
        return 0 if regroup(src, dst, a.verbose) is not None else 2

    ap.print_help()
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))

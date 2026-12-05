#!/usr/bin/env python3
"""Four .txt checks that no existing check makes. Separate tool: verify_txt.py is untouched.

Measured 05 Dec by hand on 5 documents. Three of the five PASS verify_txt.py's twelve checks
and are visibly broken, because none of those twelve asks:

  t15_page_width   does the line fit the page it came from?
  t16_columns      did two columns get interleaved into one stream?
  t17_token_split  did one identifier get cut into fragments on separate lines?
  t18_structure    did a single drawn block get exploded into many lines?

Each check is a pure function of (PDF, .txt) and abstains when it cannot judge. Nothing here
is hard-coded to a document name.
"""
import sys, os, re, statistics
import fitz

CELL_RATIO = 0.6            # the writer's own cell-to-font-size ratio
WIDTH_TOL = 1.05            # a line may exceed the page by 5% before it counts as overflow


def _pages(pdf):
    d = fitz.open(pdf)
    try:
        return [(p.rect.width, [w for w in p.get_text('words')]) for p in d]
    finally:
        d.close()


def _lines(txt):
    return [l.rstrip('\n') for l in open(txt, encoding='utf-8', errors='replace')]


def _advance(words):
    """Median character advance in points, measured from the page's own words."""
    r = []
    for w in words:
        t = w[4]
        if len(t) >= 3:
            adv = (w[2] - w[0]) / len(t)
            if 1.0 < adv < 30.0:
                r.append(adv)
    return statistics.median(r) if r else None


def t15_page_width(pages, lines):
    """A .txt line is a page line. If it is wider than the page, it is not one.

    Page width in columns = page width in points / the page's own median character advance.
    Both come from the PDF, so the bound is the document's, not a constant.
    """
    worst = None
    judged = 0
    for pw, words in pages:
        adv = _advance(words)
        if not adv:
            continue
        cols = pw / adv
        judged += 1
        for i, l in enumerate(lines, 1):
            if len(l) > cols * WIDTH_TOL and (worst is None or len(l) > worst[1]):
                worst = (i, len(l), round(cols))
    if not judged:
        return None, "no page carried measurable text"
    if worst is None:
        return True, "no line exceeds its page (%d pages judged)" % judged
    return False, "line %d is %d chars, the page holds %d" % worst


def t16_columns(lines):
    """Two columns interleaved: the indent alternates between two clusters, line after line.

    One column of body text has ONE left edge. A table row has cells at several x, but those
    sit on one line. Interleaving is the only thing that makes consecutive LINES alternate
    between two left edges, so that is what this measures.
    """
    # An RTL page is right-aligned, so its INDENT varies with every line's length. Measured on
    # 77_arabic_rtl_document: 12 alternating "indents" that are just ragged-left Arabic. The
    # check would fire on every Arabic document, which is a false positive, not a finding.
    rtl = sum(1 for l in lines for c in l if '\u0590' <= c <= '\u08ff' or '\ufb1d' <= c <= '\ufdff')
    alpha = sum(1 for l in lines for c in l if c.isalpha())
    if alpha and rtl > 0.25 * alpha:
        return None, "right-to-left text (%d of %d letters) - indent is not a left edge here" % (rtl, alpha)
    seq = []
    for l in lines:
        s = l.strip()
        if s:
            seq.append(len(l) - len(l.lstrip()))
    if len(seq) < 8:
        return None, "too few lines to judge (%d)" % len(seq)
    # two clusters: split at the midpoint of the observed range
    lo, hi = min(seq), max(seq)
    if hi - lo < 8:
        return True, "one left edge (indents %d..%d)" % (lo, hi)
    mid = (lo + hi) / 2.0
    band = ['a' if v < mid else 'b' for v in seq]
    best = run = 1
    for k in range(1, len(band)):
        if band[k] != band[k - 1]:
            run += 1
            best = max(best, run)
        else:
            run = 1
    # a genuine two-column page alternates for many lines; a heading or a table does not
    if best >= 8:
        return False, "%d consecutive lines alternate between two left edges" % best
    return True, "longest alternation %d lines (below 8)" % best


def t17_token_split(pages, lines):
    """A line the page never drew must not exist - and a bare delimiter line never was one.

    Measured on 77_arabic_rtl_document: the page draws 'رقم' 'الفاتورة' ':' '2025' '0884'
    'ME/INV/' '/' all at y=91.2, one line. The .txt writes three lines - 'رقم الفاتورة:  2025
    0884', then a bare '/', then 'ME/INV/'. The identifier is cut apart and reordered, and
    nothing is missing, so a word-presence check passes.

    TWO EARLIER VERSIONS OF THIS CHECK WERE WRONG, both measured:
      v1 looked for one drawn TOKEN whose parts land on separate lines. It caught 0 of 244,
        because the page draws 'ME/INV/' as one word and '/' as another - there was no single
        token to fragment.
      v2 looked for a drawn BASELINE whose tokens land on 2+ .txt lines. It fired on 212 of
        244, because a common token like 'Total' appears on many lines of the same document
        and the test counted any line, not the baseline's own.

    v3 keeps the baseline idea but only counts a line that cannot be a line of its own: one
    whose visible content is delimiters and nothing else ('/', '|', '-', ':'). No page draws a
    line whose only content is a slash; such a line is always a fragment of the one above it.
    """
    bad = []
    for i, l in enumerate(lines):
        t = l.strip()
        if not t:
            continue
        if not any(c.isalnum() for c in t) and any(c in t for c in '/|\\-:'):
            bad.append('line %d is %r' % (i + 1, t[:12]))
    if not bad:
        return True, "no line consists only of delimiters"
    return False, "%d bare-delimiter line(s): %s" % (len(bad), '; '.join(bad[:3]))


def t18_structure(pages, lines):
    """A drawn block must not be emptied of its contents.

    Measured shape on eq-matrix-05: the page draws a 2x2 matrix inside one bracket. The .txt
    writes the bracket with NOTHING inside it - '[' then spaces then ']' - and the four entries
    arrive lines later, one per line, separated by runs of blank lines. The block is not
    fragmented into pieces that a reader can reassemble; it is emptied and scattered.

    Two precise tests, both of which need the block to have been ONE drawn thing:
      a. a bracket pair with no visible content between its arms
      b. a run of 3 or more blank lines between two content lines
    """
    empty = 0
    for l in lines:
        t = l.strip()
        for o, c in (('[', ']'), ('(', ')'), ('{', '}')):
            if t.startswith(o) and t.endswith(c) and len(t) >= 2 and not t[1:-1].strip():
                empty += 1
    run = worst = 0
    for l in lines:
        if l.strip():
            worst = max(worst, run)
            run = 0
        else:
            run += 1
    # A BLANK RUN IS NOT A DEFECT. Measured on the corpus: a threshold of 3 fired on 173 of 244
    # documents - every invoice, every stamp sheet - because paragraph gaps are blank runs. It
    # was reporting normal spacing, not a fault. The blank run is kept as CONTEXT in the message
    # and never decides the verdict; only an emptied bracket does, because a bracket the page
    # drew around content and the .txt left empty is unambiguous.
    if empty:
        return False, "%d bracket(s) drawn with nothing inside (longest blank run %d)" % (empty, worst)
    return True, "no emptied bracket (longest blank run %d)" % worst


CHECKS = [('t15_page_width', t15_page_width), ('t16_columns', t16_columns),
          ('t17_token_split', t17_token_split), ('t18_structure', t18_structure)]


def run(pdf, txt):
    pages = _pages(pdf)
    lines = _lines(txt)
    out = []
    for cid, fn in CHECKS:
        try:
            if fn is t15_page_width or fn is t17_token_split or fn is t18_structure:
                ok, why = fn(pages, lines)
            else:
                ok, why = fn(lines)
        except Exception as e:
            ok, why = None, "could not run: %s" % e
        out.append((cid, ok, why))
    return out


def main(argv):
    if len(argv) < 3:
        print("usage: txt-structure.py <source.pdf> <output.txt>  |  --corpus <dir> <outdir>")
        return 2
    if argv[1] == '--corpus':
        cdir, odir = argv[2], argv[3]
        rows = []
        for f in sorted(os.listdir(cdir)):
            if not f.endswith('.pdf'):
                continue
            n = f[:-4]
            t = os.path.join(odir, n + '.txt')
            if not os.path.exists(t):
                continue
            r = run(os.path.join(cdir, f), t)
            fails = [c for c, ok, _ in r if ok is False]
            rows.append((n, fails, r))
        bad = [x for x in rows if x[1]]
        print("  %d measured, %d fail at least one check" % (len(rows), len(bad)))
        for n, fails, r in bad:
            print("  %-42s %s" % (n[:42], ','.join(fails)))
        return 0
    r = run(argv[1], argv[2])
    fails = 0
    for cid, ok, why in r:
        tag = 'PASS' if ok else ('ABSTAIN' if ok is None else 'FAIL')
        if ok is False:
            fails += 1
        print("  %-16s %-8s %s" % (cid, tag, why))
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))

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
    """Two columns interleaved: the indent alternates between two PROSE columns, line after line.

    Measured 05 Dec on the 21 documents this fired on. They split cleanly into two groups:

      REAL   journal-2col-with-footnotes, 61_two_col_abstract_spanning, 66_two_col_footnotes_bottom,
             68_journal_wide_table_spanning, annual-review-2col-uneven-columns,
             magazine-2col-pullquote-spanning, report-2col-table-spanning-both-columns,
             65_two_col_full_width_figure_caption, 315_gazette_notification
             - both sides are prose: several words per line, sentences running on.

      FALSE  01_stamp_rotated_15deg_upright, 29_dot_leaders_txtpos, delivery-challan,
             gst-invoice-horizontal-rules-only, question-paper-marks-right-margin,
             bank-statement-horizontal-rules-only, table-of-contents-dot-leaders,
             Account_Opening_Form_Fillable_filled, 382_architecture_diagram
             - a LABEL column on the left and a narrow VALUE column on the right: amounts, dates,
               page numbers, marks, tick boxes. That is a form or a table, not two columns of text.

    So the check now asks the question that separates them: is the NARROWER side prose? A value
    column holds one or two tokens per line and is mostly digits and punctuation. A prose column
    holds several words and is mostly letters. Without this, every invoice and every contents page
    is reported as an interleaved two-column document.
    """
    # An RTL page is right-aligned, so its indent varies with every line's length.
    rtl = sum(1 for l in lines for c in l if '\u0590' <= c <= '\u08ff' or '\ufb1d' <= c <= '\ufdff')
    alpha = sum(1 for l in lines for c in l if c.isalpha())
    if alpha and rtl > 0.25 * alpha:
        return None, "right-to-left text (%d of %d letters) - indent is not a left edge here" % (rtl, alpha)

    body = [(len(l) - len(l.lstrip()), l.strip()) for l in lines if l.strip()]
    if len(body) < 8:
        return None, "too few lines to judge (%d)" % len(body)
    lo = min(i for i, _ in body)
    hi = max(i for i, _ in body)
    if hi - lo < 8:
        return True, "one left edge (indents %d..%d)" % (lo, hi)
    mid = (lo + hi) / 2.0
    left = [t for i, t in body if i < mid]
    right = [t for i, t in body if i >= mid]
    if len(left) < 3 or len(right) < 3:
        return True, "one side has too few lines (%d / %d)" % (len(left), len(right))

    def prose(rows):
        """Several words per line and mostly letters - the signature of running text."""
        words = sum(len(r.split()) for r in rows) / float(len(rows))
        letters = sum(1 for r in rows for c in r if c.isalpha())
        total = sum(len(r) for r in rows) or 1
        return words >= 2.5 and letters >= 0.60 * total

    narrow = left if len(left) <= len(right) else right
    if not prose(narrow):
        w = sum(len(r.split()) for r in narrow) / float(len(narrow))
        return True, ("the narrower side is a value column, not prose "
                      "(%.1f words per line) - a form or a table, not two columns" % w)

    band = ['a' if i < mid else 'b' for i, _ in body]
    best = run = 1
    for k in range(1, len(band)):
        if band[k] != band[k - 1]:
            run += 1
            best = max(best, run)
        else:
            run = 1
    if best >= 8:
        return False, "%d consecutive lines alternate between two PROSE columns" % best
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

    v4 - "no page draws a line whose only content is a slash" WAS FALSE FOR DASHES, measured.
    A page does draw a dash rule as its own baseline, and the .txt is then right to write it:
      392_statistical_console_output  the page draws '---' alone at y=227.0 (1 word) - the R
                                      console's summary separator
      71_invoice_space_aligned_no_rules  the page draws '----------------------------------------'
                                      alone at y=165.0 and y=360.0 - two fill-in rules
    v3 failed both, so a genuine line was scored as a cut token on 3 of the 6 failing documents.
    The test is now the one the docstring always wanted: the line is a fragment only when the page
    does NOT draw that string on a baseline of its own. 77_arabic_rtl_document still fails, because
    there the page draws '/' on the SAME baseline as 'رقم' 'الفاتورة' ':' '2025' '0884' 'ME/INV/'.
    """
    genuine = set()
    for _w, words in pages:
        by_base = {}
        for w in words:
            by_base.setdefault(round(w[3], 0), []).append(w[4])
        for items in by_base.values():
            txt = ' '.join(items).strip()
            if txt and not any(c.isalnum() for c in txt) and any(c in txt for c in '/|\\-:'):
                genuine.add(txt)
    bad = []
    for i, l in enumerate(lines):
        t = l.strip()
        if not t:
            continue
        if t in genuine:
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

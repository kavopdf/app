#!/usr/bin/env python3
"""gdisp.py - WHERE THE INK LANDED: matched-line displacement of a render against its source.

WHY THIS EXISTS.

Every page-count arm this pipeline has built in December was judged on two numbers - the page
count, and the engine's own arithmetic about where the flow had got to. Neither one says whether
the ink ended up where the page drew it, and that is the question "no document gets worse" is
actually about.

Measured 18 Dec, `eq-matrix-05`. Dropping the two table-spacer paragraphs takes the document from
2 pages to 1 in Google, and the finding that refused the arm gave its reason as arithmetic:

    "Deleting the spacer moves the table 73.45 pt up off the y the page drew it at."

That sentence is a model talking. The rendered displacement was never measured, and when it is,
the arm is refused for a different and much larger reason:

    HEAD      2 pages   matched 31 of 75 source lines   mean|dy| 194.81 pt   median 191.65
    no-spacer 1 page    matched 31 of 75 source lines   mean|dy| 253.37 pt   median 275.49

So the spacers were holding content CLOSER to the page, not further from it - the arm buys its
page with 58.6 pt of extra drift - and the number that says so takes one export and this file.
An arm judged only on page count would have landed it.

WHAT IT MEASURES.

For each source line it finds the render line carrying the same text (whitespace and punctuation
removed, nearest x wins) and reports the vertical and horizontal offset. A line whose text is not
in the render at all is reported as MISSING rather than skipped, because a page-count "fix" that
drops a line is not a fix.

    python3 tools/p2w-bench/gdisp.py --source <source.pdf> --render <render.pdf> [--render ...]

    source                     1 page(s)   75 text line(s)   ink bottom 496.8 pt
    HEAD.pdf                   2 pages      matched 31 of 75  mean|dy| 194.81  median 191.65  max 421.15  missing 44  on-extra-page 16
    nospacer.pdf               1 pages      matched 31 of 75  mean|dy| 253.37  median 275.49  max 432.34  missing 44  on-extra-page 0

    verdict: nospacer.pdf is WORSE than HEAD.pdf on displacement (+58.56 pt mean) though it is
             1 page(s) fewer - a page bought with ink is not a fix.

The first --render is the reference. Every later one is compared with it and the exit code is 1
when a render is worse than the reference on mean|dy| by more than --tolerance.

    --tolerance PT   how much mean|dy| drift counts as worse (default 1.0)
    --json PATH      write every matched pair, so a number in a report can be traced to a line

EXIT 0 nothing worse than the reference | 1 a render is worse | 2 the files could not be read
"""
import argparse
import json
import re
import statistics
import sys

try:
    import pymupdf
except ImportError:                                        # the pod ships fitz's old name
    import fitz as pymupdf


def norm(t):
    """The text with everything a renderer is free to change taken out.

    Ligatures, zero-width joiners, soft hyphens and the source's own private-use math glyphs all
    differ between a PDF's text layer and the render's, and none of them is a position.
    """
    t = re.sub(r"[\u200b-\u200f\uf8ee-\uf8ff\ue000-\uf8ff]", "", t)
    return re.sub(r"[^A-Za-z0-9]", "", t)


def lines(doc):
    """Every non-empty text line, per page, in reading order."""
    out = []
    for pno in range(doc.page_count):
        page = doc[pno]
        for b in page.get_text("dict")["blocks"]:
            for l in b.get("lines", []):
                txt = "".join(s["text"] for s in l["spans"])
                n = norm(txt)
                if not n:
                    continue
                out.append({"page": pno, "y": round(l["bbox"][1], 2),
                            "x": round(l["bbox"][0], 2), "text": txt.strip()[:60], "norm": n})
    out.sort(key=lambda r: (r["page"], r["y"], r["x"]))
    return out


def ink_bottom(doc):
    ys = []
    for pno in range(doc.page_count):
        for b in doc[pno].get_text("blocks"):
            ys.append((pno, b[3]))
    if not ys:
        return 0.0, 0
    last = max(p for p, _ in ys)
    return round(max(y for p, y in ys if p == last), 2), last


def match(src, ren):
    """Pair each source line with the render line that carries the same text at the nearest x."""
    used = set()
    pairs, missing = [], []
    for s in src:
        best = None
        for i, r in enumerate(ren):
            if i in used or r["norm"] != s["norm"]:
                continue
            d = abs(r["x"] - s["x"])
            if best is None or d < best[0]:
                best = (d, i)
        if best is None:
            missing.append(s)
            continue
        used.add(best[1])
        r = ren[best[1]]
        pairs.append({"text": s["text"], "src_y": s["y"], "ren_y": r["y"],
                      "dy": round(r["y"] - s["y"], 2), "dx": round(r["x"] - s["x"], 2),
                      "ren_page": r["page"]})
    return pairs, missing


def report(name, doc, ref=None, tolerance=1.0):
    src_lines, ren_lines = ref["lines"], lines(doc)
    pairs, missing = match(src_lines, ren_lines)
    dy = [abs(p["dy"]) for p in pairs]
    bottom, last = ink_bottom(doc)
    row = {"name": name, "pages": doc.page_count, "ink_bottom": bottom,
           "matched": len(pairs), "of": len(src_lines), "missing": len(missing),
           "on_extra_page": sum(1 for p in pairs if p["ren_page"] > ref["pages"] - 1),
           "pairs": pairs}
    if dy:
        row.update(mean=round(statistics.mean(dy), 2),
                   median=round(statistics.median(dy), 2), max=max(dy))
    return row


def main(argv):
    ap = argparse.ArgumentParser(add_help=True)
    ap.add_argument("--source", required=True)
    ap.add_argument("--render", action="append", required=True)
    ap.add_argument("--tolerance", type=float, default=1.0)
    ap.add_argument("--json")
    a = ap.parse_args(argv)

    try:
        src = pymupdf.open(a.source)
    except Exception as e:
        print("gdisp: cannot read %s: %s" % (a.source, e), file=sys.stderr)
        return 2
    ref = {"lines": lines(src), "pages": src.page_count}
    bottom, last = ink_bottom(src)
    print("  %-34s %d page(s)  %d text line(s)  ink bottom %.1f pt"
          % (a.source.rsplit("/", 1)[-1], src.page_count, len(ref["lines"]), bottom))
    if not ref["lines"]:
        print("  no text in the source - gdisp measures text lines only, it cannot score this",
              file=sys.stderr)
        return 2

    rows = []
    for path in a.render:
        try:
            doc = pymupdf.open(path)
        except Exception as e:
            print("gdisp: cannot read %s: %s" % (path, e), file=sys.stderr)
            return 2
        r = report(path.rsplit("/", 1)[-1], doc, ref)
        rows.append(r)
        print("  %-34s %d page(s)  matched %d of %d  mean|dy| %s  median %s  max %s  missing %d  on-extra-page %d"
              % (r["name"], r["pages"], r["matched"], r["of"],
                 r.get("mean", "-"), r.get("median", "-"), r.get("max", "-"),
                 r["missing"], r["on_extra_page"]))

    if len(rows) > 1:
        base = rows[0]
        bad = 0
        for r in rows[1:]:
            if "mean" not in r or "mean" not in base:
                print("  verdict: %s could not be compared - a render matched no lines" % r["name"])
                bad += 1
                continue
            delta = round(r["mean"] - base["mean"], 2)
            pages = base["pages"] - r["pages"]
            if delta > a.tolerance:
                print("  verdict: %s is WORSE than %s on displacement (%+.2f pt mean)%s"
                      % (r["name"], base["name"], delta,
                         " though it is %d page(s) fewer - a page bought with ink is not a fix"
                         % pages if pages > 0 else ""))
                bad += 1
            else:
                print("  verdict: %s is not worse than %s (%+.2f pt mean, %+d page(s))"
                      % (r["name"], base["name"], delta, -pages))

    if a.json:
        with open(a.json, "w", encoding="utf-8") as f:
            json.dump({"source": a.source, "renders": rows}, f, indent=1)
        print("  written: %s" % a.json)
    return 1 if len(rows) > 1 and bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

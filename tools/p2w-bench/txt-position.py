#!/usr/bin/env python3
"""txt-position.py - does every word sit at the column the page drew it at?

STATUS: PROBE, NOT A CHECK. DO NOT USE THIS FOR A VERDICT.
Repaired 05 Dec (relay run 19:21-20:50). It now reproduces `TxtWriter.documentCharWidth()` exactly -
sizes from the spans, weighted by each trimmed line's length, returned as the writer's WEIGHTED
MEDIAN - and it still fails 19 of 20 documents with a median of 2-9 columns displaced.

That residual is NOT the ruler. `verify_txt.py`'s t02_position fits its own ruler from the same .txt
and fails 0 of 244 documents, with 100 % of its line pairs inside tolerance on the documents this
probe fails. Both are right: t02 compares the column a LINE starts at, this probe compares every
WORD, and words inside a line are packed at the source font's own advance rather than on the
document grid (6.88 pt per character on `406_passport_mrz_page` against a 3.60 pt cell).

So the displacement this probe reports is real and NO CHECK CHARGES IT. A fix for it cannot move a
document until a check measures it - see
FINDINGS/TXT-POSITION-IS-UNCHARGED-AND-THE-RULER-LEAD-CANNOT-MOVE-A-CHECK-05DEC-relay.md.

WHY THIS EXISTS. Twelve checks read the .txt and compare it with the PDF's TEXT. None of them
compare a word's COLUMN with the column the page drew it in. So a document can pass all twelve
while every line is shifted, interleaved or welded, and the user's own screenshots found exactly
that: three of five documents PASSED while being visibly broken.

Position is a column number. The page gives a word an x in points; the writer picks one character
width for the whole document and puts the word at round(x / charW). So the expected column is
x / charW, and the measured column is where the word actually landed in the .txt. The difference is
the displacement, in characters.

WHAT IT REPORTS
  words matched      how many PDF words were found in the .txt at all
  words lost         in the PDF, not in the .txt (content loss, not displacement)
  median / p90 / max displacement in columns
  displaced > 3      the count that matters: a word more than 3 columns from where it was drawn
  verdict            PASS / FAIL / NOT MEASURED

A word that is lost is not a displacement - it is a different defect and is counted separately, so a
document that drops half its text cannot look good on this check.

USAGE
  txt-position.py <src.pdf> <out.txt>          one document
  txt-position.py --corpus <pdfdir> <txtdir>   every document, one line each
  txt-position.py --corpus ... --json <path>   and write the per-document detail
"""
import json
import os
import re
import statistics
import sys


def _norm(s):
    """Letters and digits only, lowercased. The .txt is the same characters at the same places, so
    a comparison that survives whitespace and punctuation differences is the honest one."""
    return re.sub(r"[^0-9a-z\u0900-\u097f\u0600-\u06ff\u0e00-\u0e7f]", "", s.lower())


def _char_width(doc):
    """One character width for the document, reproducing TxtWriter.documentCharWidth() exactly.

    THE PROBE'S FIRST RULER WAS A MODE, NOT A MEDIAN, AND THAT IS WHY IT FAILED THE CORPUS.

    `documentCharWidth()` in TxtWriter weights every drawn line by its TRIMMED LENGTH, puts
    each size in a half-point bucket, and returns the WEIGHTED MEDIAN - the bucket where the
    running total first reaches half. This probe used to take the single most frequent size
    (`max(weight)`) and to read a word's bbox HEIGHT as its size. A bbox height is not a font
    size: it carries the ascender and descender, so a 9 pt face measures 9.8-10.6. The two
    differences move the ruler by a few tenths of a point, and a few tenths is 3-6 columns at
    column 100 - which is the median displacement this probe reported on 15 of 20 documents
    while `verify_txt.py`'s t02_position, which FITS its ruler from the same .txt, failed 0 of
    244. A ruler that is not the writer's ruler measures the probe, not the document.

    So: sizes come from the spans (a real font size), a line's weight is its trimmed length,
    and the result is the writer's weighted median, not a mode. CELL_RATIO is 0.6f in the
    writer and 0.6 here for the same reason.

    The origin stays absolute: `TxtWriter.column(x, charW)` is `round(x / charW)` with no
    left-edge subtraction, so a body at x=72 is written at column 20, not column 0.
    """
    weight = {}
    try:
        pages = [pg.get_text("dict") for pg in doc]
    except Exception:
        return None
    for page in pages:
        for block in page.get("blocks", []):
            for line in block.get("lines", []):
                spans = line.get("spans") or []
                text = "".join(sp.get("text") or "" for sp in spans).strip()
                n = len(text)
                if n == 0:
                    continue
                # the line's own size is the size that drew most of its characters
                per = {}
                for sp in spans:
                    t = (sp.get("text") or "").strip()
                    if not t:
                        continue
                    per[sp.get("size") or 0.0] = per.get(sp.get("size") or 0.0, 0) + len(t)
                if not per:
                    continue
                size = max(per.items(), key=lambda kv: kv[1])[0]
                if not size or size <= 0:
                    continue
                key = int(round(size * 2.0))
                if key <= 0:
                    continue
                weight[key] = weight.get(key, 0) + n
    if not weight:
        return None
    total = sum(weight.values())
    if total <= 0:
        return None
    half = total // 2
    acc = 0
    for k in sorted(weight):
        acc += weight[k]
        if acc >= half:
            return 0.6 * (k / 2.0)
    return 0.6 * (max(weight) / 2.0)


def measure(pdf_path, txt_path):
    import fitz

    out = {"document": os.path.basename(txt_path)[:-4], "pdf": pdf_path, "txt": txt_path}
    try:
        with open(txt_path, encoding="utf-8", errors="replace") as f:
            txt_lines = f.read().splitlines()
    except OSError as e:
        out["verdict"] = "NOT MEASURED"
        out["why"] = "cannot read .txt: %s" % e
        return out
    if not txt_lines or not any(l.strip() for l in txt_lines):
        out["verdict"] = "NOT MEASURED"
        out["why"] = "the .txt is empty"
        return out

    doc = fitz.open(pdf_path)
    all_words = []
    for page in doc:
        all_words.extend(page.get_text("words"))
    charW = _char_width(doc)
    doc.close()

    # THE ORIGIN IS x=0, NOT THE PAGE'S LEFT TEXT EDGE.
    #
    # This probe used to carry a `left_edge` and a comment saying the writer puts the leftmost
    # drawn text at column 0. It does not: `TxtWriter.column(x, charW)` is `round(x / charW)`,
    # so a body at x=72 is written at column 20. The value was computed and never used, and the
    # comment beside it was wrong - measured 05 Dec by reading the function, which is cheaper
    # than reading the comment.

    if not charW or charW <= 0:
        out["verdict"] = "NOT MEASURED"
        out["why"] = "no dominant font size in the PDF"
        return out

    # Index the .txt: normalised text -> [(line_no, column)]
    index = {}
    for ln, line in enumerate(txt_lines):
        stripped = _norm(line)
        if not stripped:
            continue
        # a word may start anywhere on the line; keep the first column it can start at
        lead = len(line) - len(line.lstrip(" "))
        pos = 0
        for w in line.split():
            nw = _norm(w)
            if nw:
                col = line.find(w, pos)
                if col < 0:
                    col = lead
                index.setdefault(nw, []).append((ln, col))
                pos = col + len(w)

    matched = lost = 0
    disp = []
    worst = []
    for w in all_words:
        nw = _norm(w[4])
        if len(nw) < 2:
            continue  # a single character is ambiguous in the .txt and proves nothing
        hits = index.get(nw)
        if not hits:
            lost += 1
            continue
        expected = int(round(w[0] / charW))
        # the nearest occurrence is the honest one - the same word legitimately appears many times
        best = min(hits, key=lambda hc: abs(hc[1] - expected))
        d = abs(best[1] - expected)
        matched += 1
        disp.append(d)
        # THE TOLERANCE MUST SCALE WITH THE COLUMN. The ruler is one character width for the whole
        # document, and it cannot be exact to the point: a 1% error is 3 columns at column 300 and
        # 0 columns at column 0. A flat 3-column bound therefore reports every wide layout as
        # displaced - measured on 406_passport_mrz_page, which the user's own screenshot shows
        # reproduced faithfully, and which read p90=7 under the flat bound.
        # So a word is displaced when it is further than 3 columns AND further than 2% of its own
        # column. Both must be exceeded, which keeps a genuinely shifted line (tens of columns)
        # while forgiving ruler imprecision on a wide page.
        tol = max(3.0, 0.02 * abs(expected))
        if d > tol:
            worst.append({"word": w[4][:24], "expected": expected, "got": best[1], "d": d})

    out["charW"] = round(charW, 3)
    out["words_pdf"] = len([w for w in all_words if len(_norm(w[4])) >= 2])
    out["words_matched"] = matched
    out["words_lost"] = lost
    if not disp:
        out["verdict"] = "NOT MEASURED"
        out["why"] = "no word could be matched between the PDF and the .txt"
        return out

    out["median_disp"] = round(statistics.median(disp), 2)
    srt = sorted(disp)
    out["p90_disp"] = srt[int(0.9 * (len(srt) - 1))]
    out["max_disp"] = max(disp)
    out["displaced_gt3"] = len(worst)
    out["pct_displaced"] = round(100.0 * len(worst) / matched, 2)
    out["worst"] = sorted(worst, key=lambda x: -x["d"])[:8]

    # A document is measured only if enough of it could be matched; a 5% match proves nothing.
    cover = matched / float(max(1, out["words_pdf"]))
    out["coverage"] = round(100.0 * cover, 1)
    if cover < 0.5:
        out["verdict"] = "NOT MEASURED"
        out["why"] = "only %.1f%% of words matched - too little to judge" % (100 * cover)
    elif out["pct_displaced"] > 5.0:
        out["verdict"] = "FAIL"
    else:
        out["verdict"] = "PASS"
    return out


def main(argv):
    if len(argv) >= 2 and argv[0] == "--corpus":
        pdfdir, txtdir = argv[1], argv[2]
        jsonpath = argv[argv.index("--json") + 1] if "--json" in argv else None
        results = []
        names = sorted(f[:-4] for f in os.listdir(pdfdir) if f.endswith(".pdf"))
        for n in names:
            t = os.path.join(txtdir, n + ".txt")
            p = os.path.join(pdfdir, n + ".pdf")
            if not os.path.exists(t):
                results.append({"document": n, "verdict": "NOT MEASURED", "why": "no .txt"})
                continue
            results.append(measure(p, t))
        p = [r for r in results if r.get("verdict") == "PASS"]
        f = [r for r in results if r.get("verdict") == "FAIL"]
        nm = [r for r in results if r.get("verdict") == "NOT MEASURED"]
        print("POSITION FIDELITY: %d pass, %d fail, %d not measured (of %d)"
              % (len(p), len(f), len(nm), len(results)))
        for r in sorted(f, key=lambda x: -x.get("pct_displaced", 0))[:15]:
            print("  FAIL %-46s %5.1f%% displaced, median %s cols, max %s"
                  % (r["document"][:46], r.get("pct_displaced", 0),
                     r.get("median_disp"), r.get("max_disp")))
        if jsonpath:
            with open(jsonpath, "w", encoding="utf-8") as fh:
                json.dump(results, fh, indent=1)
            print("  detail -> %s" % jsonpath)
        return 0

    if len(argv) < 2:
        print(__doc__)
        return 2
    r = measure(argv[0], argv[1])
    print(json.dumps(r, indent=1))
    return 0 if r.get("verdict") == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

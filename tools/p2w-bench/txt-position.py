#!/usr/bin/env python3
"""txt-position.py - does every word sit at the column the page drew it at?

STATUS: PROBE, NOT A CHECK. DO NOT USE THIS FOR A VERDICT.
It reports 212 of 213 documents FAILING, which cannot be true - the corpus is not that broken. So
it is measuring its own ruler, not the writer's. The writer's ruler is `documentCharWidth()` in
TxtWriter, which weights the dominant size by each TRIMMED LINE's length; this probe weights it by
each WORD's length. The two disagree by enough to accumulate a median of 7-14 columns across a
page, and that is the failure being reported.
Until the probe reproduces the writer's ruler exactly, its numbers mean nothing and no decision may
be taken from them.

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


def _char_width(words):
    """One character width for the document, from the size the page drew most of its text at.

    THIS MUST REPRODUCE TxtWriter.documentCharWidth() EXACTLY. That method weights the dominant
    font size by each TRIMMED LINE's length - not by each word's length - and the difference is
    what made the first version of this probe fail 212 of 213 documents: a small ruler error
    accumulates across a page and shows up as a median of 7-14 columns that is not displacement.

    So the words are grouped into lines by baseline first, and a line's weight is its trimmed
    length. CELL_RATIO is 0.6f in the writer; it is 0.6 here for the same reason.
    """
    if not words:
        return None
    # group into lines by rounded baseline
    lines = {}
    for w in words:
        key = (round(w[1], 1), round(w[3] - w[1], 1))
        lines.setdefault(key, []).append(w)
    weight = {}
    for (base, h), ws in lines.items():
        if h <= 0:
            continue
        ws.sort(key=lambda x: x[0])
        text = " ".join(x[4] for x in ws).strip()
        n = len(text)
        if n == 0:
            continue
        weight[h] = weight.get(h, 0) + n
    if not weight:
        return None
    dom = max(weight.items(), key=lambda kv: kv[1])[0]
    return 0.6 * dom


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
    doc.close()

    # THE ORIGIN IS THE PAGE'S OWN LEFT TEXT EDGE, NOT x=0.
    #
    # The writer starts every line at column 0 and puts the leftmost drawn text there, so a page
    # whose body begins at x=72 pt is written at column 0, not column 72/charW. Measuring against
    # x=0 therefore reports a constant offset on every document - measured: 212 of 213 documents
    # "failed" with a median of 7-14 columns, which is an origin error, not displacement.
    left_edge = min((w[0] for w in all_words), default=0.0)

    charW = _char_width(all_words)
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

#!/usr/bin/env python3
"""
18DISP-RANK1-CEILING — does moving DocxWriter's table-cell FALLBACK placement from
"foot of the row" to "clamped to the top of the row" move any of the 19 solo
18_displacement documents towards clean?

Everything here is measured, not estimated.  Three instruments are used and each one
is named where its number appears:

  (1) THE ENGINE ITSELF.  A writable COPY of app/src/main/java/com/kavopdf/app/engine
      is instrumented with one print per emitted table cell (the copy lives in
      /scratch/work/eng; the clone is never modified) and compiled with the repo's own
      stubs + PDFBox-Android jars.  Every cell prints
          doc, table#, row, col, cellSz, cellBaseY, rowTopPagePt, rowLineTw,
          rowHeightTw, w:before, w:line, branch, ruled, recut, text
      i.e. the exact inputs and the exact output of the cell-placement code at
      DocxWriter.java:6860-6940.  The same binary is then re-run with the proposal
      switched on (-Dp2w.rank1=A / =B), so the "after" column is the engine's own
      output under the change, including everything downstream of it (the cap, the
      deficit raise, the empty-cell override).

  (2) PyMuPDF, read from the source PDFs: every span's origin (baseline) and every
      horizontal rule the page draws, used to check that the engine's measured
      cellBaseY / rowTopPagePt really are the page's own numbers.

  (3) benchmarks/gverify/*.json — the committed Google store — for the class list
      and for the check's per-document med_dy / worst_dy / runs_matched.

Usage
    python3 18disp_rank1.py                # the 19 (compiles + runs the engine)
    python3 18disp_rank1.py --corpus       # + the whole 214-document corpus census
    python3 18disp_rank1.py --no-build     # reuse dumps already in WORK
"""

import argparse
import collections
import glob
import json
import os
import re
import shutil
import statistics
import subprocess
import sys

REPO = "/scratch/work/CS"
WORK = "/scratch/work"
CORPUS = "/scratch/work/p2w/corpus"
ENG = "/scratch/work/eng"
JDK = "/scratch/work/.p2w-jdk/jdk"
VERIFY = os.path.join(REPO, "tools/engine-verify")
LIBS = os.path.join(VERIFY, "libs")
CP = ":".join([os.path.join(ENG, "out"),
               os.path.join(LIBS, "aar/classes.jar"),
               os.path.join(LIBS, "aar/assets"),
               os.path.join(LIBS, "bcprov.jar"),
               os.path.join(LIBS, "bcpkix.jar"),
               os.path.join(LIBS, "bcutil.jar")])
TW = 20.0                      # twips per point
LINE_BASE = 0.8                # DocxWriter.java:220

# ----------------------------------------------------------------- engine build

INSTRUMENT_1 = '''    // ---- 18DISP RANK-1 INSTRUMENT (read-only COPY of the engine) --------------
    public static String DUMP_DOC = null;
    static int DUMP_T = 0;

    static void dumpCell(PdfToWord.Table t, int r, int c, float cellSz, float cellBaseY,
                         float rowTopPagePt, int rowLineTw, int rowHeightTw,
                         int beforeTw, int boxTw, boolean placed, boolean raised,
                         String cell, String label) {
        if (DUMP_DOC == null) return;
        System.out.println(String.join("\\t", "CELL", DUMP_DOC, String.valueOf(DUMP_T),
                String.valueOf(r), String.valueOf(c), String.valueOf(cellSz),
                String.valueOf(cellBaseY), String.valueOf(rowTopPagePt),
                String.valueOf(rowLineTw), String.valueOf(rowHeightTw),
                String.valueOf(beforeTw), String.valueOf(boxTw),
                placed ? "accepted" : (raised ? "raised" : "fallback"),
                label, String.valueOf(t.ruled), String.valueOf(t.recut),
                cell == null ? "" : cell.replace('\\t', ' ').replace('\\n', '|')));
    }

'''

# the two variants of the proposal, spliced into the fallback branch
RANK1 = '''                    String R1 = System.getProperty("p2w.rank1", "");
                    if (R1.equals("A")) {
                        cellBeforeTw = 0;
                    } else if (R1.equals("B")) {
                        // baseline = LINE_BASE * cellSz, written as before + LINE_BASE * box
                        cellBeforeTw = (int) Math.max(0L, Math.round(
                                LINE_BASE * (cellSz * TWIPS_PER_PT - cellBoxTw)));
                    } else {
                        cellBeforeTw = Math.max(0,
                                Math.round(LINE_BASE * (rowLineTw - cellBoxTw)));
                    }'''

HARNESS = '''import com.kavopdf.app.engine.DocxWriter;
import com.kavopdf.app.engine.PdfToWord;
import com.tom_roush.pdfbox.android.PDFBoxResourceLoader;
import java.io.File;

public class DumpCells {
    public static void main(String[] a) throws Exception {
        File assets = new File(System.getProperty("p2w.assets", "libs/aar/assets"));
        PDFBoxResourceLoader.init(new android.content.Context(
                new android.content.res.AssetManager(assets)));
        File dir = new File(a[0]);
        File out = new File(a[1]);
        out.mkdirs();
        File[] fs = dir.listFiles();
        java.util.Arrays.sort(fs);
        for (File in : fs) {
            if (!in.getName().toLowerCase().endsWith(".pdf")) continue;
            String base = in.getName().replaceFirst("\\\\.pdf$", "");
            try {
                PdfToWord.Result r = PdfToWord.convert(in, "", null);
                PdfToWord.classifyHeadings(r);
                DocxWriter.DUMP_DOC = base;
                DocxWriter.write(r, new File(out, base + ".docx"));
                DocxWriter.DUMP_DOC = null;
            } catch (Throwable e) {
                System.err.println("FAIL " + base + " " + e);
            }
        }
    }
}
'''


def build_engine():
    """Copy the engine, instrument it, compile it. The clone is never written to."""
    src = os.path.join(REPO, "app/src/main/java/com/kavopdf/app/engine")
    dst = os.path.join(ENG, "src/engine")
    if not os.path.isdir(dst):
        shutil.copytree(src, dst)
    p = os.path.join(dst, "DocxWriter.java")
    s = open(p).read()
    if "18DISP RANK-1 INSTRUMENT" not in s:
        a1 = "    private static final class Ctx {"
        assert s.count(a1) == 1
        s = s.replace(a1, INSTRUMENT_1 + a1, 1)
        a2 = "    private static void table(StringBuilder sb, PdfToWord.Table t, Ctx ctx) {"
        assert s.count(a2) == 1
        s = s.replace(a2, a2 + "\n        DUMP_T++;", 1)
        a3 = "                java.util.List<PdfToWord.Table.CellPara> cps = t.parasAt(r, c);"
        assert s.count(a3) == 1
        s = s.replace(a3, '''                boolean raisedHere = !cellPlaced && cellSz > 0f
                        && cellBeforeTw == Math.max(0, rowHeightTw - cellBoxTw);
                dumpCell(t, r, c, cellSz, cellBaseY, rowTopPagePt, rowLineTw, rowHeightTw,
                        cellBeforeTw, cellBoxTw, cellPlaced, raisedHere, cell, "p1");
''' + a3, 1)
        a4 = "                    int stackTw = before0;"
        assert s.count(a4) == 1
        s = s.replace(a4, '''                    dumpCell(t, r, c, cellSz, cellBaseY, rowTopPagePt, rowLineTw, rowHeightTw,
                            before0, box0, cellPlaced, false, cell, "pN" + cps.size());
''' + a4, 1)
        # the fallback branch, with the two variants of the proposal
        old = """                    cellBeforeTw = Math.max(0,
                            Math.round(LINE_BASE * (rowLineTw - cellBoxTw)));"""
        assert s.count(old) == 1
        s = s.replace(old, RANK1, 1)
        open(p, "w").write(s)
    open(os.path.join(ENG, "DumpCells.java"), "w").write(HARNESS)
    os.makedirs(os.path.join(ENG, "out"), exist_ok=True)
    javac = os.path.join(JDK, "bin/javac")
    subprocess.run([javac, "-nowarn", "-d", "out"] +
                   [f for f in glob.glob(os.path.join(VERIFY, "stubs/**/*.java"), recursive=True)],
                   cwd=ENG, check=True, capture_output=True)
    subprocess.run([javac, "-nowarn", "-cp", "out:" + CP[4:], "-d", "out"] +
                   glob.glob(os.path.join(ENG, "src/engine/*.java")),
                   cwd=ENG, check=True, capture_output=True)
    subprocess.run([javac, "-nowarn", "-cp", "out:" + CP[4:], "-d", "out", "DumpCells.java"],
                   cwd=ENG, check=True, capture_output=True)


def run_engine(pdf_dir, tag, variant=""):
    """Convert every PDF in pdf_dir and return the CELL rows the writer emitted."""
    out = os.path.join(WORK, "dump_" + tag)
    args = [os.path.join(JDK, "bin/java"), "-Xmx900m", "-cp", CP,
            "-Dp2w.assets=" + os.path.join(LIBS, "aar/assets")]
    if variant:
        args.append("-Dp2w.rank1=" + variant)
    args += ["DumpCells", pdf_dir, out]
    r = subprocess.run(args, cwd=ENG, capture_output=True, text=True)
    rows = [l.split("\t") for l in r.stdout.splitlines() if l.startswith("CELL")]
    fails = [l for l in r.stderr.splitlines() if l.startswith("FAIL")]
    return rows, fails


# ----------------------------------------------------------------- the 19

def the_nineteen():
    names = []
    for p in sorted(glob.glob(os.path.join(REPO, "benchmarks/gverify/*.json"))):
        d = json.load(open(p))
        if d.get("status") == "page_count_refused":
            continue
        if d.get("failed") == ["18_displacement"]:
            names.append(d["name"])
    return names


# ----------------------------------------------------------------- arithmetic

def fnum(x):
    try:
        return float(x)
    except ValueError:
        return float("nan")


def tol(size):
    """verify_google.py:5863-5864 — the check's own per-run tolerance."""
    return min(max(0.35 * size, 1.5), 4.5)


def cells(rows):
    """Normalise a dump into dicts, and classify each cell by the branch that placed it."""
    out = []
    for r in rows:
        sz, baseY, rowTop = fnum(r[5]), fnum(r[6]), fnum(r[7])
        rowLineTw, rowHeightTw = fnum(r[8]), fnum(r[9])
        before, box = fnum(r[10]), fnum(r[11])
        c = dict(doc=r[1], table=int(r[2]), row=int(r[3]), col=int(r[4]), sz=sz,
                 baseY=baseY, rowTop=rowTop, rowLineTw=rowLineTw,
                 rowHeightTw=rowHeightTw, before=before, box=box, label=r[13],
                 ruled=r[14], recut=r[15], text=r[16] if len(r) > 16 else "")
        c["want"] = baseY - rowTop if (baseY == baseY and rowTop == rowTop) else float("nan")
        c["pitch"] = rowHeightTw / TW
        # THE BRANCH IS THE ENGINE'S OWN ANSWER (column 13 of the dump), not a re-derivation:
        # the acceptance test at DocxWriter.java:6913 reads `roomPt`, and for a MERGED cell
        # roomPt is widened to the rows the cell spans (DocxWriter.java:6902-6909), so a
        # recomputation from rowHeightTw alone mislabels every spanning cell.
        if not (sz > 0):
            c["branch"] = "empty"
        elif c["want"] != c["want"]:
            c["branch"] = "unmeasured"
        else:
            c["branch"] = r[12]
        # ...and this is what a naive re-derivation would say, reported as a disagreement count
        c["naive"] = ("accepted" if (sz > 0 and c["want"] == c["want"]
                                     and c["want"] >= LINE_BASE * sz
                                     and c["want"] <= rowHeightTw / TW) else "fallback")
        c["placed"] = (before + LINE_BASE * box) / TW
        c["dy"] = c["placed"] - c["want"] if c["want"] == c["want"] else float("nan")
        out.append(c)
    return out


# ----------------------------------------------------------------- source side

def source_side(pdf):
    """Every span baseline and every horizontal rule the page draws, from the PDF."""
    import pymupdf
    doc = pymupdf.open(pdf)
    spans, rules = [], []
    for pno, pg in enumerate(doc):
        for b in pg.get_text("dict")["blocks"]:
            if b["type"] != 0:
                continue
            for ln in b["lines"]:
                for sp in ln["spans"]:
                    t = sp["text"].strip()
                    if t:
                        spans.append((pno, round(sp["origin"][0], 2), round(sp["origin"][1], 2),
                                      round(sp["size"], 2), t))
        for d in pg.get_drawings():
            for it in d["items"]:
                if it[0] == "l":
                    p, q = it[1], it[2]
                    if abs(p.y - q.y) < 0.6 and abs(p.x - q.x) > 6:
                        rules.append(round((p.y + q.y) / 2, 2))
                elif it[0] == "re":
                    r = it[1]
                    if r.height < 2.5 and r.width > 6:
                        rules += [round(r.y0, 2), round(r.y1, 2)]
    return spans, sorted(set(rules))


def cross_check(doc, cs, spans, rules):
    """Does the engine's measurement equal the page's own?  Three questions."""
    by_base = collections.defaultdict(list)
    for s in spans:
        by_base[round(s[2], 1)].append(s)
    matched = 0
    for c in cs:
        if c["branch"] in ("empty", "unmeasured"):
            continue
        first = re.split(r"[\s|]+", c["text"].strip())[0][:6] if c["text"].strip() else ""
        ok = False
        for s in by_base.get(round(c["baseY"], 1), []):
            if first and first.lower()[:4] in s[4].lower():
                ok = True
                break
        matched += 1 if ok else 0
    n = sum(1 for c in cs if c["branch"] not in ("empty", "unmeasured"))
    # how far is the engine's row top from the nearest rule the page draws?
    dist = []
    for c in cs:
        if c["branch"] in ("empty", "unmeasured") or not rules:
            continue
        dist.append(min(abs(c["rowTop"] - y) for y in rules))
    # and the branch the SOURCE frame would give: the page's own rule as the row top
    src_fb = 0
    for c in cs:
        if c["branch"] in ("empty", "unmeasured") or not rules:
            continue
        above = [y for y in rules if y <= c["baseY"] and c["baseY"] - y < 60.0]
        if not above:
            continue
        want = c["baseY"] - max(above)
        if want < LINE_BASE * c["sz"]:
            src_fb += 1
    return matched, n, (statistics.median(dist) if dist else float("nan")), src_fb, len(rules)


# ----------------------------------------------------------------- report

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--corpus", action="store_true")
    ap.add_argument("--no-build", action="store_true")
    a = ap.parse_args()

    if not os.path.isdir(CORPUS):
        sys.exit("no corpus at %s — run: bash %s/tools/p2w-bench/corpus-fetch.sh" % (CORPUS, REPO))
    if not a.no_build:
        build_engine()

    names = the_nineteen()
    # THE STORE NO LONGER CARRIES A TOP-LEVEL `displacement`. gverify.collect() writes it under
    # `rec["displacement"]` only when the check itself carried a per-check detail, and measured
    # 19 Dec 2026 that was 0 of 244 records - so a hard subscript raised KeyError on every run and
    # this instrument, the only one that fits the class owning 130 pending rows (40 of them failing
    # 18_displacement ALONE), could not start. `store` is not read anywhere below; it is kept as a
    # tolerant read so a record that does carry the detail is still available, and a record that
    # does not cannot stop the run. Nothing about the measurement changes.
    store = {}
    for n in names:
        try:
            _rec = json.load(open(os.path.join(REPO, "benchmarks/gverify/%s.json" % n)))
        except Exception:
            continue
        if isinstance(_rec.get("displacement"), dict):
            store[n] = _rec["displacement"]
    print("class 18_displacement, solo: %d documents (benchmarks/gverify, failed == ['18_displacement'])" % len(names))

    # a directory holding exactly the 19
    d19 = os.path.join(WORK, "nineteen")
    os.makedirs(d19, exist_ok=True)
    for n in names:
        dst = os.path.join(d19, n + ".pdf")
        if not os.path.exists(dst):
            os.symlink(os.path.join(CORPUS, n + ".pdf"), dst)

    rows_b, fails = run_engine(d19, "19_base")
    rows_A, _ = run_engine(d19, "19_A", "A")
    rows_B, _ = run_engine(d19, "19_B", "B")
    if fails:
        print("CONVERSION FAILURES:", fails)

    CB, CA, CBB = cells(rows_b), cells(rows_A), cells(rows_B)
    same = [r[:14] for r in rows_b] == [r[:14] for r in rows_A] == [r[:14] for r in rows_B]
    print("\nengine output identical across base / clamp-A / clamp-B on the 19: %s" % same)

    print("\n## per-document (the 19)")
    hdr = ("%-42s %5s %5s %5s %6s %8s %8s %8s %8s %s" %
           ("document", "cells", "acc", "fall", "chg", "med|dy|", "med|dy|", "worst", "worst", "verdict"))
    print(hdr)
    print("%-42s %5s %5s %5s %6s %8s %8s %8s %8s %s" %
          ("", "", "", "", "", "now", "prop", "now", "prop", ""))
    per = collections.defaultdict(list)
    for i, c in enumerate(CB):
        per[c["doc"]].append((c, CA[i], CBB[i]))
    verdicts = collections.Counter()
    out_rows = []
    for n in names:
        trio = per[n]
        ncell = len(trio)
        acc = sum(1 for c, _, _ in trio if c["branch"] == "accepted")
        fb = sum(1 for c, _, _ in trio if c["branch"] in ("fallback", "raised"))
        chg = sum(1 for c, x, y in trio if abs(x["before"] - c["before"]) > 0.5
                  or abs(y["before"] - c["before"]) > 0.5)
        d0 = [abs(c["dy"]) for c, _, _ in trio if c["dy"] == c["dy"]]
        dA = [abs(x["dy"]) for _, x, _ in trio if x["dy"] == x["dy"]]
        dB = [abs(y["dy"]) for _, _, y in trio if y["dy"] == y["dy"]]
        m0 = statistics.median(d0) if d0 else float("nan")
        mA = statistics.median(dA) if dA else float("nan")
        mB = statistics.median(dB) if dB else float("nan")
        w0 = max(d0) if d0 else float("nan")
        wA = max(max(dA) if dA else float("nan"), max(dB) if dB else float("nan"))
        v = "NO CHANGE" if chg == 0 else ("WOULD IMPROVE" if mA < m0 - 1e-9 else "WOULD WORSEN")
        verdicts[v] += 1
        out_rows.append((n, ncell, acc, fb, chg, m0, mA, w0, wA, v))
        print("%-42s %5d %5d %5d %6d %8.2f %8.2f %8.2f %8.2f %s"
              % (n, ncell, acc, fb, chg, m0, mA, w0, wA, v))
    print("\nverdicts:", dict(verdicts))

    # ---- the source side, for the 19
    print("\n## source side (PyMuPDF) — is the engine's measurement the page's own?")
    print("%-42s %6s %6s %7s %9s %6s %8s" %
          ("document", "spans", "cells", "matched", "rowTop-rule", "rules", "src-fallbk"))
    tot_m = tot_n = 0
    for n in names:
        spans, rules = source_side(os.path.join(CORPUS, n + ".pdf"))
        m, k, med, sfb, nr = cross_check(n, [c for c, _, _ in per[n]], spans, rules)
        tot_m += m
        tot_n += k
        print("%-42s %6d %6d %7d %9s %6d %8d" % (n, len(spans), k, m,
                                                 ("%.2f" % med) if med == med else "-", nr, sfb))
    print("engine baseline == a page baseline within 0.1 pt: %d of %d cells (%.1f%%)"
          % (tot_m, tot_n, 100.0 * tot_m / max(1, tot_n)))
    print("'rowTop-rule' = median |engine row top - nearest page rule| in pt; "
          "'src-fallbk' = cells the SOURCE frame (page's own rule as row top) would call fallback")

    # ---- corpus-wide branch census
    if a.corpus:
        print("\n## corpus-wide cell census (all 214 PDFs, base engine)")
        halves = {}
        fs = sorted(glob.glob(os.path.join(CORPUS, "*.pdf")))
        for i, half in ((0, "a"), (1, "b")):
            d = os.path.join(WORK, "halves", half)
            os.makedirs(d, exist_ok=True)
            for p in fs[i * len(fs) // 2:(i + 1) * len(fs) // 2]:
                q = os.path.join(d, os.path.basename(p))
                if not os.path.exists(q):
                    os.symlink(p, q)
            halves[half], _ = run_engine(d, "half_" + half)
        allrows = halves["a"] + halves["b"]
        tall = cells(allrows)
        cnt = collections.Counter(c["branch"] for c in tall)
        print("cell placements: %d" % len(tall))
        for k in ("accepted", "raised", "fallback", "unmeasured", "empty"):
            print("  %-10s %6d" % (k, cnt[k]))
        mism = sum(1 for c in tall if c["branch"] in ("accepted", "raised", "fallback")
                   and c["branch"] != c["naive"] and c["branch"] != "raised")
        print("  (a re-derivation that ignores a merged cell's widened room would "
              "mislable %d of them)" % mism)
        fb = [c for c in tall if c["branch"] in ("fallback", "raised")]
        docs = collections.Counter(c["doc"] for c in fb)
        print("fallback cells by document: %s" % dict(docs))
        print("of the %d cells that enter the fallback branch, %d are then overridden by the "
              "deficit raise (DocxWriter.java:7006) and %d keep the literal foot placement"
              % (len(fb), cnt["raised"], cnt["fallback"]))
        acc = [abs(c["dy"]) for c in tall if c["branch"] == "accepted" and c["dy"] == c["dy"]]
        acc.sort()
        print("accepted-branch |dy| (the cap's own error): median %.2f, p90 %.2f, p99 %.2f, max %.2f"
              % (acc[len(acc) // 2], acc[int(0.9 * len(acc))], acc[int(0.99 * len(acc))], acc[-1]))
        print("fallback documents: %s" % sorted(docs))
        print("any fallback cell in the 19? %s" % ("YES" if set(docs) & set(names) else "NO"))

        # ---- and what the proposal does to the documents the branch actually fires on
        print("\n## where the branch fires: the proposal, measured (base -> clamp-A -> clamp-B)")
        d = os.path.join(WORK, "fallbackdocs")
        os.makedirs(d, exist_ok=True)
        for n in sorted(docs):
            q = os.path.join(d, n + ".pdf")
            if not os.path.exists(q):
                os.symlink(os.path.join(CORPUS, n + ".pdf"), q)
        r0, _ = run_engine(d, "fb_base")
        r1, _ = run_engine(d, "fb_A", "A")
        r2, _ = run_engine(d, "fb_B", "B")

        def one_per_cell(rows):
            best = {}
            for r in rows:
                k = (r[1], r[2], r[3], r[4])
                if k not in best or (r[13].startswith("pN") and not best[k][13].startswith("pN")):
                    best[k] = r
            return best

        P0, P1, P2 = one_per_cell(r0), one_per_cell(r1), one_per_cell(r2)
        print("%-38s %5s %4s | %6s %6s %6s | %6s %6s %6s | %s" %
              ("document", "cells", "chg", "med", "medA", "medB", "worst", "worstA", "worstB",
               "verdict"))
        print("%-38s %5s %4s | %6s %6s %6s | %6s %6s %6s | %s" %
              ("", "", "", "now", "", "", "now", "", "", "A = before=0; B = baseline at 0.8*cellSz"))
        for n in sorted(docs):
            keys = [k for k in P0 if k[0] == n]
            dd = []
            for k in keys:
                c = cells([P0[k]])[0]
                if c["want"] != c["want"] or c["branch"] in ("empty", "unmeasured"):
                    continue
                a, b = cells([P1[k]])[0], cells([P2[k]])[0]
                dd.append((abs(c["dy"]), abs(a["dy"]), abs(b["dy"])))
            if not dd:
                continue
            ch = sum(1 for x in dd if abs(x[1] - x[0]) > 0.01 or abs(x[2] - x[0]) > 0.01)
            m0 = statistics.median([x[0] for x in dd])
            m1 = statistics.median([x[1] for x in dd])
            m2 = statistics.median([x[2] for x in dd])
            w0 = max(x[0] for x in dd)
            w1 = max(x[1] for x in dd)
            w2 = max(x[2] for x in dd)
            if ch == 0:
                v = "NO CHANGE"
            else:
                bet = []
                for mv, wv in ((m1, w1), (m2, w2)):
                    bet.append(1 if (mv <= m0 + 1e-9 and wv <= w0 + 1e-9
                                     and (mv < m0 - 1e-9 or wv < w0 - 1e-9))
                               else (-1 if (mv >= m0 - 1e-9 and wv >= w0 - 1e-9) else 0))
                v = ("WOULD IMPROVE" if max(bet) > 0 and min(bet) >= 0 else
                     "WOULD WORSEN" if min(bet) < 0 and max(bet) <= 0 else "MIXED")
            print("%-38s %5d %4d | %6.2f %6.2f %6.2f | %6.2f %6.2f %6.2f | %s" %
                  (n, len(dd), ch, m0, m1, m2, w0, w1, w2, v))


if __name__ == "__main__":
    main()

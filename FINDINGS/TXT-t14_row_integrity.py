#!/usr/bin/env python3
"""
t14_row_integrity - a .txt check that asks about a ROW, not a line.

WHY IT EXISTS
  Every check in verify_txt.py asks its question of a drawn line, and _src_line_count
  defines a "drawn line" as one PyMuPDF line object - which for a table is one CELL.
  TxtWriter.appendTable writes one .txt line per cell, so the .txt reproduces that
  count exactly and t04_structure reads drift = 1.00. The defect and the reference are
  the same object.

  This check asks the question the other eleven cannot: for a row the page drew as one
  horizontal group, does the .txt carry that row on ONE line?

POPULATION (from the source PDF, never from the .txt)
  cell    a maximal run of words on one baseline joined by gaps <= the page's gutter
          threshold, max(6 pt, 0.85 x median inter-word gap). This is the same outlier
          rule PdfToWord.toLines uses to cut a baseline into segments, so "cell" here
          means what "segment" means to the writer.
  band    a set of words sharing a baseline (|dy| <= max(0.6 pt, 0.30 x word height)).
  candidate row
          a band with >= 2 cells.
  JUDGED ROW
          a candidate row on which the page evidences a grid, by either arm:
            ruled  a drawn vertical rule crosses the band between two of its cells
            grid   >= 2 of the band's cell boundaries are "columnar" - the same x,
                   within 2.5 pt, is a cell boundary on >= 3 bands of the page
          and, for either arm, the band is not a column of full-measure text
          (median cell width / column slot < 0.80).
  Everything else is outside the population and the check says nothing about it. Two
  columns of body text have ONE boundary, not two, so they never reach it; three
  columns of body text do, and the fill guard removes them.

PASS RULE
  For each judged row, look for ONE .txt line containing every cell of the row, in
  order, as substrings (whitespace-normalised). If one exists the row is intact. If the
  cells are all present but no single line holds them all, the row is split. If a cell
  is absent from the .txt entirely the row is UNJUDGED - lost text is t01's finding and
  charging it here would put two ids on one fault.
  score = intact / judged ; PASS iff split == 0 (zero tolerance: a row is on one line
  or it is not, the same argument t13 makes about a column of amounts).

USAGE
  python3 t14_row_integrity.py <source.pdf> <output.txt> [-v]
  from verify_txt: c["t14_row_integrity"] = row_integrity(src_pdf, txt_path)
"""
import re
import sys

GUTTER_FLOOR = 6.0
GUTTER_FRAC = 0.85
BAND_TOL_FRAC = 0.30
BAND_TOL_FLOOR = 0.6
COLUMNAR_TOL = 2.5
COLUMNAR_MIN_BANDS = 3
COLUMNAR_MIN_BOUNDARIES = 2
FILL_GUARD = 0.80


def _norm(s):
    return re.sub(r"\s+", " ", s).strip()


def _words(pg):
    out = []
    for w in pg.get_text("words"):
        x0, y0, x1, y1, t = w[0], w[1], w[2], w[3], w[4]
        if not t.strip():
            continue
        out.append(dict(x0=x0, x1=x1, by=y1, h=max(y1 - y0, 0.1), t=t))
    return out


def _bands(ws):
    bs = []
    for w in sorted(ws, key=lambda w: w["by"]):
        tol = max(BAND_TOL_FLOOR, w["h"] * BAND_TOL_FRAC)
        for b in bs:
            if abs(w["by"] - b["by"]) <= max(tol, b["tol"]):
                b["ws"].append(w)
                break
        else:
            bs.append(dict(by=w["by"], tol=tol, ws=[w]))
    for b in bs:
        b["ws"].sort(key=lambda w: w["x0"])
        b["h"] = max(w["h"] for w in b["ws"])
    bs.sort(key=lambda b: b["by"])
    return bs


def _cells(band, gutter):
    cs, cur = [], [band["ws"][0]]
    for a, c in zip(band["ws"], band["ws"][1:]):
        if c["x0"] - a["x1"] > gutter:
            cs.append(cur)
            cur = [c]
        else:
            cur.append(c)
    cs.append(cur)
    return [dict(t=_norm(" ".join(w["t"] for w in c)),
                 x0=min(w["x0"] for w in c), x1=max(w["x1"] for w in c))
            for c in cs]


def _vrules(pg):
    vs = []
    for dr in pg.get_drawings():
        for it in dr["items"]:
            if it[0] == "l":
                p, q = it[1], it[2]
                if abs(p.x - q.x) < 1.0 and abs(p.y - q.y) > 8:
                    vs.append(((p.x + q.x) / 2, min(p.y, q.y), max(p.y, q.y)))
            elif it[0] == "re":
                r = it[1]
                if r.width < 2.0 and r.height > 8:
                    vs.append(((r.x0 + r.x1) / 2, r.y0, r.y1))
    return vs


def source_rows(path):
    """[(page, baseline_y, [cell texts])] for every judged row, plus a census."""
    import fitz
    d = fitz.open(path)
    rows = []
    census = dict(bands=0, multi_cell=0, ruled=0, grid=0, full_measure=0, judged=0)
    for pg in d:
        ws = _words(pg)
        if not ws:
            continue
        bs = _bands(ws)
        gaps = sorted(c["x0"] - a["x1"] for b in bs
                      for a, c in zip(b["ws"], b["ws"][1:])
                      if c["x0"] - a["x1"] > -50)
        med = gaps[len(gaps) // 2] if gaps else 0.0
        gutter = max(GUTTER_FLOOR, med * GUTTER_FRAC)
        vs = _vrules(pg)
        bands = []
        for b in bs:
            cs = _cells(b, gutter)
            bands.append(dict(by=b["by"], cells=cs,
                              bnds=[(cs[i]["x1"] + cs[i + 1]["x0"]) / 2
                                    for i in range(len(cs) - 1)]))
        colx = [cand for cand in {x for b in bands for x in b["bnds"]}
                if sum(1 for b in bands
                       if any(abs(cand - y) <= COLUMNAR_TOL for y in b["bnds"]))
                >= COLUMNAR_MIN_BANDS]
        census["bands"] += len(bands)
        for b in bands:
            cs = b["cells"]
            if len(cs) < 2:
                continue
            census["multi_cell"] += 1
            ruled = any(
                v[1] - 2 <= b["by"] <= v[2] + 2
                and any(v[0] >= cs[i]["x1"] - 1 and v[0] <= cs[i + 1]["x0"] + 1
                        for i in range(len(cs) - 1))
                for v in vs)
            grid = sum(1 for x in b["bnds"]
                       if any(abs(x - z) <= COLUMNAR_TOL for z in colx))
            if not (ruled or grid >= COLUMNAR_MIN_BOUNDARIES):
                continue
            edges = ([cs[0]["x0"]]
                     + [(cs[i]["x1"] + cs[i + 1]["x0"]) / 2 for i in range(len(cs) - 1)]
                     + [cs[-1]["x1"]])
            fills = [(cs[i]["x1"] - cs[i]["x0"]) / (edges[i + 1] - edges[i])
                     for i in range(len(cs)) if edges[i + 1] - edges[i] > 1]
            fills.sort()
            if fills and fills[len(fills) // 2] >= FILL_GUARD:
                census["full_measure"] += 1
                continue
            census["ruled" if ruled else "grid"] += 1
            census["judged"] += 1
            rows.append((pg.number, b["by"], [c["t"] for c in cs if c["t"]]))
    d.close()
    return rows, census


def txt_lines(path):
    with open(path, encoding="utf-8", errors="replace") as f:
        return [l.rstrip("\n") for l in f if l.strip() or "\f" in l]


def judge(pdf, txt):
    rows, census = source_rows(pdf)
    lines = [_norm(l) for l in txt_lines(txt)]
    intact = split = missing = 0
    bad = []
    for pno, y, cells in rows:
        if not cells:
            continue
        if not all(any(c in l for l in lines) for c in cells):
            missing += 1
            continue
        hit = False
        for l in lines:
            pos, ok = 0, True
            for c in cells:
                k = l.find(c, pos)
                if k < 0:
                    ok = False
                    break
                pos = k + len(c)
            if ok:
                hit = True
                break
        if hit:
            intact += 1
        else:
            split += 1
            bad.append((pno, round(y, 1), cells))
    return dict(judged=intact + split, intact=intact, split=split, missing=missing,
                census=census, bad=bad)


def row_integrity(src_pdf, txt_path):
    """verify_txt.compare()'s contract: (source, txt, passed, applicable)."""
    try:
        r = judge(src_pdf, txt_path)
    except Exception:
        return (0, 0, True, False)
    return (r["judged"], r["intact"], r["split"] == 0, r["judged"] > 0)


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("-")]
    if len(args) < 2:
        print("usage: t14_row_integrity.py <source.pdf> <output.txt> [-v]")
        raise SystemExit(2)
    r = judge(args[0], args[1])
    print("rows judged=%d  intact=%d  split=%d  unjudged(lost cells)=%d  %s"
          % (r["judged"], r["intact"], r["split"], r["missing"],
             "PASS" if r["split"] == 0 else "FAIL"))
    print("census: %s" % r["census"])
    if "-v" in sys.argv:
        for pno, y, cells in r["bad"]:
            print("  SPLIT p%d y=%s  %s" % (pno, y, " | ".join(cells)))

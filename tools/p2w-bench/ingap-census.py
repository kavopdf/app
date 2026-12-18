#!/usr/bin/env python3
"""Measure vertical gap (w:before) declared INSIDE table cells, relative to table row heights.

For every .docx: parse word/document.xml, for each TOP-LEVEL w:tbl (direct child of w:body):
  (a) rows              = count of w:tr (direct children of the tbl)
  (b) sumTrHeightTw     = sum of w:trPr/w:trHeight/@w:val
  (c) inCellParas       = count of w:p inside w:tc of that table
  (d) inGapTw           = sum of w:pPr/w:spacing/@w:before over those paragraphs
  (e) inLineTw          = sum of w:pPr/w:spacing/@w:line over those paragraphs
  (f) maxBeforeTw + column width (twips) of the cell holding that single widest w:before
Also: exactLine1 = in-cell paragraphs with w:line="1" and w:lineRule="exact".
"""
import os, sys, json, zipfile, statistics
import xml.etree.ElementTree as ET

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
OUTDIR = "/scratch/work/p2w/out"

def q(t): return W + t

def tbl_rows(tbl):
    return [c for c in tbl if c.tag == q("tr")]

def cell_paras(tbl):
    """All w:p inside any w:tc of this table (nested tables' cells included if present)."""
    out = []
    for tc in tbl.iter(q("tc")):
        out.extend(tc.iter(q("p")))
    return out

def cell_width_tw(tc, gridcols):
    tcpr = tc.find(q("tcPr"))
    if tcpr is not None:
        tcw = tcpr.find(q("tcW"))
        if tcw is not None:
            v = tcw.get(q("w"))
            if v and v.lstrip("-").isdigit():
                return int(v), "tcW"
        span = tcpr.find(q("gridSpan"))
        if span is not None:
            n = span.get(q("val"))
            if n and n.isdigit() and gridcols:
                idx = 0
                return sum(gridcols[idx:idx+int(n)]) if gridcols else None, "gridSpan"
    return None, "absent"

def measure_table(tbl, ti):
    rows = tbl_rows(tbl)
    trh = 0
    trh_missing = 0
    for r in rows:
        trpr = r.find(q("trPr"))
        val = None
        if trpr is not None:
            h = trpr.find(q("trHeight"))
            if h is not None:
                v = h.get(q("val"))
                if v and v.lstrip("-").isdigit():
                    val = int(v)
        if val is None:
            trh_missing += 1
        else:
            trh += val
    # grid columns
    grid = tbl.find(q("tblGrid"))
    gridcols = []
    if grid is not None:
        for gc in grid.findall(q("gridCol")):
            v = gc.get(q("w"))
            if v and v.lstrip("-").isdigit():
                gridcols.append(int(v))
    paras = cell_paras(tbl)
    ingap = 0
    inline = 0
    exact1 = 0
    nbefore = 0
    best = (None, None, None)  # (before, width, width_source)
    for p in paras:
        ppr = p.find(q("pPr"))
        if ppr is None:
            continue
        sp = ppr.find(q("spacing"))
        if sp is None:
            continue
        b = sp.get(q("before"))
        if b and b.lstrip("-").isdigit():
            bi = int(b)
            ingap += bi
            nbefore += 1
            if best[0] is None or bi > best[0]:
                tc = None
                for cand in tbl.iter(q("tc")):
                    if p in list(cand.iter(q("p"))):
                        tc = cand
                        break
                cw, src = cell_width_tw(tc, gridcols) if tc is not None else (None, "no-cell")
                best = (bi, cw, src)
        ln = sp.get(q("line"))
        if ln and ln.lstrip("-").isdigit():
            inline += int(ln)
            if int(ln) == 1 and sp.get(q("lineRule")) == "exact":
                exact1 += 1
    return dict(table_index=ti, rows=len(rows), trHeightTw=trh, trHeightMissing=trh_missing,
                inCellParas=len(paras), inGapTw=ingap, inGapParas=nbefore, inLineTw=inline,
                maxBeforeTw=best[0], maxBeforeCellWidthTw=best[1], maxBeforeWidthSource=best[2],
                exactLine1=exact1)

def measure_docx(path):
    with zipfile.ZipFile(path) as z:
        try:
            xml = z.read("word/document.xml")
        except KeyError:
            return None
    root = ET.fromstring(xml)
    body = root.find(q("body"))
    if body is None:
        return None
    tables = []
    ti = 0
    for child in body:
        if child.tag == q("tbl"):
            tables.append(measure_table(child, ti))
            ti += 1
    if not tables:
        return dict(doc=os.path.basename(path), tables=0, rows=0, trHeightTw=0, inCellParas=0,
                    inGapTw=0, inLineTw=0, exactLine1=0, maxBeforeTw=None,
                    maxBeforeCellWidthTw=None, per_table=[])
    agg = dict(
        doc=os.path.basename(path), tables=len(tables),
        rows=sum(t["rows"] for t in tables),
        trHeightTw=sum(t["trHeightTw"] for t in tables),
        inCellParas=sum(t["inCellParas"] for t in tables),
        inGapTw=sum(t["inGapTw"] for t in tables),
        inLineTw=sum(t["inLineTw"] for t in tables),
        exactLine1=sum(t["exactLine1"] for t in tables),
        per_table=tables,
    )
    # widest single w:before anywhere in the doc's top-level tables
    best = max(tables, key=lambda t: (t["maxBeforeTw"] if t["maxBeforeTw"] is not None else -1))
    agg["maxBeforeTw"] = best["maxBeforeTw"]
    agg["maxBeforeCellWidthTw"] = best["maxBeforeCellWidthTw"]
    agg["maxBeforeWidthSource"] = best["maxBeforeWidthSource"]
    agg["maxBeforeTable"] = best["table_index"]
    # worst single table by ratio
    wt = None
    for t in tables:
        if t["trHeightTw"] > 0:
            r = t["inGapTw"] / t["trHeightTw"]
            if wt is None or r > wt[1]:
                wt = (t["table_index"], r, t)
    agg["worstTableIndex"] = wt[0] if wt else None
    agg["worstTableRatio"] = wt[1] if wt else None
    agg["worstTable"] = wt[2] if wt else None
    return agg

def main():
    files = sorted(f for f in os.listdir(OUTDIR) if f.endswith(".docx"))
    rows = []
    for f in files:
        try:
            m = measure_docx(os.path.join(OUTDIR, f))
        except Exception as e:
            rows.append(dict(doc=f, error=str(e)))
            continue
        if m is None:
            rows.append(dict(doc=f, error="no word/document.xml or no body"))
            continue
        if m["trHeightTw"] > 0:
            m["ratio"] = m["inGapTw"] / m["trHeightTw"]
        else:
            m["ratio"] = None
        rows.append(m)
    with open("/scratch/work/ingap.json", "w") as fh:
        json.dump(rows, fh)
    ok = [r for r in rows if r.get("ratio") is not None]
    print("docs scanned      :", len(rows))
    print("errors            :", sum(1 for r in rows if r.get("error")))
    print("docs with >=1 top-level table:", sum(1 for r in rows if r.get("tables")))
    print("docs with ratio   :", len(ok))
    if ok:
        med = statistics.median([r["ratio"] for r in ok])
        print("corpus median ratio:", round(med, 4))
        print("exceed 1.0 :", sum(1 for r in ok if r["ratio"] > 1.0))
        print("exceed 2.0 :", sum(1 for r in ok if r["ratio"] > 2.0))
        print("exceed 0.5 :", sum(1 for r in ok if r["ratio"] > 0.5))
        print("exactly 0  :", sum(1 for r in ok if r["ratio"] == 0))

if __name__ == "__main__":
    main()

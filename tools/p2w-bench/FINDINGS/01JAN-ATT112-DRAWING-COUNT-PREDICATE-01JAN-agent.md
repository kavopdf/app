# ATTEMPT 112 — IS THERE A DRAWING-COUNT PREDICATE ON THE 131 DOCUMENTS THE SPACER-AUTO ARM MOVED?

**predicate: drawing count <= 14 admits 145 documents of 244 (63 of the 131 the arm moved, 26 of the 45 solo-18_displacement), includes the gainers: yes — but it also admits 6 of the 22 losers, so it does NOT separate them. No N does: the only threshold that excludes every loser is N = 0 (16 of 244, 2 of the 131, 1 of the 45), which drops 68_journal_wide_table_spanning and keeps only 362_price_list_dense — the narrowing attempt 114 already landed.**

---

## 0. What was measured, and how

Read-only. No file in the clone was modified; nothing was committed or pushed; Drive and Google were
not called. The engine was compiled **out of tree** (`/scratch/work/out`, libs in `/scratch/work/libs`)
from the clone's `app/src/main/java/com/kavopdf/app/engine` at HEAD, and the 244 PDFs were converted
with `ConvertOne` into `/scratch/work/docx-out` (244/244 `.docx`, 0 failures, 0 unreadable archives).
`tools/p2w-bench/build-engine.sh` itself was not run, because it compiles into the clone and its
`trace.py` appends to `tools/p2w-bench/TRACE.md`; the two downloads it wraps
(`tools/p2w-bench/jdk-fetch.sh`, `tools/p2w-bench/corpus-fetch.sh`) were run verbatim.

Provenance checks:

* `corpus-fetch.sh`: "corpus: 244 PDFs, 244 scored in RANKING.csv, 0 missing".
* **188 of 244 stored `docxml` sha256 values in `benchmarks/gverify/*.json` reproduce byte-for-byte
  from this build.** The other 56 are records stamped by other engines (the store carries
  151 + 25 + 12 + 11 + 9 records on five different engine stamps), so they cannot corroborate this
  build either way.
* **The arm-moved set reproduces exactly.** A spacer whose declared gap (`w:before + w:line`)
  exceeds 27 tw is one the attempt-112 arm rewrote. Documents with at least one such spacer:
  **131** — the same 131 `word/document.xml` files the attempt-112 record says moved. Documents
  carrying any table spacer at all: also 131, i.e. every spacer in the corpus is one the arm touched.
* Stored verdicts: **45 documents whose only failing check is `18_displacement`**, and 47 Google-clean
  documents (46 -> 47 after attempt 114 landed).

Two definitions used throughout:

* **drawing count** = `word/document.xml.count("<w:drawing") + word/document.xml.count("<w:pict")`.
  `<w:pict>` occurs **0** times in all 244 documents, so the count is entirely `<w:drawing`.
* **table spacer** = an empty `<w:p>` whose `pPr` carries `<w:rPr><w:sz w:val="2"/></w:rPr>`,
  immediately followed by `<w:tbl>` (the emitter at `DocxWriter.java` ~10670-10700, in all three of
  its emitted forms: exact-hairline, folded, and the attempt-112/114 auto form).

## 1. The answer

**No.** A predicate `drawing count <= N` cannot admit both gainers of attempt 112 and exclude its
22 losers, because the losers are not on the other side of the gainers in drawing count — they
overlap them.

    gainers   362_price_list_dense 0 drawings, 68_journal_wide_table_spanning 14 drawings
    losers    boq-tender-bill-of-quantities 3, table-with-merged-cells 3, purchase-order 5,
              script-devanagari-heavy-08 8, two-tables-stacked-with-no-gap 8, script-tamil-01 10,
              insurance-policy-schedule 16, gst-invoice-multipage-item-table 18,
              393_spectrum_peak_table 21, 374_org_chart 24, ... up to 375_attendance_register 456

The minimum over the **full** 22-loser list is **3 drawings**, not 24. The 24 in the attempt-112 note
was the minimum over the ten losers whose counts it printed; the other twelve were not printed and
six of them carry 3, 3, 5, 8, 8 and 10 drawings. Those six are exactly the documents a
"drawings <= 14" predicate would let through alongside 68_journal_wide_table_spanning.

Only `drawings == 0` excludes every one of the 22 losers — and it excludes 68_journal_wide_table_spanning
(14 drawings) too, which is why attempt 114's zero-drawing scope moved 2 documents and gained 1 clean.

### Threshold sweep

| predicate | admitted of 244 | admitted of 131 arm-moved | admitted of 45 solo-18 | gainers admitted | losers admitted |
|---|---|---|---|---|---|
| drawings <= 0 | 16 | 2 | 1 | 1/2 | 0/22 |
| drawings <= 1 | 30 | 5 | 3 | 1/2 | 0/22 |
| drawings <= 2 | 62 | 17 | 11 | 1/2 | 0/22 |
| drawings <= 3 | 72 | 21 | 13 | 1/2 | 2/22 |
| drawings <= 4 | 83 | 25 | 15 | 1/2 | 2/22 |
| drawings <= 5 | 93 | 31 | 20 | 1/2 | 3/22 |
| drawings <= 8 | 109 | 38 | 22 | 1/2 | 5/22 |
| drawings <= 10 | 123 | 47 | 25 | 1/2 | 6/22 |
| drawings <= 14 | 145 | 63 | 26 | 2/2 | 6/22 |
| drawings <= 15 | 150 | 68 | 28 | 2/2 | 6/22 |
| drawings <= 16 | 155 | 72 | 29 | 2/2 | 7/22 |
| drawings <= 18 | 160 | 76 | 30 | 2/2 | 8/22 |
| drawings <= 21 | 170 | 83 | 33 | 2/2 | 9/22 |
| drawings <= 23 | 174 | 87 | 34 | 2/2 | 9/22 |
| drawings <= 24 | 176 | 88 | 35 | 2/2 | 10/22 |

Read the table from the right: at every N that admits both gainers (N >= 14) at least 6 losers are
admitted; at every N that admits no loser (N <= 2) at most 1 gainer is admitted.

## 2. The 22 losers and the 2 gainers, with their drawing counts

| document | check lost | drawings | `wps:wsp` shapes | `pic:pic` images | arm-moved (spacer gap > 27 tw) | in the 45 solo-18 |
|---|---|---|---|---|---|---|
| boq-tender-bill-of-quantities | 59_shape_anchor | 3 | 3 | 0 | yes | no |
| table-with-merged-cells | 59_shape_anchor | 3 | 3 | 0 | yes | yes |
| purchase-order | 59_shape_anchor | 5 | 5 | 0 | yes | yes |
| script-devanagari-heavy-08 | 25_invisible_text | 8 | 8 | 0 | yes | no |
| two-tables-stacked-with-no-gap | 59_shape_anchor | 8 | 8 | 0 | yes | yes |
| script-tamil-01 | 25_invisible_text | 10 | 10 | 0 | yes | no |
| insurance-policy-schedule | 59_shape_anchor | 16 | 16 | 0 | yes | yes |
| gst-invoice-multipage-item-table | 59_shape_anchor | 18 | 18 | 0 | yes | no |
| 393_spectrum_peak_table | 59_shape_anchor | 21 | 20 | 1 | yes | yes |
| 374_org_chart | 59_shape_anchor | 24 | 24 | 0 | yes | yes |
| bus-timetable-station-left-times-right | 46_text_crossing_rule | 36 | 36 | 0 | yes | yes |
| 342_packing_list | 59_shape_anchor | 37 | 37 | 0 | yes | yes |
| price-list-right-aligned-amounts | 47_margins | 42 | 42 | 0 | yes | yes |
| 344_customs_declaration | 59_shape_anchor | 58 | 58 | 0 | yes | no |
| 325_demat_holdings_statement | 59_shape_anchor | 74 | 74 | 0 | yes | yes |
| 322_mutual_fund_factsheet | 59_shape_anchor | 77 | 77 | 0 | yes | no |
| 314_tender_rfp_boq | 59_shape_anchor | 79 | 79 | 0 | yes | no |
| 404_sudoku_grid | 59_shape_anchor | 81 | 81 | 0 | yes | no |
| 326_itr_computation | 59_shape_anchor | 88 | 88 | 0 | yes | no |
| 306_clinical_protocol_synopsis | 59_shape_anchor | 95 | 95 | 0 | yes | yes |
| 390_wide_data_appendix | 59_shape_anchor | 400 | 400 | 0 | yes | no |
| 375_attendance_register | 59_shape_anchor | 456 | 456 | 0 | yes | no |

**Gainers:**

| document | drawings | `wps:wsp` | `pic:pic` | arm-moved | solo-18 |
|---|---|---|---|---|---|
| 362_price_list_dense | 0 | 0 | 0 | yes | no |
| 68_journal_wide_table_spanning | 14 | 14 | 0 | yes | no |

No second axis rescues the predicate on this evidence: in all 244 documents `<w:pict>` is 0 and
`<wp:inline>` is 0, and in the two gainers and in 21 of the 22 losers every `<w:drawing>` is a
`<wps:wsp>` shape inside a `<wp:anchor>` — the same construct that `59_shape_anchor` compares.
`68_journal_wide_table_spanning`'s 14 drawings are 14 anchored shapes, indistinguishable in kind
from the 3 anchored shapes of `boq-tender-bill-of-quantities`; only the number differs.

## 3. The histograms

### (a) All 244 documents

| drawings (`<w:drawing` + `<w:pict`) | documents |
|---|---|
| 0 | 16 |
| 1 | 14 |
| 2 | 32 |
| 3 | 10 |
| 4 | 11 |
| 5 | 10 |
| 6 | 10 |
| 7 | 3 |
| 8 | 3 |
| 9 | 4 |
| 10 | 10 |
| 11 | 6 |
| 12 | 5 |
| 13 | 5 |
| 14 | 6 |
| 15 | 5 |
| 16 | 5 |
| 17 | 1 |
| 18 | 4 |
| 19 | 3 |
| 20 | 2 |
| 21 | 5 |
| 22 | 2 |
| 23 | 2 |
| 24 | 2 |
| 25 | 3 |
| 26 | 2 |
| 30 | 1 |
| 32 | 2 |
| 33 | 1 |
| 34 | 1 |
| 36 | 2 |
| 37 | 1 |
| 39 | 2 |
| 41 | 1 |
| 42 | 4 |
| 43 | 1 |
| 44 | 2 |
| 45 | 1 |
| 46 | 2 |
| 48 | 1 |
| 49 | 1 |
| 51 | 1 |
| 52 | 1 |
| 56 | 1 |
| 58 | 2 |
| 59 | 1 |
| 62 | 1 |
| 64 | 1 |
| 65 | 2 |
| 70 | 2 |
| 74 | 2 |
| 75 | 1 |
| 76 | 1 |
| 77 | 1 |
| 79 | 1 |
| 80 | 1 |
| 81 | 2 |
| 85 | 1 |
| 88 | 1 |
| 91 | 1 |
| 95 | 1 |
| 108 | 1 |
| 110 | 1 |
| 115 | 1 |
| 132 | 1 |
| 144 | 1 |
| 169 | 1 |
| 276 | 1 |
| 301 | 1 |
| 381 | 1 |
| 400 | 1 |
| 456 | 1 |
| 499 | 1 |
| 1483 | 1 |
| 2565 | 1 |
| 2568 | 1 |
| **total** | **244** |

### (b) The documents that carry a table spacer (= the 131 the arm moved)

| drawings (`<w:drawing` + `<w:pict`) | documents |
|---|---|
| 0 | 2 |
| 1 | 3 |
| 2 | 12 |
| 3 | 4 |
| 4 | 4 |
| 5 | 6 |
| 6 | 5 |
| 8 | 2 |
| 9 | 2 |
| 10 | 7 |
| 11 | 4 |
| 12 | 3 |
| 13 | 4 |
| 14 | 5 |
| 15 | 5 |
| 16 | 4 |
| 17 | 1 |
| 18 | 3 |
| 19 | 3 |
| 20 | 2 |
| 21 | 2 |
| 22 | 2 |
| 23 | 2 |
| 24 | 1 |
| 25 | 1 |
| 26 | 1 |
| 36 | 2 |
| 37 | 1 |
| 42 | 3 |
| 43 | 1 |
| 44 | 1 |
| 45 | 1 |
| 46 | 1 |
| 48 | 1 |
| 49 | 1 |
| 51 | 1 |
| 52 | 1 |
| 56 | 1 |
| 58 | 2 |
| 64 | 1 |
| 65 | 1 |
| 70 | 1 |
| 74 | 1 |
| 75 | 1 |
| 77 | 1 |
| 79 | 1 |
| 80 | 1 |
| 81 | 1 |
| 88 | 1 |
| 95 | 1 |
| 108 | 1 |
| 110 | 1 |
| 115 | 1 |
| 132 | 1 |
| 169 | 1 |
| 276 | 1 |
| 301 | 1 |
| 400 | 1 |
| 456 | 1 |
| 499 | 1 |
| 1483 | 1 |
| 2565 | 1 |
| 2568 | 1 |
| **total** | **131** |

### (c) The 45 solo-18_displacement documents

| drawings (`<w:drawing` + `<w:pict`) | documents |
|---|---|
| 0 | 1 |
| 1 | 2 |
| 2 | 8 |
| 3 | 2 |
| 4 | 2 |
| 5 | 5 |
| 6 | 1 |
| 8 | 1 |
| 9 | 2 |
| 10 | 1 |
| 13 | 1 |
| 15 | 2 |
| 16 | 1 |
| 17 | 1 |
| 19 | 1 |
| 21 | 2 |
| 23 | 1 |
| 24 | 1 |
| 36 | 1 |
| 37 | 1 |
| 42 | 1 |
| 48 | 1 |
| 49 | 1 |
| 74 | 1 |
| 80 | 1 |
| 95 | 1 |
| 108 | 1 |
| 301 | 1 |
| **total** | **45** |

## 4. The code

Run from `/scratch/work`, after building the engine out of tree and converting the corpus.

```python
#!/usr/bin/env python3
"""Attempt-112 drawing-count predicate measurement. Read-only over the clone."""
import glob, json, os, re, zipfile, collections, sys

DOCX = "/scratch/work/docx-out"
CS = "/scratch/work/CS"
GVERIFY = os.path.join(CS, "benchmarks", "gverify")

# The spacer the engine emits: an empty <w:p> whose pPr carries <w:rPr><w:sz w:val="2"/></w:rPr>,
# immediately before a <w:tbl>. Both the pre-arm (exact) and post-arm (auto) forms match.
SPACER = re.compile(
    r'<w:p><w:pPr>(?:(?!</w:p>).)*?<w:rPr><w:sz w:val="2"/></w:rPr></w:pPr></w:p>'
    r'(?=<w:tbl>)', re.S)
BEFORE = re.compile(r'w:before="(\d+)"')
LINE = re.compile(r'w:line="(\d+)"')

docs = sorted(os.path.basename(p)[:-5] for p in glob.glob(os.path.join(DOCX, "*.docx")))
rows = {}
for d in docs:
    with zipfile.ZipFile(os.path.join(DOCX, d + ".docx")) as z:
        xml = z.read("word/document.xml").decode("utf-8", "replace")
    nd = xml.count("<w:drawing")
    npict = xml.count("<w:pict")
    spacers = SPACER.findall(xml)
    gaps = []
    for s in spacers:
        b = BEFORE.search(s)
        l = LINE.search(s)
        gaps.append((int(b.group(1)) if b else 0) + (int(l.group(1)) if l else 0))
    # attempt 112 rewrote a spacer only when its gap (spacerTw) exceeded SPACER_AUTO_LINE_TW = 27
    moved = any(g > 27 for g in gaps)
    rows[d] = dict(drawings=nd, pict=npict, shp=nd + npict,
                   spacers=len(spacers), gaps=gaps, moved112=moved)

# solo-18_displacement documents from the stored Google verdicts
solo18 = []
clean = []
for p in sorted(glob.glob(os.path.join(GVERIFY, "*.json"))):
    r = json.load(open(p))
    f = r.get("failed") or []
    if f == ["18_displacement"]:
        solo18.append(r["name"])
    if not f:
        clean.append(r["name"])

json.dump(rows, open("/scratch/work/drawcounts.json", "w"), indent=1)
json.dump({"solo18": solo18, "clean": clean}, open("/scratch/work/solo18.json", "w"), indent=1)

print("documents with a .docx:", len(rows))
print("total with <w:drawing + <w:pict > 0:", sum(1 for r in rows.values() if r["shp"]))
print("documents the attempt-112 arm would rewrite (spacer gap > 27 tw):",
      sum(1 for r in rows.values() if r["moved112"]))
print("documents with any table spacer:", sum(1 for r in rows.values() if r["spacers"]))
print("solo-18_displacement:", len(solo18), " google clean:", len(clean))


def hist(names, key="shp", label=""):
    c = collections.Counter(rows[n][key] for n in names)
    print("\n== %s (%d documents) ==" % (label, len(names)))
    for k in sorted(c):
        print("  %4d drawings : %3d" % (k, c[k]))
    return c


allnames = list(rows)
moved = [n for n in allnames if rows[n]["moved112"]]
spacer_any = [n for n in allnames if rows[n]["spacers"]]
hist(allnames, "shp", "all 244")
hist(moved, "shp", "the 131 documents the arm rewrote")
hist(spacer_any, "shp", "documents carrying a table spacer")
hist(solo18, "shp", "the 45 solo-18_displacement documents")

for N in (0, 2, 4, 14, 15, 20, 23, 24):
    print("shp <= %-3d : all=%3d  moved=%3d  solo18=%3d  (of 244/131/45)"
          % (N, sum(1 for n in allnames if rows[n]["shp"] <= N),
             sum(1 for n in moved if rows[n]["shp"] <= N),
             sum(1 for n in solo18 if rows[n]["shp"] <= N)))

print("\n== named losers of attempt 112 (from ATTEMPTS.json) ==")
named = {"306_clinical_protocol_synopsis": 95, "314_": 79, "322_mutual_fund_factsheet": 77,
         "325_demat_": 74, "326_": 88, "342_": 37, "344_": 58, "374_org_chart": 24,
         "375_": 456, "390_wide_data_appendix": 400}
for n in allnames:
    if any(n.startswith(p) for p in named):
        print("  %-45s drawings=%4d pict=%d stated=%s"
              % (n, rows[n]["shp"], rows[n]["pict"], named.get(n, "")))

print("\n== gainers of attempt 112 ==")
for n in ("362_price_list_dense", "68_journal_wide_table_spanning"):
    if n in rows:
        print("  %-35s drawings=%d pict=%d moved112=%s spacers=%d"
              % (n, rows[n]["shp"], rows[n]["pict"], rows[n]["moved112"], rows[n]["spacers"]))

print("\n== moved documents with 1..23 drawings (the band between the gainers and the losers) ==")
for n in moved:
    if 1 <= rows[n]["shp"] <= 23:
        print("  %-45s drawings=%d  solo18=%s" % (n, rows[n]["shp"], n in solo18))

```

Supporting counts (shapes vs images), run the same way:

```python
import json, zipfile, os
rows = json.load(open('/scratch/work/drawcounts.json'))
ex = {}
for d in rows:
    with zipfile.ZipFile(os.path.join('/scratch/work/docx-out', d + '.docx')) as z:
        xml = z.read('word/document.xml').decode('utf-8', 'replace')
    ex[d] = dict(wsp=xml.count('<wps:wsp'), anchor=xml.count('<wp:anchor'),
                 inline=xml.count('<wp:inline'), pic=xml.count('<pic:pic'),
                 txtbox=xml.count('txbxContent'))
json.dump(ex, open('/scratch/work/shapecounts.json', 'w'))
```

## 5. Limits of this measurement

* The drawing counts are a property of the `.docx` this tree emits. The attempt-112 arm changed only
  the spacer paragraph's `w:spacing` attributes; it cannot add or remove a `<w:drawing>`, so the
  counts are the same before and after that arm. Not re-measured on the arm build itself.
* The per-document Google outcomes of attempt 112 are taken from
  `FINDINGS/01JAN-ATT112-SPACER-AUTO-LINE-REFUTED-ON-59_shape_anchor-01JAN-fixer.md` §3 and
  `tools/p2w-bench/ATTEMPTS.json` (2027-01-01 08:57); that measurement was not re-run here (it needs
  Drive/Google, which this task forbids).
* Whether some *other* docx-visible predicate separates the 22 losers from the 2 gainers is **not
  measured** here. This finding is about the drawing-count predicate only.
* `Google clean 47` and `solo-18 = 45` are read from the stored verdicts as they stand in the clone.

## Open questions

None for the question asked. The one thing a follow-up would need is a docx-visible property that
actually distinguishes `68_journal_wide_table_spanning`'s 14 anchored shapes from
`boq-tender-bill-of-quantities`'s 3 — the drawing count does not.

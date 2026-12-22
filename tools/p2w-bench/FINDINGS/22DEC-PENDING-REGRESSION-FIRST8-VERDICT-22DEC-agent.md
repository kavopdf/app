# THE FIRST 8 `[regression]` ROWS — DAMAGE OR INSTRUMENT? — 22 Dec 2026

**Question.** Are the `[regression]` rows at the top of `python3 tools/p2w-bench/pending.py` real
damage to the documents, or artifacts of the measurement? If instrument: name the exact code path and
the exact minimal change that stops a rise being reported on bytes that did not change.

**Verdict in one line.** The rows split, and the reason they cannot be told apart is one function:
`pending.py::_regressions()` compares the `share5` **column** of two CSV files and nothing else — not
the bytes each number was measured on, not the instrument that produced it. **1 of the 8 is the
instrument outright, 2 more are instrument in part (one of them 87 % instrument), 1 is undecidable
from the committed record, and 4 are byte-driven movements that the row's own text mis-describes**
(the row says "better on 15 Nov" when the number it compares against was written on 3 Dec).

Everything below is read out of the tree or out of git history. No engine was run, nothing was
converted, nothing was pushed, and no file under `tools/p2w-bench/` was modified.

- clone: `git clone https://github.com/kavopdf/app`, full history (14,357 commits after
  `pending.py`'s own deepen), HEAD `05ab33dce`, tree engine `bd92cc904b0c3beb`.
- `python3 tools/p2w-bench/pending.py` → `PENDING (185)`; **123** rows of kind `regression`,
  36 `open`, 7 `regression-proxy`, the rest defect groups.

---

## 1. The first 20 rows, with kind and reported number

Reported number = the `share5` line the row prints (baseline → current, delta).

| # | kind | document | reported |
|--:|:--|:--|:--|
| 1 | **regression** | `02_stamp_rotated_15deg_upleft` | share5 0.00 → 0.17 (+0.17) |
| 2 | open | `table-across-page-break-repeated-header` | no share5 — Google fails 3 checks |
| 3 | **regression** | `script-tamil-01` | share5 4.04 → 71.03 (+66.99) |
| 4 | **regression** | `table-of-contents-dot-leaders` | share5 10.72 → 63.93 (+53.21) |
| 5 | **regression** | `legal-pleading-us-01` | share5 0.00 → 44.10 (+44.10) |
| 6 | **regression** | `gst-invoice-horizontal-rules-only` | share5 6.72 → 46.21 (+39.49) |
| 7 | **regression** | `text-held-twice-shadow-text` | share5 34.33 → 56.12 (+21.79) |
| 8 | **regression** | `script-mixed-indian-07` | share5 2.80 → 13.37 (+10.57) |
| 9 | **regression** | `script-kannada-05` | share5 5.23 → 8.97 (+3.74) |
| 10 | open | `table-inside-two-column-page` | Google fails 2 checks |
| 11 | open | `script-malayalam-06` | Google fails 5 checks |
| 12 | open | `script-telugu-03` | Google fails 6 checks |
| 13 | open | `two-tables-stacked-with-no-gap` | Google fails 1 check |
| 14 | open | `script-devanagari-heavy-08` | Google fails 7 checks |
| 15 | open | `table-with-merged-cells` | Google fails 1 check |
| 16 | open | `table-with-rotated-header` | Google fails 5 checks |
| 17 | open | `script-gujarati-04` | Google fails 10 checks |
| 18 | open | `311_fir_police_form` | Google fails 5 checks |
| 19 | **regression** | `332_bom_on_drawing` | share5 0.00 → 10.67 (+10.67) |
| 20 | **regression** | `itr-computation-with-slab-table` | share5 68.82 → 77.77 (+8.95) |

**The brief's premise is wrong at HEAD.** The first 32 rows are *not* all `[regression]`: row 2 and
rows 10–18 are `[open]`, interleaved because the list is ordered by a skip/attempt rule, not by kind.
The first 8 rows of kind `regression` are therefore rows **1, 3, 4, 5, 6, 7, 8, 9** — those are the
eight below. Row 2 (`table-across-page-break-repeated-header`) carries no `share5` at all and is out
of scope by construction.

---

## 2. The 8 rows: did the bytes change, and what moved the number

"Bytes" = `sha256(word/document.xml)`, the same quantity `corpus-changed.py::_sha`,
`gverify._record_docxml`, `regress.moved_vs_head()` and `DOCX-HASHES.json` all use. Three independent
byte records were read: the committed manifest `benchmarks/DOCX-HASHES.json` (31 commits, first
**24 Nov**), the `docxml` field of every Google verdict in `benchmarks/gverify/*.json` (first **16
Dec**, when the field was introduced by `ac625193c`), and `benchmarks/gverify-stage/*.docx` (the
tree's own build, committed 21 Dec — 18 of 19 hash **equal** to the manifest, so the manifest does
describe the bytes this build emits).

| # | document | reported | bytes changed since the baseline row? | what moved the number | verdict |
|--:|:--|:--|:--|:--|:--|
| 1 | `02_stamp_rotated_15deg_upleft` | +0.17 | **not decidable from the record** (15 Nov bytes never committed); today = `676fbcc48ed7` (since 20 Dec) | sub-tolerance pixel arithmetic — the rise is confined to the 1–3 px bands | **INSTRUMENT** |
| 3 | `script-tamil-01` | +66.99 | **CHANGED** (today `59523a2d7b92`; value oscillates 4.04 ↔ 75.64 with the page-count lever landing and being reverted) | a real, whole-page line-pitch displacement | **BYTE-DRIVEN** (not instrument) |
| 4 | `table-of-contents-dot-leaders` | +53.21 | **CHANGED** (`ad07e0d98173` 24 Nov → `d5432437450e` 25 Nov → `4ab254dfcbb9` today) | real displacement; note the table also held **4.97** on 19 Nov, i.e. better than the "baseline" 10.72 | **BYTE-DRIVEN** |
| 5 | `legal-pleading-us-01` | +44.10 | **not decidable** — no byte record before 16 Dec (`2a0c8d153713` = today) | unknown; baseline row was written **3 Dec**, not 15 Nov | **UNDECIDABLE** |
| 6 | `gst-invoice-horizontal-rules-only` | +39.49 | **CHANGED** (`f53c84cf1a4b` 24 Nov → … → `26f5fccc806f` 18 Dec) | real: Google's failing count went **6 → 9** at the 19 Dec byte change (8 → 9 over the whole record) | **BYTE-DRIVEN, and damage** |
| 7 | `text-held-twice-shadow-text` | +21.79 | **CHANGED** (`dabda88c54ba` 24 Nov → `bdc584fc02fa` 25 Nov → `203040b05704` 25 Nov → `b15cc05c0004` 29 Nov → `9a8df15cf2a8` today) | real: flat-high curve, median 32.64 pt, p90 82.56 pt | **BYTE-DRIVEN** |
| 8 | `script-mixed-indian-07` | +10.57 | **CHANGED** (`cfe3e6e2b43e` → `c46c049fd738` 19 Dec) — **but 2.80 → 6.39 of the rise is on IDENTICAL bytes** | 34 % renderer (identical bytes), 66 % the 19 Dec byte change | **PART INSTRUMENT** |
| 9 | `script-kannada-05` | +3.74 | **CHANGED** (`628195d9c830` → `c4c712cb9ce1` 19 Dec) — **but 5.23 → 8.47 of the rise is on IDENTICAL bytes** | 87 % renderer (identical bytes); the last +0.50 sits on the byte change | **INSTRUMENT, substantially** |

Two supporting measurements, both committed, both already in the repo:

* `benchmarks/RENDERER-REBASELINE.json` (10 Dec) lists `script-mixed-indian-07` committed **2.80** →
  this pod **6.39** and `script-kannada-05` committed **5.23** → this pod **8.47**, each with the
  attribution *"not touched by the engine change — identical .docx bytes, so the movement is the
  renderer alone"*. Those are exactly rows 8 and 9's first three points of rise.
* `ae5659db0` (20 Dec, whole corpus re-scored, 224 rows rewritten) reports *"4 rows move up on
  byte-identical .docx (scan-form-shadow-06 0.84→0.90, scan-tilted-08 0.17→0.23,
  scan-form-clean-05 1.06→1.39, hand-note-ruled-01 13.88→14.23): printed as UNCHANGED-BYTES,
  instrument drift between two LibreOffice runs"*. **The instrument's own repeatability band is
  0.06–0.35 share points.** Row 1's whole +0.17 is inside it.

**The numbers are not stale, which rules cause (c) out.** `RANKING.csv` was re-scored whole-corpus on
20 Dec at `ae5659db0`; all eight values are byte-for-byte the same before and after that pass
(`50b05f463` → `ae5659db0`: 0.17 / 71.03 / 63.93 / 44.10 / 46.21 / 56.12 / 13.37 / 8.97, unchanged).
A fresh measurement of today's bytes reproduces every number the row prints. **Cause (c) — a stale
verdict compared to a fresh one — is refuted for all eight rows by measurement.**

**The source PDF is not recorded anywhere, so cause (b) can be neither confirmed nor excluded.**
`p2w.py::_reuse_key()` puts the source PDF in the key (`{"docx":…, "pdf":…, "instrument":…}`), and
`rank()` throws that key away when it writes the table — `RANKING.csv` has no `pdf` column. A change
of source PDF would be invisible in every number this pipeline reports. I found no evidence that any
source PDF changed (the corpus is unpacked from the fixed `corpus-v1` release zips); this is a gap in
the record, not a finding.

---

## 3. The cause: the exact code path

### 3a. The comparison has no byte term and no instrument term

`tools/p2w-bench/pending.py:532–560`:

```python
REGRESSION_MIN = 0.0
RANKING = os.path.join(ROOT, "benchmarks", "RANKING.csv")
BASELINE = os.path.join(ROOT, "benchmarks", "RANKING-BASELINE.csv")


def _regressions():
    """Documents worse than the 15 Nov baseline on share5, worst first."""
    import csv
    try:
        cur = {r.get("document"): r for r in csv.DictReader(open(RANKING, encoding="utf-8"))}
        base = {r.get("document"): r for r in csv.DictReader(open(BASELINE, encoding="utf-8"))}
    except Exception:
        return []
    ...
    for name in cur:
        if name not in base:
            continue
        b, c = _f(base[name].get("share5")), _f(cur[name].get("share5"))
        if c - b > REGRESSION_MIN:      # strictly greater: unchanged is not a regression
            out.append({"doc": name, "before": b, "after": c, "delta": c - b})
```

That is the whole detector. Two `float()`s out of two CSV columns. **`_regressions()` never asks
which bytes either number was measured on, or which instrument made it.**

### 3b. The two tables were made by two different instruments, and the repo already says so

Measured on this clone:

```
RANKING.csv           244 rows, 243 stamped renderer=lo-7.4.7.2-c2cb43f9c758a342
RANKING-BASELINE.csv  244 rows, NO renderer column at all (16 columns, none of them `renderer`)
sha256(benchmarks/p2w.py) at ed9fa2b52 (the commit that wrote the baseline rows) = 451384430237aafb
sha256(benchmarks/p2w.py) at HEAD                                              = 4b4f0f9f1cd99cbf
```

`benchmarks/RENDERER-REBASELINE.json` names the boundary in its own words: *"The committed table
carried no renderer column: it was measured by a LibreOffice build nobody recorded."* And
`p2w.py::_instrument_key()` — the pipeline's own definition of "same instrument" — is
`sha256(p2w.py's own bytes + mode + renderer)`, which is by construction different for the two
tables (44,006 bytes then, 137,129 now). So **cause (a): a changed measurement-instrument version,
compared as if it were a change in the document.** It is not a subtle one — the two files are the
output of two different programs and two different renderers, and the detector treats them as
replicates.

The same file carries the proof that the comparison can manufacture regressions out of nothing —
commit `ed9fa2b52`, *"the round baseline was the 16 Nov engine, so the report claimed 42 regressions
that did not exist"*:

```
WHAT IT PRINTED, before this commit:
    docs improved total : 69 of 212  (42 regressed, 101 unchanged)
WHAT IS TRUE:
    docs improved total : 0 of 212  (0 regressed, 212 unchanged)
...
A report that says forty-two documents regressed when none did is worse than no report
```

That commit fixed `report.py` and left `pending.py` doing the same thing with a different pair of
files.

### 3c. The rule that would have caught it already exists — twice — and `pending.py` uses neither

`tools/p2w-bench/regress.py:1103` `unchanged_bytes_set()`:

> *"A document whose bytes this change did not touch cannot have been made worse by this change; the
> movement is the instrument between two LibreOffice runs, which `benchmarks/RENDERER-REBASELINE.json`
> already has a record for."*
> …
> *"3. Every excused row is PRINTED, with both numbers and the word UNCHANGED-BYTES. An unchanged
> document that moves is evidence about the instrument and it stays visible; the point is that it
> cannot block a change it cannot have caused."*

`benchmarks/p2w.py:863` `_reuse_key()` / `:882` `_reusable()`:

```python
    k = {"docx": _docx_key(dx) if os.path.exists(dx) else None,
         "pdf": _pdf_key(p), "instrument": _instrument_key()}
...
def _reusable(b, key=None):
    """True when DIST/<b>.json is a measurement of exactly these bytes by exactly this instrument."""
    ...
    return d.get("key") == key
```

`p2w.py::run()` stores that key on every result (`r["key"]=_k`), and `p2w.py::rank()` then drops it:

```python
2242:    cols=['rank','document','signature','problem','share1',...,'font_share','renderer']
...
2276:        for i,x in enumerate(r,1):
2277:            w.writerow([i,x['doc'][:-5],x['signature'],x['problem'],x['share1'],...
2288:                        '' if x.get('font_share') is None else '%.2f'%x['font_share'],
2289:                        _soffice_stamp(),
```

`x` is the DIST json, so `x['key']['docx']` is **already in hand** at the moment the row is written —
and the 22-column table that `pending.py` reads has no column for it. The measurement exists; the
table discards it; the detector therefore cannot see it.

### 3d. Where the row's sentence comes from

`tools/p2w-bench/pending.py:1081–1085`:

```python
        _dirty_in_google.append({
            "kind": "regression", "who": _rg["doc"],
            "what": "share5 %.2f -> %.2f (+%.2f). Restore it to baseline, or prove the rise is the "
                    "baseline's error." % (_rg["before"], _rg["after"], _rg["delta"]),
            "why": "this document was better on 15 Nov - a commit since then made it worse"})
```

The sentence is generated from the delta alone. For four of these eight rows it is also **false on
the record**: `RANKING-BASELINE.csv` gained `script-tamil-01`, `legal-pleading-us-01`,
`script-mixed-indian-07` and `script-kannada-05` in `3a2292157` on **2026-12-03T02:55** ("ranking: 22
naye documents ke score, baseline ke saath"), so the number they are compared against was measured on
3 December, not 15 November.

### 3e. Why row 1 is instrument, in one line of its own numbers

`RANKING-BASELINE.csv` vs `RANKING.csv`, `02_stamp_rotated_15deg_upleft`:

```
                share1  share2  share3  share5  share10   median_pt  p90_pt  max_pt  signature
baseline         1.18    0.23    0.01    0.00    0.00       0.96     1.44    2.88   clean
HEAD             6.42    2.70    1.36    0.17    0.00       0.96     1.92    2.88   clean
```

`max_pt` **2.88 = 2.88**, `median_pt` **0.96 = 0.96**, `signature` clean on both, `text_recall` 100 on
both, one page on both. Nothing moved further than 2.88 pt on either measurement; the entire rise is
mass appearing in the 1–3 px bands and vanishing again by 10 px — the signature of pixel-distance
arithmetic, not of a document. `GOOGLE-EXACT-LINEBOX-IS-2.29X-ITS-ASK-22DEC-fixer.md` measured the
same row independently and put it the same way: *"0.17 % of the ink moved past a 5 px window; nothing
moved 0.17 pt."*

The arithmetic that changed is in `benchmarks/p2w.py::edt()`. Before `ba85f81cc` (25 Nov) the
no-scipy path was a dilate-and-stop ladder, which is the **Chebyshev** distance, not the Euclidean
one — the commit that replaced it says so in its own docstring: *"The old fallback dilated the mask
by r and stopped at the first r that touched, which is the CHEBYSHEV distance, not the Euclidean one
… Whether the gate passed therefore depended on whether scipy happened to import at that moment."*
Chebyshev ≤ Euclidean, so a page scored on the ladder has **fewer** pixels past any threshold than
the same page scored on the exact transform: every document's `share5` can only go **up** when the
fallback was replaced, with no byte changing. Which path made the 15 Nov baseline cannot be decided
from the tree (the instrument was never stamped then — that is the same unrecorded-renderer hole),
so I state this as the mechanism and not as a closed attribution; the one-command test is in §6.

---

## 4. Proposed minimal change — a proposal, not applied

Three hunks in two files. Nothing is suppressed: a row that closes as instrument is still listed,
still printed with both numbers, and is closed by a **measurement** (a re-baseline of the baseline's
own bytes on today's instrument), which is the pipeline's rule.

**Hunk 1 — `benchmarks/p2w.py::rank()`, line 2242–2244 (the table gains the byte it measured).**

```diff
     cols=['rank','document','signature','problem','share1','share2','share3','share5','share10',
           'median_pt','p90_pt','max_pt','text_recall','chars_missing','worst_page','pages',
-          'colour_share','coloured_px','tone_share','order_share','font_share','renderer']
+          'colour_share','coloured_px','tone_share','order_share','font_share','renderer','docx']
```

and line 2288–2289, the row body (`x` is the DIST json, whose `key` `run()` already wrote):

```diff
                         '' if x.get('font_share') is None else '%.2f'%x['font_share'],
                         _soffice_stamp(),
+                        (x.get('key') or {}).get('docx') or '',
```

and the MEASURE-ERROR row at 2291–2293 gains one `''` so the column count stays even.

**Hunk 2 — `tools/p2w-bench/pending.py::_regressions()`, line 556–558 (the detector reads it).**

```diff
         b, c = _f(base[name].get("share5")), _f(cur[name].get("share5"))
         if c - b > REGRESSION_MIN:      # strictly greater: unchanged is not a regression
-            out.append({"doc": name, "before": b, "after": c, "delta": c - b})
+            # THE SAME BYTES CANNOT HAVE BEEN MADE WORSE BY A COMMIT. When both rows name the
+            # word/document.xml they were measured on and the hash is equal, the delta is the
+            # instrument - the rule regress.py:1103 (unchanged_bytes_set) already applies, and
+            # benchmarks/RENDERER-REBASELINE.json already has the record for. Measured 22 Dec:
+            # script-kannada-05 5.23 -> 8.47 and script-mixed-indian-07 2.80 -> 6.39 are both
+            # attributed to the renderer on identical .docx bytes by that file.
+            _bd = (base[name].get("docx") or "").strip()
+            _cd = (cur[name].get("docx") or "").strip()
+            out.append({"doc": name, "before": b, "after": c, "delta": c - b,
+                        "docx": _cd, "instrument": bool(_bd and _bd == _cd)})
```

**Hunk 3 — `pending.py:1081`, the row it builds.** Insert before the `_dirty_in_google.append` that
makes a `regression` row:

```diff
+        if _rg.get("instrument"):
+            _instrument_since.append({
+                "kind": "regression-instrument", "who": _rg["doc"],
+                "what": "share5 %.2f -> %.2f (+%.2f) on the SAME word/document.xml (%s). The rise "
+                        "is the instrument, not the document."
+                        % (_rg["before"], _rg["after"], _rg["delta"], _rg["docx"][:12]),
+                "why": "identical .docx bytes - close it by re-measuring the baseline's own bytes "
+                       "on today's renderer (a re-baseline), not by reverting the engine"})
+            continue
```

with `_instrument_since = []` beside `_clean_in_google` (line 1011) and
`items.extend(_instrument_since)` beside line 1088. `regression-instrument` must also be added to
the two places that already exclude `regression-proxy` from the work count (lines 1724 and 1842), or
the new kind is counted as work.

**Why this is the minimal change and not a loosening.**

* It cannot close a row it cannot prove. With no `docx` column (today's file) `_bd == ""`, the
  flag is `False`, and `pending.py` behaves exactly as it does now. The first hunk must land and one
  corpus pass must run before the second can close anything.
* It does not touch `REGRESSION_MIN`, so the small rises the charter insists on keeping stay listed
  — 18 of the 123 `regression` rows are ≤ 0.35, the instrument's own measured repeatability, and
  they remain on the list; they change from *damage* to *instrument*, which is what they are.
* The obvious one-line alternative — gate on `renderer` instead of bytes — is **wrong and must not be
  written**: `RANKING-BASELINE.csv` has no `renderer` column, so such a gate would silently drop all
  123 rows. That is suppression, not a measurement.
* `docx` alone is not the whole key. The honest version of the same test is `_reuse_key()`'s
  `{docx, pdf, instrument}`, which is why the `pdf` column is the next one this table needs (§5).

---

## 5. What I could not determine

1. **Row 5 (`legal-pleading-us-01`)** — no byte record exists for it before 16 Dec, so whether its
   `.docx` changed between the 3 Dec baseline and HEAD cannot be decided from the repository. Its
   Google verdict is 41/42, failing only `18_displacement`, and its baseline row was written 3 Dec.
2. **The 15 Nov bytes of any document.** `DOCX-HASHES.json`'s first entry is 24 Nov; the 15 Nov
   baseline was never accompanied by a byte record. This is the 17-day hole the 20 Dec provenance
   finding already named, and it is why rows 1 and 5 cannot be *proved* byte-identical — only
   proved immaterial (row 1) or left open (row 5).
3. **Which `edt` path made the 15 Nov baseline** (scipy-exact or the Chebyshev ladder). The
   instrument was not stamped then. The test that settles it is one command, and it is not runnable
   here because the corpus and the engine build live on the fixer pod:
   `python3 -c "import scipy"` on the pod that wrote the baseline, or re-scoring one page from
   `RANKING-BASELINE`-era bytes twice, once with `_ensure_scipy()` forced off.
4. **Whether any source PDF changed** — the table records no `pdf` hash (§2). Not established either
   way, and it is the one input to `share5` that no table in this repo can currently name.
5. **Rows 3, 4, 6, 7 are not fully adjudicated.** Their bytes changed, so they are not instrument by
   the byte test; whether the change is damage or the intended cost of a landed lever needs a
   per-page re-measurement of the baseline-era bytes, which needs the engine toolchain. Row 6 is the
   clearest damage of the four: Google's failing count rose 6 → 9 on the same byte change.

---

## 6. Files

* `PENDING-REGRESSION-FIRST8-VERDICT-22DEC-agent.md` — this note.
* `PENDING-REGRESSION-FIRST8-22DEC.csv` — the 8 rows, machine-readable, with the evidence columns
  used above (baseline value, HEAD value, delta, byte hashes, byte verdict, cause, Google trajectory).

No file under `tools/p2w-bench/` was edited and nothing was committed; the note is delivered from
`/scratch/output` as the brief asked.

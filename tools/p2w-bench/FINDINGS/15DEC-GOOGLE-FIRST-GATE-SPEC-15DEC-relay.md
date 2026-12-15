# Google-first regression gate + translation-aware `share@5` — specification

**Status: specification only. Nothing implemented, nothing modified, nothing committed.**
Read-only analysis of `github.com/kavopdf/app`.

| what | value | how it was read |
|:--|:--|:--|
| clone | `--depth 1`, HEAD `69419fc9adac13ef0ef2bb22da9ab56fda351d8b`, 2026-12-15 08:16:14 +0000 | `git log -1` |
| engine in the tree | `514ec5c664d0e998` | `regress.engine_fingerprint("docx")` |
| Google store `benchmarks/gverify/` | 244 records, 231 scored, **13 clean**, **13 `page_count_refused`**, all 244 on `514ec5c664d0e998` | counted with `gvrecord.scored/is_clean` |
| LibreOffice store `benchmarks/gverify-lo/` | 244 records, 239 scored, **66 clean**, **5 `page_count_refused`**, all 244 on `514ec5c664d0e998` | same |
| LO pixel table | `benchmarks/RANKING.csv`, 244 rows, renderer column `lo-7.4.7.2-c2cb43f9c758a342` | header + a data row |
| corpus pages | 243 rows carry a page count, **306 source pages** total | summed `RANKING.csv:pages` |

**Line numbers are read out of this clone, not copied from any brief.** Where a brief's number
disagrees with the tree it is noted in place — the 16DEC analysis in `FINDINGS/` records the same
drift for the engine files (`roomTw :8253` → `:8237` and four others).

Two provenance notes a reviewer must have:

* `FINDINGS/16DEC-PAGE-COUNT-ARMS-TRIED-AND-UNTRIED-VS-THE-15-google-refusals.md` §(c) is present
  and was read. Its table lists seven arms refused on the LibreOffice `share@5` leg alone; the
  `wrap charge cellLinesIn` row reads **15 → 14 Google, 6 → 6 LO, one document 2.05 → 22.62**.
* The finding the brief names as
  `tools/p2w-bench/FINDINGS/15DEC-THE-PIXEL-LEG-REFUSAL-IS-A-6.75PT-TRANSLATION-MEASURED-15DEC-relay.md`
  **is not in this clone** (`find . -iname "*6.75PT*"` returns nothing). The mechanism is however
  measured in `tools/p2w-bench/FINDINGS/THE-WRAP-CHARGE-CLEARS-ONE-REFUSAL-AND-THE-GATE-REFUSES-IT-15DEC-fixer.md`:
  `w:before` **1734 → 1599 twips**, and its own text says "135 twips = 6.75 pt = 9 px". **That
  "= 9 px" is wrong for this instrument**: `PT = 72.0/DPI` with `DPI = 150` (`benchmarks/p2w.py:103`)
  gives **0.48 pt/px**, so 6.75 pt = **14.06 px**. The brief's "14 px" is the correct figure and the
  finding's "9 px" is a 96-DPI figure carried into a 150-DPI document. The arithmetic matters: it is
  what makes a ±32 px window (15.36 pt) wider than one line pitch (§A.2.4).

---

# Part A — a `share@5` that separates MOVED from DAMAGED

## A.1 The rule, in one paragraph

`share@5` keeps its present definition and its present number — it is what the ratchet, the table
and the report already read, and it does not change. Beside it, every page carries a second number:
the same `share@5` computed after rigidly translating **the render's ink** by the integer offset, in
pixels, inside a stated window, that minimises it — and the offset that achieved it. A page whose
`share@5` rise disappears under a rigid translation is **moved**; a page whose rise survives is
**damaged**. Only movement may be reported rather than vetoed. Nothing about the text-recall leg,
the page count, the reading order or the line pitch is allowed to consult the shifted number: those
four legs keep vetoing on their own evidence, and a rigid shift can never excuse missing text,
because the shift moves pixels and the recall is computed from text.

## A.2 The new quantity, exactly

### A.2.1 What the measurement is today (read from `benchmarks/p2w.py`)

```
position(src, our)                                     p2w.py:1114
    H, W   = max dims, both pages padded TOP-LEFT      :1115-1116  (pad(), :264)
    sm, om = pad(src) < INK, pad(our) < INK            :1116       INK = 68, :103
    n      = int(sm.sum())          # THE SOURCE'S ink  :1117
    d, _   = edt(om, sm.shape)      # distance to the nearest RENDER ink   :1121
    shares[t] = |{p in sm : d(p) > t}| / n * 100       :1123
    orientation: retry with om rotated 180, keep the better share5     :1137-1142
document score: worst page by shares[5]                :1520
```

So `share@5` is **the share of the SOURCE's ink that has no render ink within 5 px**, and the
denominator is the source's ink count. At `DPI = 150` the 5 px radius is **2.40 pt**.
This is the opposite orientation to `invention()` (`:1151`), which asks how much render ink has no
source ink near it. Any implementation that gets these two the wrong way round produces numbers that
look plausible and mean the inverse; §C.1 case 12 exists to catch it.

### A.2.2 The new function

New function `position_shift(src, our, window=SHIFT_MAX_PX)` in `benchmarks/p2w.py`, inserted after
`invention()` (whose `return` is `:1163`), returning:

```
dict(share5=float,        # min over t of share5(t), 2 dp
     dy=int, dx=int,      # the offset in px that achieved it
     evaluated=bool,      # False when the search was skipped (raw already at/below the bar)
     n=int, n_ours=int)   # the same two populations, so a reader can audit the denominator
```

Definition, with `d_om` the exact EDT of the render's ink (`edt(om, ...)`, `:195`) and `t` an integer
offset applied to the render's ink:

```
share5(t) = |{ p in sm : d_om(p + t) > 5 }| / n_src * 100
share5_shift = min over t in [-W, W]^2 of share5(t)
```

Three properties are **requirements, not implementation choices**:

1. **The denominator is `n_src`, unchanged.** It is never `n_ours`, and it never shrinks when the
   render loses ink. This is what makes deletion un-buyable: removing a line cannot improve the
   score, because the removed line's source ink stays in the numerator.
2. **The source page is never moved.** Only the render's ink is translated. The question the number
   answers is "is the render's ink where the source drew it, up to one rigid translation", and it
   must stay answerable against a fixed reference.
3. **Ink translated off the canvas counts as far.** The render's distance field is computed on a
   canvas padded by `W` on all four sides with "no render ink"; a pixel there has distance ≫ 5.
   Without this a shift that pushes ink off the page would score 0.

Tie-break, because the surface is flat over a band: choose the smallest score; among equals choose
the smallest `|dy| + |dx|`, then the smallest `|dy|`, then `dy`, then `dx`. The reported offset is
therefore **the smallest rigid translation that brings the page under its bar — a lower bound on the
displacement, not a measurement of it.** In the prototype a 14 px displacement is reported as
`(+10, 0)` at `W = 16`, because any offset in 9…19 px puts the ink inside the 5 px radius. The gate
must read the **score**, never the offset, and the offset is reported for the human only.

### A.2.3 Cost

Measured in this sandbox on a real A4 page rendered at 150 DPI (1755 × 1240 px, 39 text lines), by
the reference implementation in Appendix A, one page at a time:

| path | seconds per page |
|:--|--:|
| `share5` alone (today's leg) | 0.088 |
| `share5` + shift search, `W = 16`, FFT | **0.25** (0.39 cold) |
| `share5` + shift search, `W = 32`, FFT | 0.26 |
| `share5` + shift search, `W = 16`, brute force | 1.6 |
| `share5` + shift search, `W = 32`, brute force | 5.8 |

The corpus is **306 source pages** across 243 scored rows, so the whole-corpus surcharge is
≈ **0.8 minutes per full score pass** at 0.16 s/page on the FFT path (≈ 8 minutes on the brute-force
path at `W = 16`), against a documented full score of ~43 minutes. The search is skipped entirely on
a page whose raw `share5` is already at or below its bar, which only lowers that figure. The
implementation should be the FFT cross-correlation (Appendix A) because it is 4–6× cheaper per page,
not because the brute-force path is unaffordable: a brute-force scan of one A4 page does finish,
in 1.6 s at `W = 16`.

### A.2.4 The window, and why ±32 px is too wide

`SHIFT_MAX_PX = 16` (**±7.68 pt**), not 32. One derived bound and two measured consequences, all
from Appendix A, page A (9 pt face, 18 pt lead, pitch 37.5 px) and page B (9 pt face, 11 pt lead,
pitch 22.9 px):

| displacement of the render's ink | raw@5 | shifted@5, W=16 | shifted@5, W=32 |
|:--|--:|--:|--:|
| 14 px (6.75 pt — the measured case) | 76.31 | **0.00** | 0.00 |
| 16 px | 89.86 | 0.00 | 0.00 |
| 17 px | 93.47 | 0.00 | 0.00 |
| 32 px, page A | 7.96 | **2.60** | **0.00** |
| 23 px = one line pitch, page B | 1.68 | **1.68** | **0.00** |
| 32 px, page B | 13.41 | **1.68** | **0.00** |
| 40 px, page A | 2.60 | 2.60 | 2.60 |

1. **Recovery needs `|displacement| − 5 px ≤ W`**, because a residual inside the 5 px radius scores
   zero. So a window of `W` recovers every displacement up to `W + 5` px. At `W = 16` that is 21 px;
   the measured case is 14.06 px, so 16 px has margin and needs no more.
2. **A window must not reach one line pitch.** A displacement of exactly one pitch `d` is excused iff
   `d − 5 ≤ W`, i.e. iff `W ≥ d − 5`. The window is therefore safe only while

   ```
   W  <  d_min − 5 px          d_min = the tightest line pitch in the corpus, in px
   ```

   At the tightest lead in the fixtures — 11 pt at 150 DPI, `d_min = 22.9 px` — the largest safe
   integer is **16** (`16 < 17.9`), and 17 would begin excusing a one-line reflow. This is why 16 is
   the number and not "a round 32".
3. The measurements agree. At `W = 32` a **32 px displacement is reported as moved** (2.60 → 0.00)
   although the ink is 15.36 pt away, and a displacement of **exactly one pitch is reported as moved**
   (1.68 → 0.00). At `W = 16` both stay 2.60 and 1.68 — above the bar, and they veto.

`SHIFT_MAX_PX` is therefore a constant in `benchmarks/p2w.py` beside `INK`/`DPI` (`:103`), with the
inequality above in a comment, and a test (§C.1 case 6) that fails if it is raised past
`d_min − 5`. It is **not** a per-document parameter.

## A.3 What stays conservative — five vetoes the shift may not touch

These are the whole safety argument. Each is a leg that must still fail on its own evidence, and the
implementation must not route any of them through the shifted number.

| # | leg | where it is computed today | the rule |
|--:|:--|:--|:--|
| 1 | **text recall** | `content(st, ot)` at `p2w.py:1521`, `text_recall`/`chars_missing` at `:1555`; `problem_name()` checks `recall < 99.9` **first** at `:1187` | a page with `recall < 100` or `chars_missing > 0` is **never** "moved", whatever its shifted score. Missing text is damage by definition, and a pixel shift cannot put back a character that was never emitted. |
| 2 | **page count** | `pages_src`/`pages_ours`, `extra_pages`/`missing_pages` at `p2w.py:1526` | unchanged. A page i-vs-page i comparison (`measure_doc`, `:1477-1480`) cannot be repaired by translating ink, so a document whose page count moved is not eligible for the moved verdict at all. |
| 3 | **reading order** | `order_share(pdf, rp)` at `p2w.py:1523` | computed from the text of the render, never from pixels. Unchanged, and it vetoes on its own evidence. |
| 4 | **line pitch** | Google `23_line_pitch` (109 of the 231 scored Google records fail it) and the LO `order_share` leg | a document whose pitch check newly fails is not "moved". A rigid shift that also changes the pitch is a reflow, not a translation. |
| 5 | **the raw number itself** | `shares[5]`, `:1123`; `worst=max(...)`, `:1520` | `share5` is not recomputed, not replaced, and not written differently. Every existing reader — `regress.read_rank` (`regress.py:179`), `gate.ratchet` (`gate.py:128`), `report.py:1075`, `pending.py:1126` — keeps reading the same number. The shift is a **second** column. |

## A.4 The verdict: moved or damaged

Let

```
FIXED_BAR   = 1.0    # the corpus's own clean bar, share5 <= 1.0 is "99 %" — report.py:1075
MOVE_TOL    = 0.5    # the band gate.py:166 already calls "within noise"
base        = the document's share@5 in the table this commit is judged against
explained(s_raw, s_shift, base)  ==  s_shift <= max(FIXED_BAR, base) + MOVE_TOL
```

**`MOVE_TOL` and `max(FIXED_BAR, base)` are both required, and this is the one place the obvious
formulation is wrong.** `share5_shift <= 1.0` would refuse the very document that motivates the
change. `THE-WRAP-CHARGE-CLEARS-ONE-REFUSAL-AND-THE-GATE-REFUSES-IT-15DEC-fixer.md` records
`rank.py`'s verdict on it as **`25_signature_block_underscores_txtpos 2.05 -> 22.62`**, so its
committed value is **2.05** — not clean, and not required to become clean. The brief states that a
rigid shift returns that page to *exactly* 2.05; the figure is not in any file in this clone (see
the provenance note), and it does not have to be for the rule to hold: what the arm did is the
**rise**, and a shift that returns the page to its own committed value has explained the rise. The
test is therefore against the page's own bar, with `1.0` as the floor for a document that was clean.

A page is **MOVED** iff all of:

```
raw > max(FIXED_BAR, base) + MOVE_TOL         # there is a rise to explain
explained(raw, share5_shift, base)            # the rise disappears under a rigid shift
text_recall == 100.0 and chars_missing == 0   # A.3 leg 1
pages_src == pages_ours                       # A.3 leg 2
order_share and 23_line_pitch not worse       # A.3 legs 3-4
```

Otherwise it is **DAMAGED** and the raw number stands as a veto.

Measured on the Appendix A pages, with `base = 0`:

| case | raw@5 | shifted@5 (W=16) | verdict |
|:--|--:|--:|:--|
| identical | 0.00 | 0.00 | clean |
| render ink up 14 px (6.75 pt) | 76.31 | 0.00 | **moved** |
| render ink up 14 px, 2 px right | 77.23 | 0.00 | **moved** |
| render ink up 16 px | 89.86 | 0.00 | **moved** |
| render ink up 17 px | 93.47 | 0.00 | **moved** |
| render ink up 32 px | 7.96 | 2.60 | **damaged** |
| render ink up 40 px | 2.60 | 2.60 | **damaged** |
| 1 of 39 lines deleted | 2.58 | 2.58 | **damaged** |
| 3 of 39 lines deleted | 7.61 | 7.61 | **damaged** |
| left column translated +120 px | 25.30 | 23.93 | **damaged** |
| left column translated +300 px | 29.17 | 28.16 | **damaged** |
| left column +120 px **and** the page up 14 px | 82.67 | 23.93 | **damaged** |

The last row is the shape that matters most: the rigid component of a mixed defect is removed and
the damage that is not rigid is left standing at 23.93. A shift that "explains" a document must not
explain away a column.

## A.5 Change sites — Part A

Every line read in this clone.

| # | file:line | what changes |
|--:|:--|:--|
| A1 | `benchmarks/p2w.py:103-104` | add `SHIFT_MAX_PX = 16` beside `INK = 68; DPI = 150; PT = 72.0/DPI`, with the pitch argument of §A.2.4 in the comment. |
| A2 | `benchmarks/p2w.py:1164` (new, inserted after `invention()`, whose `return` is `:1163`) | `position_shift(src, our, window=SHIFT_MAX_PX)` per §A.2.2. Uses `edt()` (`:195`), `pad()` (`:264`), `INK`. FFT cross-correlation (Appendix A) — **not** a brute-force scan. |
| A3 | `benchmarks/p2w.py:1480` (`p=position(a,b)`) | add `ps=position_shift(a,b)` and store `p["share5_shift"]`, `p["shift_dy"]`, `p["shift_dx"]`, `p["shift_evaluated"]` on the page record built at `:1512-1515`. Guard: when `p["shares"][5] <= FIXED_BAR`, skip the search, set `share5_shift = shares[5]`, `shift_dy = shift_dx = 0`, `shift_evaluated = False`. |
| A4 | `benchmarks/p2w.py:1520` (`worst=max(pages,key=...)`) | keep it. Add `worst_shift = max(pages, key=lambda x: x.get("share5_shift", 0.0))` beside it — the same worst-page rule, applied to the new number, so a good page cannot hide a bad one. |
| A5 | `benchmarks/p2w.py:1525-1556` (the document result dict) | add `share5_shift=`, `shift_dy=`, `shift_dx=`, `moved_pages=` (count of pages whose raw rise is explained, computed with §A.4), `pages_shifted=` (pages the search actually ran on). |
| A6 | `benchmarks/p2w.py:1187` (`problem_name`, the `recall < 99.9` guard) | keep the recall guard first, and add a `moved-rigidly` name only on the branch reached when `recall == 100` **and** the caller passes the new `moved` flag. The signature gains one keyword with a default, so no existing caller changes behaviour. |
| A7 | `benchmarks/p2w.py:1853-1856` (the window-merge max list) | add `"share5_shift"` to the tuple. A multi-window document merges by max, and the new number is the same kind of quantity. `shift_dy/shift_dx` come from the window that produced the max. |
| A8 | `benchmarks/p2w.py:2220-2222` (the `cols` list) | append `'share5_shift','shift_dy','shift_dx','moved_pages'` after `'font_share'` and before `'renderer'`, so the four new columns sit together and the existing 21 keep their positions. |
| A9 | `benchmarks/p2w.py:2255-2263` (the row writer) | write the four new cells, `''` when absent, `%.2f` for `share5_shift`, `%d` for the rest. |
| A10 | `tools/p2w-bench/test_rank.py:34-58` (`build_fixture`, the result dicts built at `:44-58`) | the fixture synthesises result dicts from `RANKING.csv` and compares the rebuilt table **byte for byte**; it must carry the four new fields or it fails the moment the columns land. This is a required change, not an optional one. |
| A11 | `benchmarks/gate.py` `publish_ranking()` | no change: it copies the CSV and re-applies `EXEMPT.json`. Verified by reading, not assumed. |

**Not changed, deliberately:** `regress.read_rank` (`:179`), `gate.ratchet` (`gate.py:128-173`, whose
`NOISE_FLOOR = 6.8` at `gate.py:125` stays), `report.py:1075`, `pending.py:1126`,
`classify_google.py`. They read `share5`, and `share5` does not move. That is the point of adding a
column instead of redefining a metric.

---

# Part B — the Google-first regression gate

## B.1 The rule

Today `regress.py --check` decides a `.docx` regression on the **LibreOffice** `share@5` table
(`benchmarks/RANKING.csv`, renderer `lo-7.4.7.2-c2cb43f9c758a342`), compared absolutely:

```
regress.py:1083   if pv is not None and c > pv + 1e-9:        # vs the last commit's table
regress.py:1094       worse.append((d, pv, c, "share@5 up ..."))   # <- THE VETO
regress.py:1095   elif b is not None and c > b + 1e-9 and d not in debt_head:   # vs the 15 Nov floor
regress.py:1106       worse.append((d, b, c, "share@5 up ..."))    # <- THE VETO
```

(The brief cites `:1093` and `:1105`; in this clone the two **conditions** are `:1083` and `:1095`
and the two **vetoes** are `:1094` and `:1106` — the brief's numbers land on the `continue` lines
between them. Same clauses, one line of drift.)

The Google leg already exists and already vetoes on a **count** (`regress.py:1273-1285`,
`_gbad`/`_net`, plus the `P2W_ACCEPT_WORSE` exception at `:1269-1272`), and a **new Google page-count
refusal** already vetoes (`:1107-1111`). What does not exist is a comparison of Google's **check
names**, and the LibreOffice pixel leg has no way to be told apart from damage.

### The rule, as five numbered clauses

**R1 — Google's check set is the veto.** A document whose Google check set gets **worse** is a
regression and vetoes the commit. Worse means **by name**: `failed_now − failed_at_base` is non-empty.
Counts are not sufficient — the store's denominator is per document (41: 8 records, 42: 149, 44: 2,
47: 72 in this clone), so `passed` is not comparable across a re-measurement, exactly as
`ratchet_google.py:57-73` already argues. A refused document fails **all** checks
(`refused_fails()`, `:774-823`), so `measured → refused` is worse on both R1 and R2, and
`refused → measured` is an improvement printed `REFUSED-CLASS` (the existing behaviour at `:1243`
is kept).

**R2 — a new page-count refusal on either renderer vetoes.** Google: a document that was scored and
is now `status: page_count_refused` (`google_refused()`, `:582`; `google_refused_at()`, `:613`).
LibreOffice: the same transition in `benchmarks/gverify-lo/`, where a record carries
`checks.01_page_count.render != source` or `status: page_count_refused` — the exact logic already
written in `pagecount.py:66-90` (`google_pages`/`lo_pages`), which must be **imported, not re-implemented**, so the two tools cannot disagree about what a refusal is.

**R3 — the LibreOffice pixel movement is REPORTED, not a veto.** A rise in `RANKING.csv`'s `share@5`
is printed with the raw number, the shifted number and the offset, and does not veto — **unless**
(a) the text-recall leg moves for that document (`text_recall` down, or `chars_missing` up, §A.3
leg 1), or (b) the page count moves on either renderer (R2), or (c) **the rise is not explained by a
rigid translation** — `share5_shift > max(FIXED_BAR, base) + MOVE_TOL` per §A.4 — in which case the
rise is damage and vetoes on the raw number.

> **This is stricter than the brief's sentence 3, deliberately, and the reviewer should see why.**
> The brief's clause makes the pixel leg non-vetoing except for recall and page count. Read
> literally, that would land a document whose column moved +120 px: measured, that is
> `raw 25.30 → shifted 23.93`, with recall 100 and the page count unchanged. `OWNERSHIP.md` §5 is
> the constitution and says *"Do not silence, skip, disable, loosen or delete a check … to make a
> number look better"* and *"Do not commit without `regress.py --check` passing on the full
> corpus"*. Clause (c) is the smallest addition that keeps the brief's intent — **movement** is
> reported — while refusing to let **damage** through. If the caller wants the literal reading,
> (c) is the single clause to drop, and the cost is stated above in one measured row.

**R4 — a document with no Google measurement must not pass.** A document that is absent from
`benchmarks/gverify/`, or present with an `engine` other than `regress.engine_fingerprint("docx")`,
is **UNMEASURED**: the gate exits **3**, names it, and the commit may proceed only through a written
waiver. The machinery exists and is named here rather than invented:

* `ratchet_google.py` writes `UNMEASURED-GOOGLE.json` (the ledger, `:105`, `:298-306`) and
  `RATCHET-GOOGLE.json` (the marks, `:104`);
* `--allow-stale --reason "<why>"` writes `WAIVER-GOOGLE.json` (`:291-296`) and refuses without a
  reason (`:170-175`);
* the waiver is **judged**, not obeyed, by `unmeasured.py` (`main()`, `:174`) using the same seven
  conditions `commit-gate.sh:226-249` already applies to the `.docx` half: the waiver names the
  instrument in force, has a non-empty reason, nothing became unmeasurable after it was signed, at
  least one document was actually compared, the rows that moved carry the live universe, the gap is
  not growing, and it has not been carried more than three waivers;
* **today this is not reached at all**, for two reasons that are both defects:
  (i) `commit-gate.sh` never calls `ratchet_google.py` — `grep -n ratchet_google tools/commit-gate.sh`
  returns nothing, so the Google ratchet is not a leg of the commit gate;
  (ii) `ratchet_google.py:205` iterates `for doc in sorted(store)`, so a document **absent from the
  store is never examined** — absence is silently a pass, which is precisely what R4 forbids.

**R5 — a Google regression may not be traded.** `P2W_ACCEPT_WORSE` (`regress.py:1269-1272`) today
names documents whose **Google count** regression is accepted if the corpus is a net improvement.
Under R1 its scope shrinks to the LibreOffice leg only: no check-name regression in Google is
nameable by an environment variable. The variable stays — the LO pixel leg still needs a way to be
traded where R3(c) says a document is damaged but the corpus is a large net gain — and its use is
still printed (`:1276-1279`).

### What the gate prints

```
  google     : 1 document(s) fail MORE of Google's checks than the committed results
    310_court_judgment            42/42 -> 39/42   new: 43_within_10pt_x, 47_margins
  pagecount  : 1 new refusal (google 1, libreoffice 0)
    eq-matrix-05                  source=1 render=2  [google]
  docx: MOVED   <document>  2.05 -> 22.62 raw, 2.05 after (+dy,+dx) px
        reported, not refused: the rise is one rigid translation, recall 100 %, pages 1 -> 1
  docx: DAMAGED <document>  1.02 -> 22.62 raw, 22.62 after (+0,0) px
        refused: no rigid translation explains the rise
```

A PASS that excludes a leg must keep saying so: the existing `_skipped` machinery
(`regress.py:1832-1839`) already prints `PASS (N check(s) DID NOT RUN: …)` and is reused for the
Google leg when the store is blind (`:1174-1180`).

## B.2 Change sites — Part B

| # | file:line | what changes |
|--:|:--|:--|
| B1 | `tools/p2w-bench/regress.py:179-193` (`read_rank`) | unchanged; add a sibling `read_rank_extra(path)` returning `{doc: {share5, share5_shift, text_recall, chars_missing, pages}}` so R1/R3 can read the new columns without changing `read_rank`'s contract. |
| B2 | `regress.py:582-600` (`google_refused`) | unchanged. |
| B3 | `regress.py:613-631` (`google_refused_at`) | add `lo_refused()` and `lo_refused_at(ref)`: the same shape over `benchmarks/gverify-lo/`, deciding refusal through `pagecount.lo_pages` (`pagecount.py:79`, imported not copied; `google_pages` is `:66`). `lo_refused_at` needs a `git grep` twin over `benchmarks/gverify-lo`. |
| B4 | `regress.py:826-868` (`google_failed_committed`) and `:870-888` (`google_failed_now`) | add `google_sets_committed()` / `google_sets_now()` returning `frozenset(failed)` per document, and `lo_sets_now()`/`lo_sets_committed()` from the LO store. Same `git cat-file --batch` path (`_cat_file_batch`, `:69`) — 214 blobs in one process, which is why the gate is affordable at all. |
| B5 | `regress.py:959-976` (`refused_pc`, `_newly_refused`) | R2: `_newly_refused` becomes the union of the Google and the LibreOffice sets, each compared against its own base (`google_refused_at(gbase)`, `lo_refused_at(gbase)`). |
| B6 | `regress.py:1083-1094` and `:1095-1106` | R3: the two `worse.append(...)` become `_pixel_moves.append(...)`; the document is appended to `worse` only when §A.4 says **damaged**. Every other clause in the loop — `refused_pc` skip (`:1070`), `EXEMPT` (`:1074-1078`), `MISSING` (`:1079`), `_just` (`:1081`), `_skip_tables` (`:1084`), `UNCHANGED-BYTES` (`:1088`, `:1100`) — runs unchanged and in the same order. |
| B7 | `regress.py:1116-1117` (`g_before = google_failed_committed()`) | keep, and add `gs_before = google_sets_committed()`, `gs_after = google_sets_now()`. |
| B8 | `regress.py:1236-1249` (`_kept`/`_allowed`) | R3: this loop currently **allows** an LO regression when Google improved. It stays, and gains a third outcome: `_reported` for a move, printed with its offset. |
| B9 | `regress.py:1252-1285` (the Google count veto, `_gbad_all`, `_net`, `P2W_ACCEPT_WORSE`) | R1/R5: the veto becomes set-based (`gs_after − gs_before`), it runs **before** any LibreOffice clause, and `_accept` no longer applies to it. The count line is kept as a printed detail so the report does not lose its `42/42 → 39/42` shape. |
| B10 | `regress.py:1107-1111` (`_newly_refused` veto message) | extend the message to name **which renderer** refused it, from B5. |
| B11 | `regress.py:1569` (`check()`) — the docx leg, `docx_regressions(gbase)` called at `:1642`, printed `:1643-1661` | R1/R3: print the three new blocks (google set diff, pagecount both renderers, docx MOVED/DAMAGED) in that order, so Google is read before LibreOffice in the output as well as in the logic. |
| B12 | `regress.py:1832-1839` (the PASS/`_skipped` block; `_skipped` is initialised at `:1725`) | R4: a Google leg that is blind or absent appends `"google"` to `_skipped`, so the headline cannot claim more than ran. |
| B13 | `tools/p2w-bench/ratchet_google.py:205` (`for doc in sorted(store)`) | R4: iterate `sorted(set(store) | set(marks) | set(corpus_docs()))`; a document with no record goes to `unmeasured` with `"no Google record"`, exactly as `:212-213` already does for an unscored one. Without this line the ledger can never name absence. |
| B14 | `ratchet_google.py:255-256` (`verdict = ...`) and `:298-306` (the ledger write) | add the `absent` population to `counts` and to the verdict, so `UNMEASURED` is returned for absence as well as for unscored. |
| B15 | `tools/commit-gate.sh:193` (`ratchet_half`) and `:218-249` (the gap policy) | add a `google_ratchet_half` calling `ratchet_google.py` with the same `--check` mode, and teach the policy a third half word, `google`, so exit 3 from it is routed to `unmeasured.py --google` rather than being read as a failure or a pass. `txt_live` (`:212`) has a sibling today; Google has none. |
| B16 | `tools/p2w-bench/unmeasured.py:174` (`main`) | add `--google`, reading `UNMEASURED-GOOGLE.json` / `WAIVER-GOOGLE.json`, with the same seven conditions. The `ledger_paths(txt)` helper at `:94` already takes a switch — the pattern exists. |
| B17 | `tools/p2w-bench/rank.py:235-242` (`build_state`) | the verdict becomes Google-first: `S["google"] = <ratchet_google verdict>`; `S["verdict"]` is `REGRESSION` when the Google check set got worse **regardless of the LO ratchet**, and `OK, but no baseline to ratchet against` keeps its meaning. `rank.py:347-349` already prints the LO regressions; it must print the Google ones first. |
| B18 | `rank.py:248-258` (`summarise`) | report the worst five by `share5` **and** the worst five by `share5_shift`, plus the count of moved pages, so the operator sees the pixel leg without it being a veto. |
| B19 | `tools/p2w-bench/score-slice.py:259-261` and `:277-280` (the `left == 0` → `DONE`) | R4: `DONE` is currently decided from `p2w.py --status` alone (`:76-91`), i.e. the LO/dist2 measurement. A Google-first gate needs the Google leg's completeness too, or "DONE" can hand `rank.py` a table whose Google half is stale. `remaining()` gains a Google count from `benchmarks/gverify/` filtered by the tree engine, and `DONE` requires both. |
| B20 | `score-slice.py:94-155` (`_changed_only_ok`) | the changed-only manifest may not skip a document whose Google record is missing or on another engine — otherwise the cheap path re-creates the gap R4 exists to catch. |

---

# Part C — the falsification suite

Two standalone scripts, in the idiom of `tools/p2w-bench/test_claim_needs_a_beat.py`: a docstring
that states **the bug this pins** and the measured before-state, a numbered list of assertions,
one `case()` helper printing `PASS`/`FAIL` per case, `importlib` loading of the module under test,
every side effect stubbed, exit 1 on any failure, and **no corpus, no Drive, no JDK**. Registered in
`tools/precommit.sh:131` (the `verify_google.py:test_checks.py` pair loop) and `:154` (the
`changed()` guard list) so they run when the file they test changes.

The honest framing of what "fails on today's code" means, since it differs between the two:

* **Part A cases fail today by `AttributeError`** — `position_shift` does not exist. That proves the
  feature is missing, and proves nothing about its correctness. Their real value is the opposite
  direction: each **damage** case is a wrong implementation that a permissive version would pass, and
  the case names which one. That is why there are more damage cases than move cases.
* **Part B cases fail today by behaviour** — `docx_regressions()` returns a veto tuple where the
  test requires none, or returns none where the test requires a veto. These are the stronger tests.

## C.1 `tools/p2w-bench/test_share5_separates_moved_from_damaged.py`

Fixtures: real pages rendered at 150 DPI by PyMuPDF from a PDF the test writes itself (9 pt Helvetica,
39 lines, 18 pt lead, A4 — 1755 × 1240 px), then displaced with an integer `ndimage.shift`. No corpus
PDF is read, nothing is downloaded, the whole file runs in ~12 s (measured).

| # | case | asserts | fails today because | wrong implementation it catches |
|--:|:--|:--|:--|:--|
| 1 | identical page | `raw == 0.00` **and** `share5_shift == 0.00` **and** `(dy,dx) == (0,0)` | no `position_shift` | a shift search that finds a spurious minimum |
| 2 | ink up 14 px (6.75 pt, the measured case) | `raw >= 50` and `share5_shift <= 1.0` | no `position_shift` | the whole feature absent |
| 3 | ink up 14 px, 2 px right | same as 2, and `dx` non-zero in the search | as above | a search restricted to `dy` only |
| 4 | ink up 17 px (past the 5 px radius) | `raw > 90` and `share5_shift <= 1.0` | as above | a window too small to recover a real move |
| 5 | ink up 40 px (**outside the window**) | `share5_shift > 1.0` and `share5_shift == raw` (within 0.01) | as above | **the adversarial case: a 40 px move must stay a regression**; catches `W >= 40` and catches any implementation that returns 0 by shifting the *source* |
| 6 | `SHIFT_MAX_PX` guard | `SHIFT_MAX_PX < d_min - 5`, where `d_min` is the pitch in px of the fixture's tightest page (11 pt lead = 22.9 px), so `16 < 17.9`; and the same assertion re-run with `SHIFT_MAX_PX + 1` **must fail**, so the test cannot be satisfied by a constant that is merely small | no constant | a window that can slide one line onto the next — measured: at `W = 32` a one-pitch 23 px shift reads "moved" (1.68 → 0.00) |
| 7 | 1 of 39 lines deleted | `share5_shift == raw` (within 0.01) and `share5_shift > 1.0` | as above | **a shift excusing missing text**; catches any denominator that becomes `n_ours`, and catches shifting the source page instead of the render |
| 8 | 3 of 39 lines deleted | same, and `share5_shift > 3 * (case 7)` — the score scales with the ink lost | as above | a normalising implementation that reports a fraction of *remaining* ink |
| 9 | left column translated +120 px (**a column moved**) | `share5_shift > 20` and `share5_shift > 0.9 * raw` | as above | **the adversarial case: a local move is not a rigid translation**; catches any per-line or per-block shift that is averaged into one global offset |
| 10 | left column +120 px **and** page up 14 px | `raw > 80` and `share5_shift > 20` — the rigid part is removed, the column is not | as above | an implementation that applies the shift to the whole *document* rather than per page, or that stops at the first offset that lowers the score |
| 11 | ink up 32 px, `W = 16` vs `W = 32` | `shifted(W=16) > 1.0` **and** `shifted(W=32) == 0.0` | as above | pins the §A.2.4 argument as a number: if this case ever passes with `W=16` returning 0, the window has been widened |
| 12 | denominator orientation | on the identical page, `invention()`'s `share5` is 0 **and** `position()`'s is 0; on a page with 3 lines deleted, `position().share5 > 7` while `invention().share5` stays ≈ 0 | partially exists (`position`/`invention` do exist) — this case is a **regression guard that passes today and must keep passing** | swapping the two distance fields, which inverts the metric and looks plausible |
| 13 | page count | `position_shift` on a render one page shorter raises nothing and reports per page; the document-level `pages_src != pages_ours` makes `moved` false | no `moved` | a move verdict granted to a document whose page count moved |
| 14 | text recall | `recall 98.0` with `share5_shift == 0.0` yields `problem != "none"` and `moved == False` | no `moved` | **a rigid shift excusing missing text at the verdict level** — the §A.3 leg 1 rule |
| 15 | search exactness | on a 240 × 240 crop, the FFT score equals the brute-force score to `1e-6` for 4 offsets, and the surface is identical for two runs | no `position_shift` | an FFT indexing or sign error, which produces a plausible number that is not the minimum |
| 16 | determinism | the same pair twice gives the same `(share5_shift, dy, dx)` | as above | tie-break instability, which would make the gate non-reproducible |
| 17 | cost ceiling | 20 pages of the fixture complete in under 20 s on the FFT path | as above | an accidental brute-force scan: measured 1.6 s/page at `W = 16` and 5.8 s/page at `W = 32`, against 0.25 s/page on the FFT path |

## C.2 `tools/p2w-bench/test_gate_is_google_first.py`

Fixtures: `regress.py` is loaded by `importlib`; `read_rank`, `previous_table`, `google_refused`,
`google_refused_at`, `google_failed_committed`, `google_failed_now`, `unchanged_bytes_set`,
`load_debt_snapshot`, `justified_docs`, `renderer_boundary`, `sh` and `_cat_file_batch` are all
stubbed from a dict per case — the same technique `test_claim_needs_a_beat.py` uses on `round.py`.
No git, no corpus, no engine.

| # | case | today | must become |
|--:|:--|:--|:--|
| 1 | **the 15DEC document**: LO `2.05 → 22.62`, Google check set identical, `share5_shift = 2.05`, recall 100, pages 1→1 | `docx_regressions()` returns one veto tuple | returns **no veto**, and the run prints `MOVED` with the raw number, the shifted number and the offset |
| 2 | the same rise, `share5_shift = 22.62` (not explained) | veto | **veto** — unchanged, and the message says `DAMAGED` |
| 3 | LO improves, Google check set **gains** `43_within_10pt_x` (the 21 Nov `310_court_judgment` shape) | vetoes on the count clause only if the count rose; a same-count swap is invisible | **veto**, naming the check |
| 4 | case 3 with `P2W_ACCEPT_WORSE=310_court_judgment` | accepted | **still veto** (R5) |
| 5 | Google was scored, is now `page_count_refused` | veto (`:1107`) | **veto**, message names `google` |
| 6 | LibreOffice was scored, is now `page_count_refused`, Google unchanged | **no veto** — `google_refused()` reads only the Google store | **veto** (R2, either renderer) |
| 7 | a document **absent** from `benchmarks/gverify/` | silently passes — it is in neither `g_before` nor `g_after`, and `for doc in sorted(store)` never sees it | `ratchet_google` exits **3**, the ledger names it, and `unmeasured.py --google` refuses a commit without a waiver |
| 8 | a document whose Google record carries another engine | counted as measured; the leg prints `BLIND` only when **no** record matches (`:1174-1180`) | UNMEASURED for that document (R4), named in `UNMEASURED-GOOGLE.json` |
| 9 | `text_recall 100 → 98`, `share5` identical | vetoes only if a check name moved | **veto**, on the recall leg alone (R3a) |
| 10 | Google improved, LO rose and is explained | printed `ALLOWED` | printed `ALLOWED` **and** `MOVED` — today's behaviour preserved, not replaced |
| 11 | a document **missing from the LO table** | veto (`MISSING`, `:1079`) | **veto** — unchanged; the clause is untouched by this spec and the test pins it |
| 12 | `share5_shift` column absent (an old table) | n/a | the gate must **not** treat absence as "moved": it reports `no shifted score - judged on the raw number` and vetoes. A column added tomorrow cannot retroactively excuse a table measured yesterday. |

Case 12 is the one that protects every other case: the cheapest way to make this spec pass is to
treat a missing shifted score as a pass, and that would be a silent loosening of the only gate the
pipeline has.

---

# What would overturn this spec

* A document where a **rigid** translation of more than 16 px is genuinely the whole defect, measured
  on the corpus rather than constructed. The prototype's 17 px case already recovers at `W = 16`, so
  this would need a displacement above ~21 px with the pitch leg clean.
* A measurement showing the shifted score **moves on byte-identical `.docx`**. `gate.py:125` records
  `share@5` swinging 6.80 points on files the engine did not touch; if `share5_shift` swings more
  than `share5` does, the new column is noisier than the old one and R3(c) is unsafe.
* A case where `share5_shift` improves while `text_recall` stays at 100 and the reader still sees a
  worse document. That would mean recall is not sufficient to catch the damage, and §A.3 leg 1 needs
  a partner.
* Proof that the LibreOffice leg should not veto at all — i.e. a document where `share5` rises for a
  reason that is neither a rigid translation nor damage. The measured cases say every rise examined
  is one of the two.

# Appendix A — the reference implementation the numbers came from

Run in this sandbox against a PDF the script writes itself; it produced every number in §A.2.3,
§A.2.4 and §A.4. It is reproduced so a reviewer can re-run it rather than trust the table.

```python
INK, DPI = 68, 150
PT = 72.0 / DPI                      # 0.48 pt/px
WINDOW = 16                          # SHIFT_MAX_PX

def share5(sm, om):                  # p2w.position(), unchanged
    d = ndimage.distance_transform_edt(~om).astype(np.int32)
    return float((sm & (d > 5)).sum()) / int(sm.sum()) * 100.0

def shift_curve(sm, om, window=WINDOW):
    """min over t of |{p in sm : d_om(p + t) > 5}| / n_src, and the t that achieves it."""
    n, w = int(sm.sum()), window
    H, W = sm.shape
    smx = np.zeros((H + 2*w, W + 2*w), np.float32); smx[w:w+H, w:w+W] = sm
    omx = np.zeros((H + 2*w, W + 2*w), bool);       omx[w:w+H, w:w+W] = om
    badx = (ndimage.distance_transform_edt(~omx) > 5).astype(np.float32)
    C = signal.fftconvolve(badx, smx[::-1, ::-1], mode="full")   # = correlate2d(smx, badx, 'full')
    M, N = smx.shape
    best = None
    for ty in range(-w, w+1):
        for tx in range(-w, w+1):
            s = float(C[M-1-ty, N-1-tx]) / n * 100.0             # C(t) = sum sm(p) bad(p + t)
            key = (round(s, 6), abs(ty)+abs(tx), abs(ty), abs(tx), ty, tx)
            if best is None or key < best[0]:
                best = (key, s, ty, tx)
    return round(best[1], 2), best[2], best[3]
```

`correlate2d(smx, badx, 'full')[M-1+sy, N-1+sx] == sum_p smx(p) * badx(p - s)` was verified
element-wise against a brute-force double loop before the surface was used, and the FFT score was
verified against a brute-force scan to `1e-6` on 240 × 240 crops (four offsets). Measured on one
full A4 page: FFT 0.25 s (`W = 16`), 0.26 s (`W = 32`); brute force 1.6 s (`W = 16`), 5.8 s (`W = 32`).
An earlier draft of this specification said a brute-force scan did not finish inside a 300 s call;
that was a run of eight cases in one process, not one page, and the per-page figures above are the
honest ones.

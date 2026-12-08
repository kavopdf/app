# `10_stamp_as_image`: 0.00 → 5.90 — the commit, the mechanism, the diff

Agent A, 08 Dec 2026. Clone `kavopdf/app` @ `dab16850b` (2026-12-08 13:47), read-only; the tree is
byte-identical to `HEAD` when I finished (`git status --porcelain` empty, no remote touched).

All numbers below are `share@5px` from `benchmarks/p2w.py:measure_doc`, measured **by me on this
clone**, one document at a time, on freshly compiled engines built out of tree from `git show
<rev>:app/src/main/java/com/kavopdf/app/engine/*.java`. Nothing is copied from a table.

---

## 0. Verdict

| | |
|---|---|
| **Introduced by** | `338630864` (27 Nov 11:57) *"engine: a single-line cell is written at its row's height"* — 0.00 → **4.68** |
| **Deepened by** | `accfd2637` (04 Dec 14:03) *"engine: the pitch rung is a table-level decision"* — 4.68 → **5.90** |
| **First visible in the table at** | `560986db8` (27 Nov 20:43) — a **re-measure only**, no engine change; it is the commit that published 4.68, not the one that caused it |
| **Is the baseline wrong?** | **No.** The 15 Nov `0.00` is reproducible today on the 26 Nov engine, and the `4.68` is reproducible on `338630864`. Both ends of the rise are real engine movement. |
| **Where the defect is now** | `DocxWriter.java:7177-7182`, the `rungToPitch` relaxation added by `accfd2637`. `338630864`'s hunk is **inert on this document today** (proof in §2.4). |
| **Fix that restores it** | one added condition at line 7177 — `rowHeightTw > pitchTwHere` (§5). Measured: 5.90 → **0.00**, `clean`. |
| **Cost of that fix** | 7 documents better, 4 unchanged, **3 worse** (`71_invoice_space_aligned_no_rules` +17.49, `03_stamp_vertical_90deg` +11.73, `406_passport_mrz_page` +1.42). Under FIXER-BRIEF STEP 5 that is not landable as it stands — §7 says why, and what the landable form is. |

---

## 1. The measurement that pins both ends

Same document, same source PDF, same instrument, engine built from each commit:

| engine | date | `10_stamp_as_image` share5 | signature |
|---|---|---:|---|
| `aa496ebe` — *"the page-top gap moves into w:pgMar w:top"* | 26 Nov | **0.00** | clean |
| `8fb4f5035` — *"table gap spent as w:before (70%)…"* | 27 Nov 02:13 | **0.00** | clean |
| `338630864` — *"a single-line cell is written at its row's height"* | 27 Nov 11:57 | **4.68** | displacement |
| `89263eab0` — *"bound a table's cumulative row excess"* | 04 Dec 03:14 | **4.68** | displacement |
| `accfd2637` — *"the pitch rung is a table-level decision"* | 04 Dec 14:03 | **5.90** | displacement |
| `dab16850b` — HEAD | 08 Dec | **5.90** | displacement |

The 4.68 row is `17.51 / 12.63 / 9.91 / 4.68` (share1/2/3/5) — the row `benchmarks/RANKING.csv`
carried from 27 Nov to 04 Dec, digit for digit. The 5.90 row is the row it carries today. So the
reproduction is exact at both ends, and `8fb4f5035` is cleared: it is the other 27 Nov engine
commit and it measures 0.00.

The same series read out of the committed table (`git log -p benchmarks/RANKING.csv`, the
`10_stamp_as_image` row): `0.0` on every commit from `af0f0de1d` (15 Nov) through `6582e6a76`
(26 Nov), `4.68` at `560986db8` (27 Nov 20:43), `5.9` at `db0f2c128` (04 Dec 16:30).

---

## 2. The commits

### 2.1 `338630864` — introduced it (0.00 → 4.68)

`app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`, in the table-cell loop:

```java
+                int deficitTw = rowHeightTw - cellBeforeTw - cellBoxTw;
+                if (vspan <= 1 && !cell.isEmpty() && rowTwHere > 0 && cellBoxTw > 0
+                        && deficitTw > 0 && deficitTw * 4 <= rowHeightTw) {
+                    cellBeforeTw = rowHeightTw - cellBoxTw;
+                }
```

Measured on a fresh build of `338630864` alone: **4.68**, `17.51 / 12.63 / 9.91 / 4.68`. This is
the hunk that produced the number the table has carried since 27 Nov.

### 2.2 `accfd2637` — deepened it (4.68 → 5.90)

Same file, in the table row loop:

```java
+                    if (!footRoom && pitchRungRows > 1
+                            && rungRepairs(rowHeightTw, pitchTwHere)
+                            && (lowest - topPtHere) <= pitchTwHere / (float) TWIPS_PER_PT) {
+                        footRoom = true;
+                        rungToPitch = true;
+                    }
```

Measured on a fresh build of `accfd2637` alone: **5.90**, `29.00 / 19.91 / 14.30 / 5.90`. Exactly
the row in `RANKING.csv` today.

### 2.3 `560986db8` is a re-measure, not a cause

Its diff touches **only** `benchmarks/RANKING.csv`, `CENSUS.csv`, `CENSUS.md`. Its message: *"the
gate has refused every commit since 33863086 landed, because RANKING.csv was measured on d28ca751
and the tree is a05b20eb"*. So the table was stale and the re-measure published the truth. Naming
this commit as the regression would be a category error — it is the messenger. This is the one
place the brief's warning ("a rise can also be the baseline's own error") nearly applies, and it
does not: the rise it published is reproduced by the engine build it names.

### 2.4 `338630864`'s hunk is inert here **today** — do not revert it and expect this document back

`MAX_FILL_TW = 48` (`DocxWriter.java:510`, added 08 Dec) now bounds the deficit-fill, and this
document's shortfall is 70 tw. I verified the hunk does nothing on this document at HEAD by
disabling it in the fill guard (`&& deficitTw <= MAX_FILL_TW` → `&& false`): the score stays
**5.90**, unchanged. Reverting `338630864` alone would leave 10_stamp_as_image at 5.90.

So: `338630864` is the commit that **created** the regression, and `accfd2637` is the hunk that
**is doing the damage on the tree today**. A fix must address the second. (And `accfd2637` could
only bite here *because* of the first: the rung's `rungToPitch` flag exists solely to switch the
`338630864` fill off.)

---

## 3. Is the 15 Nov number a baseline error? No — but the engine behind it is unrecorded

The brief asks whether the 15 Nov `0.00` was measured on a different engine fingerprint. Facts:

* `benchmarks/STATE.json` at every 15–17 Nov commit carries `"engine": null`. **No engine stamp was
  recorded at all** until 18 Nov (`228d9c1`), and the first commit+fingerprint pair is 18 Nov
  (`2945cb0+0e592953a0`). So the exact engine behind the 15 Nov row is **not recorded** anywhere.
* That is the only gap. The number itself is not stale: a build of `aa496ebe` — an engine *eleven
  days newer* than the 15 Nov row — reproduces **0.00** on this document today, and `aa496ebe` is
  the engine `STATE.json` names for the 26 Nov table (`"engine": "aa496ebe"`), whose row is also
  0.00.
* The `4.68` that replaced it is reproduced exactly by `338630864`, the engine `STATE.json` names
  for the 27 Nov table (`"engine": "33863086+02d20ac38b"`).

Conclusion: the rise is engine movement, not a table artefact. The baseline's own error is ruled
out by reproducing both endpoints. (The only thing I cannot state is *which* engine produced the
15 Nov row — see Open questions.)

---

## 4. What actually moves the document

The document is one page: a letterhead, a 7-row ruled table, a footer, and 15 anchored drawings.
Instrumenting the row loop (out-of-tree build, prints only) on HEAD:

```
R r=0 pitchTw=360 rowH=360 under=14.4 foot=false nRows=7      (all 7 rows identical)
```

* The page's own row pitch is **360 tw = 18.0 pt**. The engine's declaration is **360 tw** — already
  exactly the pitch.
* `footRoom` is **false** (only 14.4 pt of the 18.0 pt row is text), so the rung's own gate refuses
  the row.
* The `accfd2637` relaxation overrides that refusal: `laidTw(360) = 375 > 360` and
  `laidTw(350) = 360 ≤ 360`, so `rungRepairs` says yes and `footRoom` is forced true.
* `rowHeightTw -= 10` → every row is declared **350 tw** instead of the page's 360.

What each reader does with that declaration:

| declared | Google (`laidTw`) | LibreOffice |
|---:|---:|---:|
| 350 | 360 | 350 |
| **360** | **375** | **360** |
| 370 | 390 | 370 |

`laidTw()` is Google's staircase: Google lays a declared `w:trHeight` in the **next 15-tw bucket
up**. LibreOffice honours the declaration. So on LibreOffice — **the renderer `share5` is measured
on** — declaring 350 where the page drew 360 makes every row 0.5 pt short, and the shortfall
accumulates down the table. Rendered and measured against the source (text blocks, text-keyed):

| row | 26 Nov engine | HEAD (rung firing) |
|---|---:|---:|
| header | +0.70 pt | +0.70 pt |
| item 1 | +0.80 | +0.30 |
| item 3 | +0.70 | −0.80 |
| item 6 | +1.50 | −1.50 |
| footer | −1.70 | **−4.70** |

A constant offset became a ramp of −0.5 pt per row: 5.90 share5, `content-present-partly-displaced`.

### 4.1 The rung can only ever fire on a declaration that is already right for LibreOffice

`rungRepairs(rowH, pitch)` requires `laidTw(rowH) > pitch` **and** `laidTw(rowH − 10) ≤ pitch`.
Enumerating it (Java `Math.round` semantics) over the band around each pitch:

```
pitch 300 -> fires for rowH - pitch in [-7 .. +2]
pitch 360 -> fires for rowH - pitch in [-7 .. +2]
pitch 400 -> fires for rowH - pitch in [-17 .. -8]
```

It **never** fires when the declaration is meaningfully over the pitch. And when it does fire, the
declaration is at (or under) the page's pitch — which is exactly the case where LibreOffice lays the
row correctly and the rung's −10 tw can only shorten it. **On the LibreOffice leg the rung is
provably never a repair: it is neutral (row not pitch-bound) or harmful (0.5 pt/row).** It repairs
Google, because Google rounds the same declaration up a bucket. The two readers cannot both be
satisfied by one declaration; `accfd2637` chose Google, and the published score is LibreOffice's.

---

## 5. The minimal change

`app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`, line **7177** (HEAD `dab16850b`).

```diff
--- a/app/src/main/java/com/kavopdf/app/engine/DocxWriter.java
+++ b/app/src/main/java/com/kavopdf/app/engine/DocxWriter.java
@@ -7174,7 +7174,12 @@
                     // price-list-2col-dense-right-aligned).
-                    if (!footRoom && pitchRungRows > 1
+                    // THE RUNG GIVES BACK A BUCKET THE DECLARATION CARRIES. Where the declaration
+                    // is at or under the page's own pitch there is no bucket to give back: the
+                    // rung then only shortens a row that a reader honouring the declaration
+                    // (LibreOffice, the renderer share5 is measured on) already lays at the pitch.
+                    // rungRepairs() is unsatisfiable in that band, so this makes the branch
+                    // unreachable for exactly the rows it must not touch (10_stamp_as_image: 360
+                    // declared, 360 pitch, 5.90 -> 0.00).
+                    if (rowHeightTw > pitchTwHere
+                            && !footRoom && pitchRungRows > 1
                             && rungRepairs(rowHeightTw, pitchTwHere)
                             && (lowest - topPtHere) <= pitchTwHere / (float) TWIPS_PER_PT) {
                         footRoom = true;
```

Nothing else changes. `rungToPitch` stays declared and stays `false`, so the fill guard at
`DocxWriter.java:7686` (`&& !rungToPitch`) is untouched and remains correct; `MAX_FILL_TW` is
untouched, which is what keeps `06_rect_paid_stamp_red_transparent` clean (§7).

Deleting the six-line block instead is **equivalent** — `rungRepairs` is unsatisfiable once
`rowHeightTw > pitchTwHere`, so both forms produce identical XML. I measured both: `10` → 0.00,
`71` → 30.02, identical to the digit. The condition form is offered because it states the reason.

Measured on `10_stamp_as_image` with this exact diff:

```
10_stamp_as_image   share1 2.60  share3 0.57  share5 0.00  share10 0.00  median 0.96  max 2.88  clean/none
```

share5 **0.00**, signature `clean`. Not byte-identical to the 26 Nov output (share1 2.60 vs 0.89,
max_pt 2.88 vs 2.40) because other post-26-Nov commits remain in the tree; the score is restored,
the page is not reverted.

---

## 6. Blast radius — measured, one document at a time

Every row below is a fresh build + fresh conversion + fresh score, HEAD versus HEAD-with-§5.
The `HEAD` column agrees with `benchmarks/RANKING.csv` for every document.

### Better (7)

| document | HEAD | with fix | Δ |
|---|---:|---:|---:|
| `41_coloured_headings_white_bg` | 14.14 | **0.00** | −14.14 |
| `365_recipe_card` | 13.84 | **0.02** | −13.82 |
| `marksheet-subject-left-marks-right` | 16.80 | **4.68** | −12.12 |
| `10_stamp_as_image` | 5.90 | **0.00** | −5.90 |
| `14_stamp_chars_positioned_td` | 5.08 | 3.89 | −1.19 |
| `07_stamp_over_table` | 2.70 | 1.81 | −0.89 |
| `59_landscape_mixed_portrait` | 0.01 | 0.00 | −0.01 |

### Unchanged (4)

| document | HEAD | with fix |
|---|---:|---:|
| `303_discharge_summary` | 0.00 | 0.00 (share1 2.88 → 1.31, i.e. slightly better) |
| `06_rect_paid_stamp_red_transparent` | 0.00 | **0.00** |
| `11_stamp_with_signature_image` | 2.77 | 2.77 |
| `72_bank_statement_no_rules_right_amounts` | 0.16 | 0.16 |

### Worse (3) — this is what refuses the commit

| document | HEAD | with fix | Δ |
|---|---:|---:|---:|
| `71_invoice_space_aligned_no_rules` | 12.53 | 30.02 | **+17.49** |
| `03_stamp_vertical_90deg` | 22.32 | 34.05 | **+11.73** |
| `406_passport_mrz_page` | 2.03 | 3.45 | **+1.42** |

**The stamp family, which is what the question asked about:** `10_stamp_as_image` restored to 0.00,
`07_stamp_over_table` and `14_stamp_chars_positioned_td` improved, `11_stamp_with_signature_image`
and `06_rect_paid_stamp_red_transparent` untouched, `03_stamp_vertical_90deg` **worse**. So the fix
is *not* a stamp-family fix; it is a table-row-height fix that happens to reach the stamp family
through the table it sits on. All three stamp documents the question names are table documents —
the stamp is the anchored picture over them, and the ink that moves is the table's text.

---

## 7. Why the rung cannot be fixed properly by a rule, and what the landable form is

### 7.1 The rule cannot tell the documents apart — its inputs are identical

I dumped every quantity the relaxation reads, for the document it must stop touching and the
document it must keep touching:

```
10_stamp_as_image                     pitchTw=360 rowH=360 under=14.4 foot=false nRows=7
71_invoice_space_aligned_no_rules     pitchTw=360 rowH=360 under=14.4 foot=false nRows=10
03_stamp_vertical_90deg (table 1)     pitchTw=240 rowH=240 under=9.6  foot=false nRows=3
```

`10` and `71` are **identical in every input the branch reads**. There is no condition expressible
in `rowHeightTw / pitchTwHere / lowest / topPtHere / pitchRungRows` that keeps `71` and drops `10`.
The rung "improves" `71` for an accidental reason: without it, `71`'s rows sit a constant **+4.1 pt
low** (its table top is misplaced — a different defect), and the rung's −0.5 pt/row ramp partially
cancels that constant. Rendered, text-keyed, `71`:

| row | without rung | with rung (HEAD) |
|---|---:|---:|
| item 1 | +4.10 | +1.80 |
| item 3 | +4.10 | +0.80 |
| item 6 | +4.10 | −0.70 |
| total line | +11.80 | +6.00 |

A constant error replaced by a tilt. That is why `71` reads 12.53 → 30.02: it is an already-broken
document (`content-present-wholly-displaced`, OPEN) whose two errors were partly cancelling. The
same is true of `03_stamp_vertical_90deg` (22.32, OPEN).

### 7.2 The repo has already refuted the wholesale version of this — and mine is not that

`FINDINGS/ROW1-RELAXATION-REVERT-MEASURED-AND-REFUTED-08DEC-fixer.md` (08 Dec, attempt 4 of 5)
removed **all three halves** — the `pitchRungRows` pre-pass, the `rungToPitch` flag, *and* the
relaxation branch, restoring the deficit-fill rule to unconditional — and measured it on all 243
documents: **11 better, 15 worse**, including `06_rect_paid_stamp_red_transparent 0.00 → 6.90`,
`03_stamp_vertical_90deg +11.10`, `406_passport_mrz_page +4.76`, `59_landscape_mixed_portrait
+3.46`. It was reverted.

My change is **not** that change: it leaves the fill guard and `MAX_FILL_TW = 48` in place, so the
`338630864` fill stays suppressed on these rows. The difference is measurable and large. (The middle
column is the 08 Dec tree's *after* value, not a HEAD measurement — that attempt ran before
`MAX_FILL_TW` existed, so it is the closest available like-for-like, and it is what refused the
patch.)

| document | wholesale revert (08 Dec, refuted) | this change |
|---|---:|---:|
| `10_stamp_as_image` | 4.68 | **0.00** |
| `06_rect_paid_stamp_red_transparent` | 6.90 (was 0.00) | **0.00** |
| `59_landscape_mixed_portrait` | 3.47 (was 0.01) | **0.00** |
| `406_passport_mrz_page` | 6.79 | 3.45 |
| `03_stamp_vertical_90deg` | 34.38 | 34.05 |

Two of the three casualties of the refuted attempt are gone. The third (`03`) and `71` remain, and
they are why I do not claim this is landable.

### 7.3 What would make it landable

1. **Gate the relaxation as a Google-leg construct.** It models `laidTw()` — Google's bucket
   staircase — and it is only ever a repair for a reader that rounds a declaration up. The repo
   already lands reader-specific constructs this way (`d7449f4a7`, *"pitch-in-line, gated and off by
   default"*; 30 `p2w.*` properties, `ENGINE-FLAGS.md`). Put the relaxation behind a property
   defaulting **off** and have the Google leg set it. Caveat, checked: `tools/p2w-bench/gverify.py`
   and `grender.py` currently pass **no** `-Dp2w.*` arguments, so the Google leg would need wiring
   for the repair to survive — that is a second, small change and it is why I did not write it here.
2. **Fix `71` and `03` underneath.** `71`'s table top sits 4.1 pt low without the rung; `03`'s
   first table (pitch 240) behaves the same way. Both are `18_displacement`-class defects that the
   rung is masking. Until they are fixed, any removal of the rung exposes them.
3. **Then a corpus pass.** My blast radius is 14 documents measured by hand, chosen from the
   population the rung's own comments and the 08 Dec finding name. It is not 243. `screen.py` over
   `content-present-partly-displaced` plus a full `gate.py --budget 250` is what decides.

I did not run a corpus pass — the run's owner is measuring in the same tree and the brief forbids
it. Everything above that is a number, I measured; everything that is a projection, I have said so.

---

## 8. Method, so this is checkable

* Clone at `dab16850b`; corpus fetched with `tools/p2w-bench/corpus-fetch.sh` → 244 PDFs, 0 missing.
* Engine built with `tools/p2w-bench/build-engine.sh` (JDK from Adoptium, PDFBox-Android from Maven
  Central, both on the sandbox allowlist) — this only builds the *tree* engine.
* **Bisect engines were never built in the clone.** Each variant extracts
  `git show <rev>:app/src/main/java/com/kavopdf/app/engine/*.java` into
  `/scratch/work/bisect/<label>/src`, compiles against the same stubs/libs, and converts that one
  PDF with `ConvertAll`. So `git log` order, dates and content are all that is trusted; no
  `git checkout` ever touched the tree.
* Scoring: `benchmarks/p2w.py:measure_doc(source, docx)` — the same function `measure1.py` calls.
  Sanity: `measure1.py 10_stamp_as_image` on the tree engine printed `5.90`, matching
  `RANKING.csv`; my out-of-tree build of HEAD printed the same `5.90 / 29.00 / 19.91 / 14.30`.
* Renders for §4 and §7: `soffice --convert-to pdf` on the two `.docx`, 150 DPI, text blocks keyed
  by their own text and diffed against the source PDF's blocks.
* **Repo state at the end: unmodified.** `git status --porcelain` empty; HEAD still `dab16850b`; no
  commit, no push, no fetch of refs, nothing deleted. Two files (`tools/p2w-bench/RUN-LOG.md`,
  `TRACE.md`) were rewritten by the tooling while I measured and were restored with
  `git checkout --`; `tools/engine-verify/{out,libs}` are gitignored build output and were left.

---

## One-line answer

`10_stamp_as_image`'s regression is engine commit **`accfd2637`** ("the pitch rung is a table-level
decision", 04 Dec) acting on the fill introduced by **`338630864`** (27 Nov): the `rungToPitch`
relaxation at **`DocxWriter.java:7177-7182`** forces a 10-twip rung on all 7 rows of a table whose
declaration (360 tw) already equals the page's pitch, so LibreOffice lays every row 0.5 pt short and
the error ramps down the table (0.00 → 4.68 → 5.90); the minimal fix is one added condition —
`if (rowHeightTw > pitchTwHere && !footRoom && pitchRungRows > 1 …)` — which restores the document
to **share5 0.00 / clean** and also takes `41_coloured_headings_white_bg` 14.14 → 0.00,
`365_recipe_card` 13.84 → 0.02 and `marksheet-subject-left-marks-right` 16.80 → 4.68, at the cost of
`71_invoice_space_aligned_no_rules` 12.53 → 30.02, `03_stamp_vertical_90deg` 22.32 → 34.05 and
`406_passport_mrz_page` 2.03 → 3.45.

---

## Open questions

* **Which engine produced the 15 Nov `0.00` row.** `benchmarks/STATE.json` carries `"engine": null`
  for every commit from 15–17 Nov; the first engine stamp is 18 Nov. I verified 0.00 against the
  26 Nov engine (`aa496ebe`), not against the 15 Nov one. If the exact 15 Nov engine matters, it
  cannot be recovered from this repository — it was never recorded.
* **Whether the Google leg is allowed to lose `18_displacement` on these rows.** §7.3 option 1 (gate
  the relaxation off by default, wire `gverify.py` to set it) is the only form I can see that
  restores this document *and* keeps the Google repair, and it needs a decision about which reader
  the declaration should be written for — that is a policy call, not a measurement.
* **The full corpus number for §5.** 14 documents measured by hand, not 243. The population the
  rung actually fires on is not enumerated anywhere in the repo; enumerating it needs either a
  `-Dp2w.*` census in the row loop over a full conversion, or `screen.py` plus a corpus pass.

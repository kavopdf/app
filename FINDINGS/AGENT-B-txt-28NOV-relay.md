agent: B  class: txt  run: 28NOV23:18

# .txt half — root cause of the documents that are NOT clean

Repo at `5f30935` ("claim: fixer takes the slot"), shallow clone, one commit, so no history is
available for "which change closed what".

---

## 0. The brief's premise is stale by eight days — the number is 5, not 27

The task states **186 of 213 clean, 27 not**. That is the state at **2026-11-20 22:38**
(`tools/p2w-bench/txt/HISTORY-TXT.jsonl:6`). The newest state in the store is **209 of 214 clean,
5 failing**, at **2026-11-28 13:48** (`txt/HISTORY-TXT.jsonl:45`, `txt/STATE-TXT.json`, and the
rows of `txt/RANKING-TXT.csv`).

The population also moved from 213 to 214: `Prakashan_Print_Fidelity_Handbook` was added from
`benchmarks/corpus-extra/` on 27 Nov (`FINDINGS/CELL-BEFORE-AND-THE-BLIND-GATE-27NOV.md:117-124`,
`txt/UNMEASURED-TXT.json` → `scored_not_in_marks`). `txt/HISTORY-TXT.jsonl:37` is the first line
with `scored: 214`.

So: **5 documents, 214 measured, 97.7 % clean.** Everything below is on that state.

### The store disagrees with itself, and here is which file is newest

| file | what it says | age evidence | verdict |
|---|---|---|---|
| `txt/RANKING-TXT.csv` | 214 rows, 5 failing, 209 clean | agrees with `STATE-TXT.json` (`at 2026-11-28 13:48`) and the last `HISTORY-TXT.jsonl` line (13:48) | **NEWEST — use this** |
| `txt/RESTAMP-TXT.jsonl` | last row per document: the same 5 failing, verifier `3b519a476caa741e` | its `txt_mtime` runs to 2026-11-28 16:32; `3b519a476caa741e` is the sha256 of today's `verify_txt.py` (I computed it) | agrees with RANKING — corroborates |
| `txt/STATE-TXT.json` | 209 clean / 5 failing / 214 scored, `at 2026-11-28 13:48` | own field | current |
| `txt/HISTORY-TXT.jsonl` | 45 gate runs; last is 209/5 at 13:48 | own field | current |
| `txt/CENSUS-TXT.csv` | 208 clean / **6** failing, including `305_vaccination_certificate` | 305 is **clean 7/7** in RANKING (`txt/RANKING-TXT.csv`, row `305_vaccination_certificate,7,7,0,0,`) | **one document behind** |
| `txt/DEFECT-CLASSES-TXT.md` | 208/6, six documents, `t08_line_order` class open | same 305 row | **one document behind** — its own header claims it was grouped from `RANKING-TXT.csv`, which no longer contains 305 |
| `txt/CAUSES-TXT.json` | 305 with `failed: 1, failed_ids: ["t08_line_order"]` | same | **one document behind** |
| `txt/UNMEASURED-TXT.json` | `clean 208, failing 6`, instrument sha `9f988a43056f` | same generation as CENSUS | **one document behind** |
| `txt/RATCHET-TXT.json` | universe `9f988a43056f`; 62 documents are better today than their mark, 0 worse, 1 with no mark | see §5.3 | **stale, and its universe no longer matches the instrument** |
| `txt/RANKING-TXT-BASELINE.csv` | **byte-identical** to `RANKING-TXT.csv` (md5 `cfb1687a1eb05f7788189c001bfb8150`, both) | see §5.2 | **overwritten; carries no information** |
| `txt/BOTH-WATCH.json`, `txt/DOCX-WATCH.json` | 2026-11-18 19:58 / 21:56 | own fields | not a score |

What closed 305 on 28 Nov is **not determinable from the repo** (shallow clone, one commit). Its
diagnosis is recorded as an engine fix at `PdfToWord.java:1278-1279` (containment test instead of a
midpoint test) in `FINDINGS/txt-9-failures-diagnosis-26NOV.md:392`; the store shows clean moving
208 → 209 between `HISTORY-TXT.jsonl:40` (05:28, 208 clean) and `:41` (12:54, 209 clean).

---

## 1. The exact failing list, with the check(s) that fail

Source of every count below: `tools/p2w-bench/txt/RANKING-TXT.csv` (columns `applicable,passed,failed,
abstained,failed_ids`), corroborated row-for-row by the newest `txt/RESTAMP-TXT.jsonl` row for each
document (all stamped `verifier: 3b519a476caa741e`, i.e. today's `verify_txt.py`). Independently
reproduced by running the read-only `tools/p2w-bench/step_txt.py` ("214 scored, 5 failing, 209 clean").

| # | document | applicable | passed | failing check(s) | the store row |
|---|---|---:|---:|---|---|
| 1 | `Prakashan_Print_Fidelity_Handbook` | 11 | 7 | `t01_word_accuracy`, `t03_symbols`, `t07_symbol_counts`, `t12_word_invention` | `RANKING-TXT.csv` |
| 2 | `041122-Account_Opening_Form` | 10 | 7 | `t06_encoding`, `t09_page_furniture`, `t12_word_invention` | `RANKING-TXT.csv` |
| 3 | `Account_Opening_Form_Fillable_filled` | 10 | 7 | `t06_encoding`, `t09_page_furniture`, `t12_word_invention` | `RANKING-TXT.csv` |
| 4 | `600_reviewed_invoice_with_annotations` | 8 | 7 | `t12_word_invention` | `RANKING-TXT.csv` |
| 5 | `601_fillable_admission_form` | 7 | 6 | `t01_word_accuracy` | `RANKING-TXT.csv` |

12 check-failures over 5 documents. `abstained` reads 0 on all 214 rows — that column is broken, see
§5.1.

**The store does not record per-check values** — `RANKING-TXT.csv` keeps only counts and failed ids
(`txt_rank.py:11-17`). Every per-check number quoted below therefore comes from `FINDINGS/`, and I
name the file each time. Where no run has measured a number, I say so rather than reconstruct one.

---

## 2. Defect classes, by check, with counts and the kind of fix

| rank | class | docs | which documents | kind of fix |
|---:|---|---:|---|---|
| 1 | `t12_word_invention` | **4** | Prakashan, 041122, Account_Opening_Form_Fillable_filled, 600 | **(a) writer — but three unrelated constructs in one check, and two of the three are blocked on the .docx** (see §3.1) |
| 2= | `t06_encoding` | 2 | 041122, Account_Opening_Form_Fillable_filled | **(a) writer, and the repo has measured it as a wall** — no route from the file (§3.3) |
| 2= | `t09_page_furniture` | 2 | 041122, Account_Opening_Form_Fillable_filled | **(b) checker** — the population is asymmetric; the .txt is not the thing that is wrong (§3.2) |
| 2= | `t01_word_accuracy` | 2 | Prakashan, 601 | **split**: 601 is (a) writer with an (b) instrument half (§3.4); Prakashan is (a) writer, construct not identified |
| 5= | `t03_symbols` | 1 | Prakashan | (a) writer — a drawn non-ASCII character is missing from the .txt |
| 5= | `t07_symbol_counts` | 1 | Prakashan | (a) writer — same population as t03 (a short count, not an invented character) |

Ties at 2 are real and I do not break them silently: t12 is unambiguously first at 4. For the
required "top 2 classes" I take **t12 (4 docs)** and **t09 (2 docs)**, and I give t06 and t01 the same
treatment in §3.3/§3.4 so the tie costs nothing. My reason for taking t09 over t06 as the second: it
is the only one of the three 2-document classes whose fix is (b) a checker change and therefore has
no .docx exposure at all.

**Why class rank is the wrong unit for this store.** Rank by document count assumes one fix per
class serves every document under it. Here it does not, because 4 of the 5 documents fail 3–4 checks
and a check cannot be cleared into a clean document on its own. Only **600** (1 check) and **601**
(1 check) are single-class documents. The class table above therefore overstates what each fix buys;
§4 gives the document-level arithmetic, which is the one that decides the score.

---

## 3. The top two classes: the code path, what it does today, what it should do

### 3.1 `t12_word_invention` — 4 documents, three unrelated constructs

The check itself: `verify_txt.py:1564-1576` compares the **non-space character multisets** of
`glyph_truth(pdf)` and the `.txt` and fails on `sum((txt_c - src_c).values()) != 0`
(`verify_txt.py:1572`). Gate: `WORD_INVENTION_MIN_CHARS = 200` (`verify_txt.py:196`). One surplus
character fails a document.

**(i) `600_reviewed_invoice_with_annotations` — 83 surplus characters, all annotation `/Contents`.**

- Measured attribution (`FINDINGS/28dAtxt-01-T12-ANNOTATION-SURPLUS-IS-83-28NOV-relay.md:10-18`):
  83 = 30 (`Rate for HSN 8536 confirmed with PO.`, the sticky note's `/Contents`, which no page
  draws) + 53 (`Checked against PO 4471. Quantity on line 3 raised from 20 to 25.`, the `/FreeText`
  box's `/Contents`, written a second time on top of its own `/AP`). Deficit 0.
- The code path: `PdfToWord.java:956-966`. `annotationRuns(pdPage)` (`PdfToWord.java:2456`) returns
  every annotation's `/Contents` as a `Run`; the loop guards it with **one** test only —
  `flat.contains(ar.text…)` against the page's own content-stream text (`:957-959`). It does **not**
  consult the appearance that `readAnnotationAppearances()` (`:929`) already read into the page as
  glyphs. So a box whose `/AP` draws the words gets them twice (the 53), and a note whose `/AP` draws
  an icon gets its metadata as body text (the 30). The sibling loop nine lines up
  (`PdfToWord.java:939-952`, form values) carries the missing guard at `:947`
  (`if (drawnByAppearance(apDrawn, v)) continue;`); the annotation loop does not.
- **Today:** hoist every annotation `/Contents` whose text is not in the page's own text layer.
  **Should:** hoist only what the page does not already draw — add the same `drawnByAppearance(apDrawn,
  ar.text)` guard to `:956`, and keep only the subtypes that print their `/Contents` (`FreeText`,
  `Stamp`) in `annotationRuns`.
- Both halves are written, in `tools/p2w-bench/PATCHES/600-annotation-runs-subtype-25NOV.patch`, and
  the hunks still apply to today's tree at the same line numbers (`@@ -957,6 +957,15 @@` and
  `@@ -2460,6 +2469 @@`). **Measured**: applied and rebuilt, surplus 83 → 0, deficit 0 → 0, 600 goes
  **8 applicable / 8 passed** (`28dAtxt-01-…:30-34`). **Not landed**: `regress.py --check` refuses
  because the docx table is stamped on a different engine and the .docx half cannot be re-measured in
  a slot that cannot upload to Drive (`28dAtxt-01-…:36-42`).
- Also refuted and not to be retried: dropping annotation paragraphs from the `.txt` via a
  `Para.meta` flag (`PATCHES/txt-meta-annotation-26NOV-relay.patch`) — measured, it produces deficit
  8, because `Approved` is drawn by the stamp's `/AP` and t12 counts a missing character as well as an
  extra one (`28dAtxt-01-…:46-56`).

**(ii) `041122-Account_Opening_Form` + `Account_Opening_Form_Fillable_filled` — 14 surplus characters
each, table cell carry-on.**

- Measured (`FINDINGS/25NOV-CELL-CARRY-GUARD-t12-vs-content-2005.md:10-11`): 14 invented characters
  on each form. Attribution in that file is "the surplus is one `Y`" (`:16`) welded to
  `(Authorised signatory)`; the 28 Nov note describes the same 14 as "`(Authorised signatory)` written
  twice plus a `Y` welded onto the signatory line" (`28dAtxt-01-…:74-76`). **The two descriptions of
  the 14 disagree on its composition; the number 14 is the same in both, and no run in the repo
  breaks it down character by character.** I use 14 and do not invent a breakdown.
- The code path: `PdfToWord.java:7904-7907`, inside `tableFromCells` (`:7822`). A glyph whose centre
  misses every cell (`:7898-7903`) is **carried into the previous cell** when it is within
  `max(9 pt, 1.1 × size)` of the previous glyph's end (`:7906`) — with **no test that the glyph still
  belongs to the table at all**. On the form, the date row `D D M M Y Y Y Y` is the last cell, the
  table's right edge is x=145.0 and `(Authorised signatory)` starts at x=153.46, so every following
  glyph chains on and the last cell's text becomes `(Authorised signatory)Y` (`25NOV-CELL-CARRY-…:20-25`).
- **Today:** carries any glyph that follows the last in-cell glyph closely, past the cell and past the
  table. **Should:** carry only a glyph that is still inside the cell (or, at minimum, inside the
  table) — one added clause on `:7906`.
- Measured: broad guard `g.x <= group.get(prevCell)[2] + 2f` → t12 clears on both forms
  (`25NOV-CELL-CARRY-…:44-50`). **Not landed**, because the same clause costs content on two other
  documents (see §4.2). Narrow guard (table edge instead of cell edge) measured **identical**, so the
  discriminator is not geometry (`:96-100`); the remaining candidate is "same text line or a different
  baseline" (`:102-108`), which no run has executed.

**(iii) `Prakashan_Print_Fidelity_Handbook` — 88 surplus characters, seam unidentified.**

- Only attribution in the repo: "88 chars, last page, the right-hand label/value column printed twice
  (`DATE OF ISSUE`, `TIME, IST`, `REVISION RECORD`, the colophon). Attributed, not root-caused: the
  engine seam that emits that block twice is unidentified" (`28dAtxt-01-…:78-80`).
- **The producing code path is not determinable from the repo.** No finding names a file:line for it,
  and I will not guess between `PdfToWord`'s table/cell path, its block-order path and `TxtWriter`'s
  `appendTable`/`appendPara` from a prose description.

### 3.2 `t09_page_furniture` — 2 documents, and it is the checker

- Measured on both forms: `owed=29` drawn in band, `present=125` counted in the `.txt`, FAIL
  (`FINDINGS/t09_page_furniture-BAND-ARM-IS-ZERO-AND-THE-PATCH-IN-FINDINGS-IS-REFUTED-26NOV-fixer.md:9-11`;
  per-key `D` 8/33, `Date` 3/6, `M` 6/45, `Y` 12/41 at `:24`).
- The code path: the **source** population is restricted to the top/bottom 12 % band —
  `verify_txt.py:1409-1412` (`ln["y"] <= h*FURNITURE_BAND or ln["y"] >= h*(1-FURNITURE_BAND)`,
  `FURNITURE_BAND = 0.12` at `:180`), and to keys that repeat on ≥ 3 pages and contain a letter
  (`:1423-1424`, `FURNITURE_MIN_PAGES = 3` at `:184`). The **.txt** population is *every line of the
  file*: `txt_furniture = Counter(_furniture_key(ln.strip()) for ln in lines)` (`:1425`), and
  `present += txt_furniture.get(key, 0)` (`:1441`) is compared to `owed` at `:1442`.
  **The two sides are different populations.** A form value that repeats in the body — a gender `M`,
  a `Yes`, a `Date` column header — is charged as a surplus copy of a running head that the page only
  drew three times in the band.
- **Today:** "present" means "this folded key occurs anywhere in a 5,684-line file". **Should:**
  "present" means "this folded key occurs on a line that belongs to the page's top or bottom band" —
  i.e. each `.txt` line must be aligned to the drawn line it came from and inherit that line's `y`
  before it is counted. That aligner does not exist in `verify_txt.py`; `_ruler` (`:1026`) pairs runs
  to lines for `t02`/`t08` but does not hand back a per-line `y`.
- Measured: with band-restricted `present`, both documents read **29 = 29, element for element**
  (`t09_page_furniture-BAND-ARM-…:81`). **Not landed** because the author would not land an
  instrument change that moves documents without a full 214-document re-measure (`:82-86`).
- Two candidate patches are already **refuted and must not be reused**: the band arm in
  `FINDINGS/t09-FIX-band-scoped-present-and-no-one-char-keys.patch` splits the `.txt` on U+000C and
  finds **one segment** on the real file, so it reads **0 of 29** instead of 125 of 29
  (`t09_page_furniture-BAND-ARM-…:15-30`); and dropping one-character keys alone leaves
  `Date` 6 vs 3, still FAIL (`:32-38`).
- The "the .txt loses 21 values" claim in `FINDINGS/T09-CALLS-FORM-VALUES-PAGE-FURNITURE-25NOV.md` is
  **refuted**: the PDF draws `DDMMYYYY` as one letter-spaced `Tj` and the source counts one occurrence
  per *glyph*, while the `.txt` side counts letters inside words the writer exploded one character per
  line. Two populations, not a loss (`t09_page_furniture-BAND-ARM-…:40-66`). This matters for §4 —
  it is why the fix is the checker and not the writer.

### 3.3 `t06_encoding` — 2 documents, a measured wall (tied 2nd, covered for completeness)

- Measured on 041122: `source=47477 glyphs, txt=127 defects` — 127 U+FFFD replacement characters
  (`FINDINGS/ACCOUNT-FORMS-LIGATURES-BECOME-UFFFD-25NOV.md:5-9`). 127 in each form, 254 in the
  corpus, 2 of 213 documents affected (`:30-34`).
- The code path: `verify_txt.py:1256-1263`. The pass condition is `not enc_err and fffd == 0 and not
  bom`. The 127 are not a decode failure — the bytes are valid UTF-8; they are the character the
  **writer** emits. `PdfToWord.processTextPosition` trusts the font's `/ToUnicode`, which maps the
  four ligature CIDs to `U+FFFD` outright (`FINDINGS/05-CHARS-EXTRA-FFFD-NO-GLYPH-NAME-28NOV-fixer.md:7-30`).
- **Today:** the `.txt` prints `O�ce`, `Sta�`, `Identi�cation` for the 127 ligature sites.
  **Should:** expand the ligature to its component letters.
- **Why it cannot be done from this file, measured twice on 28 Nov:** the glyph name is unrecoverable
  (`post` table absent, `cmap` table absent, `getEncoding()` null — `05-CHARS-EXTRA-FFFD-NO-GLYPH-NAME-28NOV-fixer.md:32-42`);
  and the geometric route is a guess — **0 of 127 occurrences resolve uniquely** at ±0.02 em, 87
  ambiguous, 40 with no candidate (`:57-62`; `FINDINGS/ligature-identity-UNRECOVERABLE-2350.md:60-80`).
  A real fix needs an external reference (the Effra outlines plus a shape matcher, or a word list),
  neither of which is in this repository (`ligature-identity-UNRECOVERABLE-2350.md:78-82`).
- So this is (a) a writer defect in principle, and **(c) in practice: it does not move without a
  reference the repo does not have.** Do not let a run spend another slot on it.

### 3.4 `t01_word_accuracy` — 2 documents, two different constructs

**`601_fillable_admission_form` — 97.6 %, 2 of 82 words lost: two ticked checkboxes.**
The page draws a ZapfDingbats `0x33` (a check mark) inside two widget `/AP /N` appearance streams;
`PDFTextStripper` walks content streams only, so the marks never reach the model
(`FINDINGS/601-tick-is-a-widget-appearance-2342.md:5-30`). The writer deliberately emits nothing for a
ticked box (`PdfToWord.java:2564-2568`: "A box that is on says nothing a reader can read, so it
contributes nothing"). The check, meanwhile, counts the tick as the **digit `3`** because
ZapfDingbats is deliberately not decoded (`verify_txt.py:103-106`). See §5.5 — half of this failure is
the instrument.
Fix (a): walk widget `/AP /N` and emit a tick — measured (`FINDINGS/t01-601-general-counted-twice-1148-f1x.md:60-74`:
601 t01 96.4 → 98.8, and 100.0 / 7-of-7 with the reader guard), blast radius 0 of 211 failed sets, but
the `.txt` grows 51 → 188 lines of blank-line spam and the `.docx` paragraph count moves, so it was
not committed (`:90-104`). The known correction for the spam is to put widget glyphs in `lines` /
`lineX` and leave `lineY` empty, as the ring-glyph path already does — today at
`PdfToWord.java:4120-4125` ("x only, deliberately. lineY is left empty…"); the 21 Nov note cites that
precedent as `PdfToWord.java:4155`, a line the tree has since moved past
(`t01-601-general-counted-twice-1148-f1x.md:81-88`).
Fix (b), the cheap one: stop counting a widget-appearance tick as a word — see §5.5.

**`Prakashan_Print_Fidelity_Handbook` — no measured number.** t01 lost words plus t03/t07 mean the
document genuinely loses characters (the t01 character-deficit guard at `verify_txt.py:1139-1142`
clears a "lost" word only when the non-space character multiset has no deficit, so a t01 failure here
is a real loss). Which words, and which non-ASCII character t03/t07 lose, is **not determinable from
the repo** — no run has measured this document's per-check values, and it entered the corpus on 27 Nov
(`FINDINGS/CELL-BEFORE-AND-THE-BLIND-GATE-27NOV.md:117-124`).

---

## 4. What becomes clean, and what could get worse

### 4.1 Predicted/measured clean gain, per class

| class | fix | documents that become CLEAN | basis |
|---|---|---|---|
| t12 — 600 only | `PATCHES/600-annotation-runs-subtype-25NOV.patch` | **600_reviewed_invoice_with_annotations** → **CLEAN (8/8)** | **measured**, `28dAtxt-01-…:30-34` |
| t12 — the two forms | carry-on guard at `PdfToWord.java:7906` | **none.** t12 clears on both, but both still fail `t06` and `t09` | measured, `25NOV-CELL-CARRY-…:44-52` |
| t12 — Prakashan | unidentified | **none** even if fixed (it fails 4 checks) | `RANKING-TXT.csv` |
| t09 | band-scoped `present` at `verify_txt.py:1425` | **none on its own.** Both forms still fail `t06` and `t12` | measured 29=29, `t09_page_furniture-BAND-ARM-…:81` |
| t06 | no route from the file | **none** — and it is the gate on both forms | `05-CHARS-EXTRA-FFFD-NO-GLYPH-NAME-28NOV-fixer.md:57-62` |
| t01 — 601 | widget `/AP` walk, or the reader route in §5.5 | **601_fillable_admission_form** → **CLEAN (7/7)** | measured 100.0 / 7-of-7, `t01-601-general-counted-twice-1148-f1x.md:70-74` |
| t01/t03/t07 — Prakashan | unknown | unknown | — |

**The arithmetic that matters:** the maximum this half can reach is **211 of 214 (98.6 %)**.
- 600 and 601 are one patch each and take the store from 209 → **211**.
- `041122` and `Account_Opening_Form_Fillable_filled` need **t06 + t09 + t12** together; t09 and t12
  are both solved on paper and t06 is a measured wall, so **they cannot become clean** without an
  external ligature reference. Do not count them in any forecast.
- `Prakashan` needs **four** checks and has no root cause for three of them.

So **211/214 is the ceiling, and 5 → 3 is the realistic target**, not 5 → 0. A run that plans for
214/214 on the .txt is planning for a ligature-recovery project it has already measured and rejected.

### 4.2 Documents that could get WORSE

1. **`itr-computation-with-slab-table` and `mutual-fund-statement` — from the t12 carry-on guard.**
   Measured: `chars_missing` 0 → 2 and 0 → 3, `text_recall` 100.00 → 99.88 and 100.00 → 99.91,
   `order_share` 99.49 → 99.36 (`25NOV-CELL-CARRY-…:60-74`). Both are at `chars_missing = 0` today, so
   this is a real content regression by the project's own rule, and it is the whole reason the patch
   did not land. The narrow (table-edge) variant is **not** a way out — same four documents, same
   numbers (`:96-100`).
2. **Any document that currently passes `t09` only because body occurrences pad `present`.**
   `present` is counted over the whole file today (`verify_txt.py:1425`), so `present == owed` can hold
   with body lines standing in for missing band copies. Restricting `present` to the band can only
   lower it, so a document whose band copies are genuinely short would flip from PASS to FAIL. **Which
   documents is not determinable from the repo** — `RANKING-TXT.csv` records failed ids only, never
   per-check values, so the margin each of the 212 passing documents has on t09 is not in the store.
   This is exactly why the 26 Nov run refused to land it without a full re-measure
   (`t09_page_furniture-BAND-ARM-…:82-86`), and that refusal is correct.
3. **Both forms, under the refuted band patch** — `present` falls from 125 to **0** of 29 owed
   (`t09_page_furniture-BAND-ARM-…:24-30`). Still FAIL, now for the opposite reason, and a reader of
   the store would think the .txt had lost its furniture.
4. **601, under the widget `/AP` walk** — no check moves (t02 and t08 abstain there) but the `.txt`
   goes 51 → 188 lines of blank-line spam (`t01-601-general-counted-twice-1148-f1x.md:88-94`). Worse
   for the user, invisible to the bench.
5. **600, under the 600 patch** — the one risk is `50_annotation_text`, a **Google** check that asks
   for an annotation's `/Contents` string exactly; the code comment at `PdfToWord.java:2352-2356`
   records that suppressing the hoist would delete the only copy of `Approved`. The patch keeps `Stamp`
   and is case-sensitive precisely to avoid that, and 600's surplus went to 0 with deficit 0
   (`28dAtxt-01-…:18`), so this is a small risk, not a zero one — and it is a **.docx-side** risk that
   a txt-only run cannot see.

---

## 5. Checks that are instrument problems rather than document problems

### 5.1 `abstained` is structurally always 0 — the store cannot report an abstention
`restamp_txt.py:274-275` writes `"abstained": max(0, (r.get("total") or (r["applicable"] +
r.get("abstained", 0))) - r["applicable"])`, but the record it is reading (`restamp_txt.py:190-197`)
has **neither** a `total` nor an `abstained` key, so the expression is always `applicable - applicable
= 0`. Data confirms it: all 214 rows of `RANKING-TXT.csv` read `abstained=0`, while `applicable` is
below 12 on 211 of them (distribution: 9→76 docs, 10→59, 7→53, 8→11, 11→6, 4→5, 12→3, 6→1). Every
document that has a check which did not run is recorded as having abstained from nothing.
This is the column the design note calls out as load-bearing (`txt_rank.py:16`, `verify_txt.py:1731`)
— "a check that did not run is not a check that passed".

### 5.2 The baseline is overwritten on every apply, so "vs baseline" compares the store to itself
`restamp_txt.py:277` writes **both** `RANKING-TXT.csv` and `RANKING-TXT-BASELINE.csv` from the same
`rows`. They are byte-identical today (md5 `cfb1687a1eb05f7788189c001bfb8150`), and every
`baseline_failed` in `CENSUS-TXT.csv` equals its `failed`, which is why `DEFECT-CLASSES-TXT.md`'s
"vs baseline" column reads `was 3` / `was 4` for the documents that are failing now. The file is
documented as "written once by `--baseline` and never by scoring" (`txt_rank.py:43`, and
`txt_rank.py:139-155` refuses to overwrite without `--force`) — so `--apply` is the leak. Any
regression claim that reads the baseline column is reading a self-comparison.

### 5.3 The ratchet cannot speak: its universe no longer matches the instrument
`RATCHET-TXT.json` is stamped `instrument.sha = 9f988a43056f`. The live universe, computed by the
store's own `instrument.live_universe(True)`, is **`6816a65da518`** (12 ids; I ran it). `txt_rank.py:197`
sets `stale = bool(marks) and marks_universe != live_sha`, and `txt_rank.py:249-256` then returns
**exit 3** without comparing and without raising marks. Consequences: (a) 62 documents are today
better than their recorded mark (0 worse, 1 with no mark — `Prakashan_Print_Fidelity_Handbook`) and
the marks were never raised; (b) "no document got worse" is not
currently being proved for the .txt at all. This is a store problem, not a document problem, and it is
the single highest-leverage fix in the whole half — a gate that cannot speak cannot protect the 209.

### 5.4 `t09_page_furniture` — asymmetric population (§3.2)
Cannot pass on a form whose values repeat everywhere, because the check counts body lines as furniture
copies. It is the class-2 fix and it is a checker change.

### 5.5 `t01_word_accuracy` on 601 — the check asks for a digit the page never prints
`verify_txt.py:103-106` states ZapfDingbats is deliberately not decoded and "falls back to its
declaration". For 601 that declaration is `3` — the ZapfDingbats **code** for a check mark, not the
character the page draws (`601-tick-is-a-widget-appearance-2342.md:44-46`: "`3`, which is the ZapfDingbats CODE, not the
character. A tick is not the digit three. Both sides need the same answer or neither is honest"). So t01 charges the writer for not
printing a `3` that Google Docs and the user never see. The check **can** pass — by printing a lie —
which is worse than one that cannot pass. Either side may move: teach `glyph_truth` the ZaDb mapping,
or stop counting widget-appearance ticks as words. That is a one-line class of change with no engine
exposure, and it clears 601 without the `.docx` moving.

### 5.6 `t06_encoding` is labelled as a decode check but is a content check
The pass condition (`verify_txt.py:1256-1263`) is `no enc_err and no U+FFFD and no BOM`. A `.txt`
carrying U+FFFD **is** valid UTF-8 and decodes perfectly, so the name and the docstring ("the bytes
decode as the UTF-8 the writer declares", `verify_txt.py:230`) describe a different question from the
one asked. The verdict is still right for the user — `O�ce` is corruption a reader sees — so this is a
labelling problem, not a pass/fail problem. The reported pair is also not a comparison: source =
47,477 **glyphs walked**, `.txt` = 127 **defects counted**. Keep the verdict, rename the check.

### 5.7 `t11_page_breaks` — the check is fine, its docstring is eight days out of date
`verify_txt.py:1507-1516` still says "0 of the 211 documents carry a separator… this check fails every
multi-page document until the writer lands the separator". `TxtWriter.java:87` now emits `"\f\n"` at
every page boundary (and `:114-118` records why U+000C is exempt from the control-byte strip), and
**no document fails t11** in the current table. A run that trusts the comment will re-do finished work.

### 5.8 An unresolved contradiction in the store's own line counts
`FINDINGS/t09_page_furniture-BAND-ARM-…:60-62` records 041122's `.txt` as **5,684 lines against 1,193
source lines** (4.8×), with 274 single-character lines. `t04_structure` fails when
`len(lines)/src_lines` leaves `[1/1.5, 1.5]` (`verify_txt.py:1228-1230`, `MAX_LINE_DRIFT = 1.5` at
`:167`), and t04 **passes** on 041122 today (`RANKING-TXT.csv`: failed ids are t06/t09/t12 only). Either
the line explosion was fixed between the 26 Nov engine (`025fe9deda5ac7b1`) and today's
(`b030e6edde531cbf`, `ENGINE-STAMP.json`) or those two numbers were taken from different files.
**Which is not determinable from the repo.** It matters, because the t09 aligner's cost depends on it.

---

## 6. Ranked recommendation

| # | action | class | gain | risk |
|---:|---|---|---|---|
| 1 | Re-stamp `RATCHET-TXT.json` under the live universe (`6816a65da518`) — or record why it moved | instrument | the .txt gate can speak again | none |
| 2 | Land `PATCHES/600-annotation-runs-subtype-25NOV.patch` after re-measuring the `.docx` table | t12 | **+1 clean (600)** | 600's `50_annotation_text` (Google) |
| 3 | Clear 601 by the reader route (§5.5): stop counting a widget-appearance ZaDb code as a word | t01 | **+1 clean (601)** | none on the engine; a reader-only change must be re-stamped over 214 |
| 4 | Build the aligner and band-scope `present` (`verify_txt.py:1425`), re-measuring all 214 first | t09 | 0 clean alone; it is a prerequisite for the two forms | §4.2(2) — unquantified PASS→FAIL surface |
| 5 | Prakashan: identify the seam that emits the last-page column twice | t12/t01/t03/t07 | unknown | 4 checks; no root cause exists |
| — | Do **not** attempt t06 (ligature) or the carry-on guard again | t06/t12 | 0 | measured walls / measured docx regressions |

---

## 7. Not determinable from the repo

- Which change closed `305_vaccination_certificate`'s `t08` on 28 Nov (shallow clone, one commit).
- The exact character composition of the 14 surplus characters on the two Account forms (the two
  findings describing it disagree; only the number 14 is common).
- The engine seam that duplicates Prakashan's last-page column, and Prakashan's per-check values.
- Which documents would flip PASS → FAIL under a band-scoped `t09` (the store keeps no per-check
  values, only failed ids).
- Whether 041122's `.txt` is still 4.8× the drawn line count (§5.8).
- Any current per-check source/txt value for any document: those live only in dated `FINDINGS/` notes,
  never in `txt/`.

## 8. Open questions

- `50_annotation_text` (Google) vs `t12_word_invention` (.txt) disagree on whether a note's
  `/Contents` belongs in the document. That is a product decision, and it decides whether 600's 30
  characters are a defect or a feature.
- Is a tick in a `.txt` worth a character at all? The answer picks between the engine fix and the
  reader fix for 601.
- Is 211/214 an acceptable .txt target, or is the ligature wall to be broken with an external
  reference (Effra outlines + shape matcher)? Nothing in this repository can decide it.

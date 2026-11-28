# The 5 .txt-failing documents — per-document root cause and code location

**29 Nov 2026.** Repo `kavopdf/app`, shallow clone at HEAD. Read-only: nothing modified, no engine build run,
nothing committed. Engine measured: `b030e6edde531cbf` (`tools/p2w-bench/txt/ENGINE-STAMP.json`). State:
**214 scored, 209 clean, 5 failing, 97.7 %** (`txt/STATE-TXT.json`, `at 2026-11-29 00:00`; last two
`txt/HISTORY-TXT.jsonl` lines read 209/5 at 23:53 and 00:00).

## 0. Step 2 — the ranking file in the brief is stale, and says so itself

`tools/p2w-bench/RANKING-TXT.csv` has **64** rows with `failed != 0`, not 5; its own
`RANKING-TXT.csv.README` calls it *"STALE … frozen … at the first whole-corpus txt pass (64 failing)"* and
names the live store `tools/p2w-bench/txt/RANKING-TXT.csv`. That store has 214 rows and exactly **5**
failing, and agrees with `STATE-TXT.json` and the newest `txt/RESTAMP-TXT.jsonl` row per document (verifier
`3b519a476caa741e`); it is the file used below. It keeps counts and check ids only — no per-check values
(`txt_rank.py` writes five columns; `verify_txt.py --json` detail goes to `/tmp`). Every per-check
**number** below is therefore quoted from a named `FINDINGS/` file with its engine; nothing is reconstructed.

## 1. The five documents and their 12 check-failures

| # | document | applicable | passed | failing check(s) |
|--:|:--|--:|--:|:--|
| 1 | `Prakashan_Print_Fidelity_Handbook` | 11 | 7 | `t01_word_accuracy`, `t03_symbols`, `t07_symbol_counts`, `t12_word_invention` |
| 2 | `041122-Account_Opening_Form` | 10 | 7 | `t06_encoding`, `t09_page_furniture`, `t12_word_invention` |
| 3 | `Account_Opening_Form_Fillable_filled` | 10 | 7 | `t06_encoding`, `t09_page_furniture`, `t12_word_invention` |
| 4 | `600_reviewed_invoice_with_annotations` | 8 | 7 | `t12_word_invention` |
| 5 | `601_fillable_admission_form` | 7 | 6 | `t01_word_accuracy` |

`t12` is the dominant failure on **4 of 5**, as the brief states. Only 600 and 601 fail one check each; the
other three fail 3–4, so no single check's fix makes them clean.

## 2. What the failing checks measure (`verify_txt.py`, this HEAD)

`t01` (1105-1146, `MIN_ACCURACY` = **99.0** at 175): lost words only; a "lost" word is forgiven when the
non-space character multiset has no deficit. `t03` (1215): every source non-ASCII character present.
`t06` (1256-1261): pass iff `not enc_err and fffd == 0 and not bom` — U+FFFD is counted, not only decode
errors. `t07` (1270-1291): per-character multiplicity, both directions. `t09` (1404-1444, `FURNITURE_BAND`
0.12 at 180, `FURNITURE_MIN_PAGES` 3 at 184): `owed` = drawn occurrences **in the top/bottom 12 % band**,
`present` = `Counter(_furniture_key(ln.strip()) for ln in lines)` over **every line of the whole file**,
pass iff equal. `t12` (1564-1576, gate `WORD_INVENTION_MIN_CHARS` 200 at 196):
`invented_chars = sum((txt_c - src_c).values())` over **non-space characters**, case-sensitive, pass iff 0.

The t09 asymmetry *is* that check's defect: source population is the band, .txt population is the file.
Measured on both Account forms at `owed=29, present=125`, per key `D` 8/33, `Date` 3/6, `M` 6/45, `Y`
12/41 (`FINDINGS/t09_page_furniture-BAND-ARM-IS-ZERO-AND-THE-PATCH-IN-FINDINGS-IS-REFUTED-26NOV-fixer.md:9-24`).

## 3. Per document

### 3.1 `600_reviewed_invoice_with_annotations` — t12, 83 surplus chars, annotation `/Contents`

Measured **83** invented characters, deficit 0, attributed char-for-char as **30 + 53**
(`tools/p2w-bench/FINDINGS/28dAtxt-01-T12-ANNOTATION-SURPLUS-IS-83-28NOV-relay.md:10-18`): 30 =
`Rate for HSN 8536 confirmed with PO.` (a `/Text` sticky note's `/Contents`; no page draws it); 53 =
`Checked against PO 4471. Quantity on line 3 raised from 20 to 25.` (a `/FreeText` box's `/Contents`,
written a second time on top of its own `/AP`, which is already read into the page). Code, verified here:

```
956:            for (Run ar : annotationRuns(pdPage)) {
957:                if (flat.contains(ar.text.replaceAll("\\s+", " ").toLowerCase(Locale.ROOT))) {
958:                    continue;
960:                Para p = new Para();
961:                p.runs.add(ar);
962:                p.top = 0;
963:                page.blocks.add(p);
```

Producer `annotationRuns` (**2456**) filters only `isHidden()`, `PDAnnotationWidget`, empty `/Contents` —
**no subtype filter**: `2463: String c = ann.getContents();`. Why both halves: `readAnnotationAppearances()`
(called 929, defined 2239) adds to `apDrawn` only text it recovered —
`2323: if (text.length() > 0) drawn.add(text.toString());` — so a note whose `/AP` draws an icon
contributes nothing and must be excluded by subtype, while the `/FreeText` box *is* drawn by its `/AP` and
duplicates unless the 957 loop consults `apDrawn`. The sibling form-value loop already has that guard:
`947: if (drawnByAppearance(apDrawn, v)) continue;`. **Fix measured:**
`PATCHES/600-annotation-runs-subtype-25NOV.patch` → surplus **83 → 0**, 600 reads **8/8 passed**;
reproduced independently in `FINDINGS/t12_word_invention-BOTH-DOORS-28NOV-fixer.md` (.txt 75 → 72 lines).
Not landed: `PdfToWord.java` is in the docx fingerprint and the docx half cannot be re-measured in a slot.

### 3.2 `041122-Account_Opening_Form` + 3.3 `Account_Opening_Form_Fillable_filled` — one document, twice

One 9-page PDF plus its filled variant, identical store rows; `FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md`:
*"the same 9-page document (one carries 352 widget values) … one cause, not two."*

**(a) t12 — 14 surplus characters each: table cell carry-on.** Measured 14 on each form
(`tools/p2w-bench/FINDINGS/25NOV-CELL-CARRY-GUARD-t12-vs-content-2005.md:10-11`). The repo's two
descriptions of *what* the 14 are disagree — "the surplus is one `Y`" (`:16`) vs "`(Authorised signatory)`
written twice plus a `Y` welded onto the signatory line" (`28dAtxt-01-…:74-76`). **No run breaks the 14
down character by character; not verified.** Code, `tableFromCells` — a glyph whose centre misses every
cell is carried into the previous cell on proximity alone, with no test that it is still in the table:

```
7904:            if (hit < 0 && prevCell >= 0 && Math.abs(g.y - prevY) <= 0.5f
7905:                    && g.x >= prevRight - 1f
7906:                    && g.x - prevRight <= Math.max(9f, Math.max(g.size, prevSize) * 1.1f)) {
7907:                hit = prevCell;
```

Measured geometry (`25NOV-CELL-CARRY-…:20-25`): the date row `D D M M Y Y Y Y` is the last cell, the
table's right edge is x = 145.0, `(Authorised signatory)` starts at x = 153.46, so every following glyph
chains on and the last cell becomes `(Authorised signatory)Y`. Second half (**inferred, code-verified at
both ends**): the duplicate suppressor keys a body line on the cell's exact normalised text —
`1431: String key = norm + "\u0000" + fontOf(t, r, c);`, body kept at `1466: if (!inTable) body.add(line);`
— so once the weld changes the cell string, the body line no longer matches and survives as a `Para`;
`TxtWriter.write` then writes the `Table` (99) *and* the `Para` (103). Consistent with the recorded model
dump for this page (`[TABLE] ROW [… (Authorised signatory)Y]` **plus** `[PARA] L1 x=133.05 (Authorised
signatory)`); the weld→key-mismatch link itself is inference. **Fix:** one clause on 7904-7907. Measured:
`t12` clears on both forms (`25NOV-CELL-CARRY-…:44-52`), but the broad guard cost characters on
`itr-computation-with-slab-table` and `mutual-fund-statement`; the narrow (table-edge) variant measured
identical, so the discriminator is not geometry, and "same text line vs different baseline" (`:96-108`)
was never executed.

**(b) t06 — 127 U+FFFD each: the Effra ligature wall.** Measured `source=47477 glyphs, txt=127 defects`,
one per ligature glyph (ff 13, fi 89, ffi 23, ffl 2) whose `/ToUnicode` maps the CID to U+FFFD outright
(`FINDINGS/ACCOUNT-FORMS-LIGATURES-BECOME-UFFFD-25NOV.md`; `TXT-ROOT-CAUSES-18-AGENTS-24NOV.md`). The
bytes are valid UTF-8 — the character the writer emits is the defect. Code, `processTextPosition`:

```
2101:            String u = tp.getUnicode();
2108:            if (f0 != null && isJunk(u)) {
2109:                String again = decodeThroughFont(tp, f0);
2110:                if (again != null && !isJunk(again)) u = again;
```

The letters are unrecoverable from the file, measured twice: no `post`, no `cmap`, `getEncoding()` null;
geometrically **0 of 127** resolve uniquely at ±0.02 em (87 ambiguous, 40 no candidate)
(`FINDINGS/05-CHARS-EXTRA-FFFD-NO-GLYPH-NAME-28NOV-fixer.md:32-62`). It needs an external reference
(Effra outlines + shape matcher, or a word list) absent from this repo. **This is the gate on both forms:
they cannot go clean at any price.**

**(c) t09 — the checker, not the writer** (§2). With band-restricted `present` the forms read **29 = 29,
element for element** (`t09_page_furniture-BAND-ARM-…:81`). The fix belongs in `verify_txt.py` (an aligner
giving each .txt line the `y` of the drawn line it came from — it does not exist), **not** in
`app/src/main/java`. Two candidate patches are already refuted and must not be reused (`:15-38`).

### 3.4 `601_fillable_admission_form` — t01, two ticked checkboxes

Measured **97.6 %, 2 of 82 words lost** (`tools/p2w-bench/FINDINGS/txtB-01-txt-half-28NOV-relay.md` §3.4)
against 99.0; before the reader guard, 96.4 % with 3 lost — `3`, `3`, `General`
(`FINDINGS/601-tick-is-a-widget-appearance-2342.md:5`). The `General` duplicate is already fixed — guard in
tree at `verify_txt.py:723` (`if t.strip() and t.strip() not in walked:`). What remains is the two ticks:
the page draws a ZapfDingbats `0x33` inside two checkbox widget `/AP /N` streams (`601-tick-…:10-30`), and
`PDFTextStripper` walks content streams only, so they never reach the model. The engine drops a ticked box
deliberately, `PdfToWord.java:2564-2568`:

```
2566:                // so it contributes nothing; the state is form structure, and 51_form_fields
2567:                // reads it from the .docx's own field list.
2568:                return null;
```

The check counts the tick as the **digit `3`** because ZapfDingbats is deliberately not decoded
(`verify_txt.py:103-106`) — half this failure is the instrument's: a .txt carrying a real tick would still
lose 2 of 82 words. **Fix (a):** walk widget `/AP /N` — measured 96.4 → 98.8, and **100.0 / 7-of-7 with the
reader guard** (`FINDINGS/t01-601-general-counted-twice-1148-f1x.md:60-74`), 0 of 211 documents' failed sets
changed — but the .txt grows 51 → 188 lines of blank-line spam because appearance glyphs enter the pitch
model (`TxtWriter.appendPara:542`, `560: int blanks = Math.round((ly - lastY) / pitch) - 1;`); the known
correction is to put widget glyphs in `lines`/`lineX` with `lineY` empty, as the ring-glyph path does.
**Fix (b):** stop charging a widget-appearance tick as a word, in `verify_txt.py`.

### 3.5 `Prakashan_Print_Fidelity_Handbook` — four checks, one attribution, no root cause

Only attribution for `t12`: **88 surplus characters, last page, the right-hand label/value column printed
twice** (`DATE OF ISSUE`, `TIME, IST`, `REVISION RECORD`, the colophon) — *"Attributed, not root-caused: the
engine seam that emits that block twice is unidentified"* (`28dAtxt-01-…:78-80`; also
`t12_word_invention-BOTH-DOORS-28NOV-fixer.md:53`, which adds the extras are upper-case-weighted — `2` x7,
`e` x7, `I` x6, `S` x5, `E` x4, `T` x4, `A` x3, `N` x3, `C` x3 — "the shape of a heading or a running head
emitted twice"). Both annotation doors leave it at 88. **Code location: not verified.** No finding names a
file:line and I will not guess between `tableFromCells`/`buildTables` (`PdfToWord.java:7822`, `8915`), the
block-order path and `TxtWriter.appendTable`/`appendPara` from prose. Hypothesis only, worth measuring
first: the same cell/body double-emission shape as §3.2 (exact-text key at 1431 + weld) — **untested**.
`t01`/`t03`/`t07` here have **no measured values at all**: the document entered the corpus on 27 Nov from
`benchmarks/corpus-extra/` and no run has measured its per-check numbers. Known direction: t03/t07 mean a
drawn non-ASCII character is missing, and t01's deficit guard clears a lost word only when the character
multiset has no deficit — so this document genuinely loses characters. Which words, which character: **not
determinable from the repo.**

## 4. The dominant failure, t12: the write path, quoted

`t12` counts surplus characters in the file, so the path is model → `TxtWriter`. **`TxtWriter` invents
nothing: it writes what `page.blocks` holds**, tables and paragraphs, per page:

```
 59:    public static void write(PdfToWord.Result result, File out) throws IOException {
 87:                    sb.append("\f\n");                    // page boundary, on its own line
 95:                for (Object block : pageOrder(page)) {
 96:                    if (block instanceof PdfToWord.Table) {
 99:                        appendTable(sb, (PdfToWord.Table) block, charW, endSnap);
103:                        lastY = appendPara(sb, (PdfToWord.Para) block, charW, pitch, lastY, null, snap, lastLine);
```

`appendPara` (542) carries a duplicate guard, but only for a *consecutive identical* line at the same x and
y — which is why a hoisted annotation paragraph, written elsewhere in the block order, survives it:

```
565:            if (last != null && trimmed.equals(last.text)
566:                    && Math.abs(lx - last.x) <= 0.01f && Math.abs(ly - last.y) <= 0.01f) {
567:                continue;
587:            sb.append(trimmed).append('\n');
```

So the four t12 documents come from three producers, all in `PdfToWord.java`:

| document(s) | producer | line |
|:--|:--|:--|
| 600 | `annotationRuns` + the 956 hoist loop (no subtype filter, no `drawnByAppearance`) | 956-966, 2456-2471 |
| 041122, Fillable | `tableFromCells` carry-on; the `cellText` key then no longer matches the body line | 7904-7907, 1431, 1466 |
| Prakashan | **not identified** | not verified |

Two of the three live in `PdfToWord.java`, which is in the docx fingerprint — hence patches on disk rather
than commits.

## 5. Causes already established — not re-derived

* `FINDINGS/TXT-READER-DROPS-THE-PAGE-SEPARATOR-27NOV-fixer.md` — writer emits `\f\n` (now
  `TxtWriter.java:87`), the reader used to drop it; keeping it measured **12 failing check-instances before
  and after, 0 documents moved**. That patch is in this tree (`verify_txt.py:1002`). Unblocks nothing alone.
* `FINDINGS/TXT-SPLITS-A-LETTER-SPACED-LINE-INTO-ONE-LINE-PER-GLYPH-28NOV-relay.md` — the letter-spaced
  seal, the `t04`/`t08` granularity trade, and the two-hunk `hoistLastPara` fix that took 305 to PASS (27 of
  214 .txt differ; 305 the only mover). That is why 305 is clean and **not** one of the five — do not
  re-open it. Its limit: do not land the merge; the two Account forms "will not go clean on the merge alone".
* `FINDINGS/TXT-CACHE-EXCLUDES-TXTWRITER-SO-A-TXT-FIX-MEASURES-AS-NOTHING-28NOV.md` — `corpus-convert.py:136`
  `DOCX_EXCLUDES = ("TxtWriter.java",)` makes a `TxtWriter` edit convert nothing (use `corpus-slice.py
  --force`), and after `restamp_txt.py --apply` the baseline is new-against-new and cannot fail: diff the
  store, not the gate line.
* `tools/p2w-bench/FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md` — per-class causes: t09 is the checker,
  t02/t01 largely reference-side, t12's character-multiset correction, t06 engine + reference together,
  600's annotation path named to the line, 305's ring midpoint test (`PdfToWord.java:1278-1279` there).

## 6. What the fixes buy

600 → one patch, measured 83 → 0: **209 → 210**. 601 → widget `/AP` walk plus the blank-line correction,
measured 100.0: **210 → 211**. 041122 / Fillable → need `t12` + `t09` + `t06` together and t06 has no route
from the file: **cannot become clean** without an external ligature reference. Prakashan → four checks,
three without a root cause: **no forecast**. Ceiling on this half is **211/214 (98.6 %)**; realistic target
**5 → 3**, not 5 → 0.

## 7. Not verified, stated as such

* Prakashan's producing code path for the 88 characters — **not verified**, no file:line in the repo; its
  t01/t03/t07 values — **no measurement exists**.
* The 14-character breakdown on the forms — two repo descriptions disagree; **not verified**.
* The weld → `cellText`-key mismatch as *the* mechanism for the forms' `(Authorised signatory)` duplication
  — code-verified at both ends, **inferred** as the mechanism.
* No `.txt` output and no corpus PDF is in this clone (`tools/p2w-bench/` holds tools and the store, not the
  corpus), so no check was re-run here: every number is quoted from the repo's own measurement with the file
  and engine named. `RESULTS.jsonl` and `gverify/*.json` are **.docx-side** (engine `eca9020` /
  `a05b20eb05fe0fc8`, 59-check universe) and were not used as .txt evidence.

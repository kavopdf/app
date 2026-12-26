# ROW RANK — the 7 frozen rows the gate still owes: attempts, last outcome, and whether an untried engine lever is recorded

26 Dec 2026 · agent, read-only · repo `kavopdf/app`, shallow clone at
`acad8a99cc68b1302e1c0c3cb4ca253fdf289f63` (2026-12-26 16:54 UTC). Engine in the tree:
`658d89848a3cca19` (`tools/p2w-bench/txt/ENGINE-STAMP.json`).

Nothing was built, converted, run or modified: no engine, no corpus, no `snapshot.py`, no
`gverify.py`, no state file. Every number below is read from
`tools/p2w-bench/ATTEMPTS.json`, `tools/p2w-bench/skip.py`, `tools/p2w-bench/GATE-SNAPSHOT.json`,
`benchmarks/gverify/*.json` (as counted by the committed agent reads named below) and the
`FINDINGS/` files cited in each row.

Attempts are `skip.py::attempts_for(d, key)` (sibling-summed over re-keyed keys, `skip.py:235-251`)
and limits are `skip.py::limit_for(key)` → `LIMITS` (`skip.py:38-96`): `defect-group-big` 10,
`defect-group` 6. Measured in the clone: column 3/10, encoding 3/10, field 3/10, font 3/10,
table 5/10, stamp 4/10, image 2/6. No row is at its limit, so no row is closed by route (b).

---

## The answer, in one line

**None of the seven has an untried engine lever recorded in `FINDINGS/` at this HEAD.**

The one lever `FINDINGS/` ever named for any of these rows as untried — the encoding row's fourth
rule in `verify_txt.glyph_truth` — is **not an engine lever** (it is the measurer,
`tools/p2w-bench/verify_txt.py`, not `app/src/main/java/.../engine/`), and it is **now spent**: it
was attempt 2 on that row, 26 Dec 12:18 IST, outcome **kept**, and its code is in the tree
(`verify_txt.py:1265` `_content_ops`, `:1283` `_actualtext_groups`, `:1376` `_trace_code_text`,
called at `:1955-1978`, `stats["actualtext_glyphs"]`). `FINDINGS/26DEC-AGENT-FROZEN-ROWS-NEXT-ATTEMPT-AND-CLOSABILITY-26DEC-agent.md:41`
still lists it as the row's untried lever; that line is stale against the ledger — the ledger's
`outcomes` for the row is `["reverted", "kept", "reverted"]` and the code is in HEAD.

So the ranking below orders the seven by **how strong the nearest recorded next step is**, and
says "no untried lever recorded" where that is the answer. Nothing is invented to fill a cell.

---

## The ranked table

| # | row | attempts / limit (left) | last measured attempt — outcome | untried engine lever recorded in FINDINGS/ | can fixing this row alone make any document clean? |
|---|---|---|---|---|---|
| 1 | `defect-group-big:encoding` | **3 / 10** (7) | attempt 3, 26 Dec 18:20 IST — **reverted**. `PdfToWord.dropRetellings`: 1 of 244 docxml moved (Prakashan); .txt `t12` 89 surplus chars → 0; Google Prakashan 29/47 → 28/47, `13_text_colours` newly FAILING | **no untried engine lever.** The one lever on record was the measurer rule (`verify_txt.py` `glyph_truth`, named at `FINDINGS/26DEC-encoding-actualtext-insertion-rule-agent.md:3`) — **spent, kept, in HEAD**. Next recorded step is a **measurement**, not a lever: HEAD's own colour-mass for Prakashan (`FINDINGS/26DEC-AGENT-FROZEN-ROWS-NEXT-ATTEMPT-AND-CLOSABILITY-26DEC-agent.md:75-76`, quoting the attempt-3 finding, which is **not in the tree**) | **No** — the group owns no Google check (vacuous); clean count stays 28/244 (`FINDINGS/26DEC-defeB-03-WHICH-FROZEN-ROW-CAN-MAKE-A-DOCUMENT-CLEAN-26DEC-agent.md:45`) |
| 2 | `defect-group-big:table` | **5 / 10** (5) | attempt 5, 26 Dec 01:02 IST — **reverted**. v2 pre-table spacer (`w:line`→1) gated on `Ctx.pageHasPicture`: 127 of 244 docxml moved; Google +11 checks on 10 docs, 13 lost, **3 new page-count refusals** (330, 344, 406) | **no untried engine lever recorded** — `FINDINGS/26DEC-table-next-arm-agent.md:7`: "**Answer: none — every named engine lever on this row is refuted**" (18 levers tabulated, §5). The nearest recorded item is **measurement-side and not this row's attempt**: a page-side band test in `tools/p2w-bench/tablechecks.py` (`_page_rects` `:67-71`, `measure` `:180-190`), `26DEC-table-next-arm-agent.md:149-171` | **No** — 15 of 244 fail the row's own checks, and all 15 also fail `18_displacement` |
| 3 | `defect-group-big:stamp` | **4 / 10** (6) | attempt 4, 26 Dec 17:31 IST — **reverted**. Single-anchor pre-turned outline (`rot=lineAngle`, custGeom turned −lineAngle): LO gains kept, but 03 `share@5` 22.64 → 23.89, ink clipped | **no untried lever recorded** — `FINDINGS/26DEC-AGENT-FROZEN-ROWS-NEXT-ATTEMPT-AND-CLOSABILITY-26DEC-agent.md:120`: "None names a fifth lever". Attempts 2, 3, 4 were **built and measured**, and refused by the ratchets, not by a measurement | **No** — own check set is empty in the 48-id registry (vacuous); `35_rotation` still fails on 2 of 244 |
| 4 | `defect-group-big:column` | **3 / 10** (7) | attempt 3, 26 Dec 01:19 IST — **reverted**. `FINDINGS/TXT-P2-RAISED.patch` (162 lines, `PdfToWord.mergeRaisedFragments` + call site in `toLines`): **0 of 244** docxml changed, **0 of 244** .txt sha256 differ | **no untried lever recorded** — the attempt-3 reason says "THE LAST UNTRIED ARM IN THIS ROW IS INERT ON THE WHOLE CORPUS … do not rebuild this arm again"; `FINDINGS/frozen-rows-next-arm-26DEC-agent.md:17` reads "**none named**"; `26DEC-AGENT-FROZEN-ROWS-…-26DEC-agent.md:34` reads "no — 'do not rebuild this arm again'" | **No** — own checks (`60_text_column_right_edge` 55, `62_table_columns` 5) still fail on 56 of 244 |
| 5 | `defect-group-big:font` | **3 / 10** (7) | attempt 3, 26 Dec 01:33 IST — **reverted**. hunk 1 alone of the 22 Dec patch (`if (g.size > 0f && g.sizePt >= 2f * g.size) g.size = g.sizePt;` in `PdfToWord`'s glyph parse loop): 2 of 244 moved; **both 041122 documents REFUSED in Google and LO** (12 pages against the source's 9) | **no untried lever recorded** — the 22 Dec patch is refuted at **both** doses (attempt 2 = emission half, attempt 3 = glyph-field half); `26DEC-AGENT-FROZEN-ROWS-…-26DEC-agent.md:37`: "no — 'Do not rebuild either subset of this patch again'" | **No** — `10_font_sizes` still fails on 10 of 244 |
| 6 | `defect-group-big:field` | **3 / 10** (7) | attempt 3, 26 Dec 01:46 IST — **reverted**. `FINDINGS/TXT-P3-JUSTIFIED.patch` (68 lines, `PdfToWord.toLines` word-gap split): 26 of 244 moved; Google 6 gained / **20 lost**, Google-clean `checkbox-mixed-07` 42/42 → 40/42; .txt 1 newly failing | **no untried lever recorded** — `FINDINGS/26DEC-field row next lever read-26DEC-agent.md:13`: "## Answer: no lever"; `26DEC-FIELD-51-FIELD-VALUES-THREE-FAILURES-ARE-DISPLACEMENT-NOT-LOST-VALUES-26DEC-fixer.md`: "The row closes the only way left: its attempt limit (10)" | **No** — `51_field_values` still fails on 3 of 244 |
| 7 | `defect-group:image` | **2 / 6** (4) | attempt 2, 24 Dec 01:12 IST — **lead** (no change: 0 of 244 `.docx` moved). Attempt 1 landed zip-clock determinism (`DocxWriter.entry()` + `FIXED_ZIP_TIME`) but the ledger still records its outcome as `reverted` | **no untried lever recorded** — the row's own last reason: "Group owns no Google check so no document goes clean from it"; `26DEC-closA-01-…-26DEC-agent.md` marks it vacuous; no file of the group's 14 names any of the four `*image*` checks | **No** — no own check under `findings-group.py::closed_is_measured` (vacuous); the four `*image*` checks fail on 0 of 244 but are never named in the group's files |

Ordering rule, stated so it can be checked: rows with a named-but-spent lever first (encoding),
then a named non-engine next step (table), then a lever that exists but is refused rather than
untried (stamp), then rows whose last attempt explicitly closed the family (column, font, field),
then the row with no check at all (image).

---

## What the attempts already spent proved wrong — per row

Concrete file, function and change, from each row's own `history[]` reason and the findings it
names.

### `defect-group-big:column` — 3 spent, 7 left. All three were the same family.

- **Attempt 1** (24 Dec 00:46, reverted): `FINDINGS/TXT-RESIDUAL-REBASED-05DEC-fixer.patch`, 81
  lines, `PdfToWord.mergeRaisedFragments`. `.txt` clean 240 → 241
  (`legal-pleading-us-02` `t08_line_order` FAIL → PASS), 0 documents worse, non-space chars
  1415/1415 identical, lines 75 → 52. **Refused on the docx leg**: 22 documents'
  `word/document.xml` moved, `eq-mixed-06` `w:drawing`/`wp:anchor` 12 → 36 and XML 59.6 KB → 86 KB,
  `w:before-any` grew on 4 documents; `regress.py --check` REFUSED.
- **Attempt 2** (24 Dec 03:49, reverted): the Google leg of the same patch, all 25 moved documents
  measured: 3 gained a check, **7 lost**, and **2 Google-clean documents became unclean**
  (`70_magazine_drop_cap_photo_caption` 0 → 1 fail, `checkbox-mixed-07` 0 → 1 fail, both
  `18_displacement`). Proved: the `.txt` gain costs 7 Google checks and 2 clean documents.
- **Attempt 3** (26 Dec 01:19, reverted): `FINDINGS/TXT-P2-RAISED.patch`, 162 lines,
  `PdfToWord.mergeRaisedFragments` + its call site in `toLines`. 0 of 244 `word/document.xml`
  changed, 0 of 244 `.txt` sha256 differ, `restamp_txt.py` 244 scored / 0 newly clean. Proved: the
  raised-fragment predicate `isRaisedFragment` **fires on no document in this corpus**, including
  `journal-2col-with-footnotes`, the document it was written for.

### `defect-group-big:encoding` — 3 spent, 7 left. The row has drifted from the .txt measurer into the docx writer.

- **Attempt 1** (24 Dec 04:15, reverted): a new `_actualtext_at` in `verify_txt.glyph_truth` keyed by
  the span's `Tm` x. Census 1028 → 1037, the word became `పిల్లూడా`; `t12` still 1 invented. Proved:
  51 of the page's 57 spans miss the declaration, so an x key maps them to the wrong declaration.
- **Attempt 2** (26 Dec 12:18, **kept**): `verify_txt.py` only — `_content_ops` (tokenizer for
  Tf/Tj/TJ/`'`/`"`/BDC/BMC/EMC), `_actualtext_groups` (content-order walk, `/ActualText` decoded
  utf-16-be, gated on content-stream code count == trace glyph-id count), `_trace_code_text`, and
  rule (4) inside `glyph_truth` after rules 1-3: insert only the surplus characters a declaration
  itself supplies, right to left. `.txt` clean 240 → 241, `script-telugu-03` `t12_word_invention`
  FAIL → PASS, 0 newly failing, `regress.py --check` PASS, txt-gate PASS. **In the tree at
  `verify_txt.py:1265/1283/1376/1955-1978`.**
- **Attempt 3** (26 Dec 18:20, reverted): `PdfToWord.dropRetellings` — drop a table row whose every
  line is already inside another kept table. 1 of 244 docxml moved (Prakashan `8180b764` → `8d7091b1`);
  `t12` 89 surplus chars → 0; **Google Prakashan 29/47 → 28/47, `13_text_colours` newly FAILING**
  (the mass clause: `#1A1A1A` share moved −10.8 %, floor 10 %). Proved: the duplicate field block on
  Prakashan p10 **is** a row-level re-telling and can be removed at the model, but the removal
  crosses the colour-mass floor, and "no narrower variant of this change clears it" (keeping the
  caption in a cell = 0.00 points).

### `defect-group-big:field` — 3 spent, 7 left.

- **Attempt 3** (26 Dec 01:46, reverted): `FINDINGS/TXT-P3-JUSTIFIED.patch`, 68 lines, `PdfToWord`
  `toLines` — a `wordGaps` list and an all-equal-word-gap rule beside the 6 pt outlier floor.
  26 of 244 docxml moved; Google 6 checks gained / **20 lost**, one Google-clean document lost
  (`checkbox-mixed-07` 42/42 → 40/42); `.txt` 0 newly clean, 1 newly failing. Proved: the
  justified-gap split is a net loss in the primary renderer.
- **Attempts 1-2 are not in the ledger**: `attempts: 3` but `history` has one entry (see the ledger
  notes below).
- The row's remaining target: `FINDINGS/26DEC-field row next lever read-26DEC-agent.md` — the 3
  remaining `51_field_values` failures are **displacement, not lost values** (`601_fillable_admission_form`
  and `checkbox-acroform-08` = the `w:before` + hairline-exact construct, `DocxWriter.java:314-425`;
  `Account_Opening_Form_Fillable_filled` = 1,585 `w:sz w:val="2"` runs, the 1-pt floor,
  `DocxWriter.java:11129-11132`). Nothing is lost to put back.

### `defect-group-big:font` — 3 spent, 7 left. The 22 Dec patch is refuted at both doses.

- **Attempt 1** (23 Dec 21:59, reverted, `reason` is an empty string in the ledger).
- **Attempt 2** (25 Dec 22:35, reverted): the 22 Dec patch with **hunk 1 removed** — `drawnPt()` and
  its three emission sites in `runsOf`/`textOf` (`PdfToWord.java`, 44 added lines). 7 of 244 docxml
  moved; Google `041122` 26 → 27/47, `Fillable` 24 → 25/47, `script-tamil-01` 40 → 39/47 (lost
  `25_invisible_text`); **LO: both 041122 documents become `page_count_refused`** (11 pages against
  the source's 9; Fillable 12 against 9). Proved: the emission half alone refuses LO.
- **Attempt 3** (26 Dec 01:33, reverted): **hunk 1 alone** — the one line
  `if (g.size > 0f && g.sizePt >= 2f * g.size) g.size = g.sizePt;` in `PdfToWord`'s glyph parse
  loop. 2 of 244 moved (`041122-Account_Opening_Form`, `Account_Opening_Form_Fillable_filled`); both
  **REFUSED in Google** (12 pages against 9) and LO. Proved: the `sizePt`/`size` split is not a
  page-fit lever at any dose — refusals 0 → 2 in both gates.

### `defect-group-big:table` — 5 spent, 5 left. Nine byte arms in attempts 1-2; the spacer family in 3-5.

- **Attempt 1** (20 Dec 03:11): eight arms on a live Google render of `table-with-no-header-row`.
  Google charges a flat **0.75 pt per ruled table row** and honours no row-height knob the engine
  has (`tcMar` 0, `hRule=exact`, `hRule=atLeast`, `tblBorders sz=2/4/8` all lay 19.15 pt against a
  source 18.40).
- **Attempt 2** (20 Dec 03:14): ninth arm — `tblBorders` all `nil` reaches the source pitch 18.40 but
  costs 148 segments / 7,598 pt against the source's 29 / 14,797.
- **Attempt 3** (20 Dec 03:20): the spacer paragraph before the table (`DocxWriter.java:9317-9334`).
- **Attempt 4** (25 Dec 22:20): `-Dp2w.belowBucket=1` in `DocxWriter`, the 12.75 pt bucket (247 tw)
  declaration — 18 of 244 moved; Google clean 28 → 28, 0 gained, 3 lost. Proved the bucket is real
  (laid pitch moves) and the alternation is not a fix.
- **Attempt 5** (26 Dec 01:02): v2 pre-table spacer (`w:line`→1, `w:before` untouched) gated on
  `Ctx.pageHasPicture`. 127 of 244 moved; Google **+11 checks on 10 documents, 13 lost, 3 NEW
  page-count refusals** (`330_cad_drawing_sheet`, `344_customs_declaration`, `406_passport_mrz_page`,
  2 pages against 1). Proved: the anchored-picture gate is not the discriminator (9 of the 13 losses
  are `59_shape_anchor` on pages the gate let through) — **the v2 spacer lever is closed**.

### `defect-group-big:stamp` — 4 spent, 6 left. One landed; three built and measured, refused by ratchets.

- **Attempt 1** (23 Dec 18:57, **kept** — outcome corrected 26 Dec): `patches/stamp-angle-in-xfrm-rot-22DEC.patch`;
  `DocxWriter.stampBox` writes the tilt as `<a:xfrm rot=lineAngle>`. `STAMP_ROT` is default ON in
  HEAD (`DocxWriter.java:503`, used at `:8536`, `:8558`). Google 10 documents +10 checks (all
  `35_rotation`), 0 lost; LO 9 of 10 gain it, `15_stamp_on_scanned_page` loses `43_within_10pt_x` +
  `59_shape_anchor`. Committed `2449c5171` + `6cfe2fd88`.
- **Attempt 2** (26 Dec 15:43, reverted): **rot-only attribute** in `DocxWriter.stampBox()` —
  keep the AABB box and the run placement, set `boxRot = lineAngle` for a quarter/half turn and
  call the centre form of `anchorShape` (`DocxWriter.java:8828`) so `posOffset` is byte-identical.
  2 of 244 moved; Google 03 36 → 37/44, 04 36 → 37/42 (`+35_rotation`), LO +1 each, **0 lost, 0
  refused**. Refused by the **p2w debt ratchet**: `share@5` 03 22.64 → 25.85, 04 3.28 → 6.94 (a rise
  inside the 6.8 noise floor). Proved: the arm is LO-neutral and clears `35_rotation` in both
  renderers — the blocker is the ink metric, not the check.
- **Attempt 3** (26 Dec 17:29, reverted): **split anchor** — two `wps:wsp` anchors at the same place
  (A: the existing custGeom outline, no rot, no `wps:txbx`; B: a `prstGeom rect` with `a:noFill`, no
  line, the same `txbxContent`, `a:xfrm rot=lineAngle`). 2 of 244 moved; same gains, 0 lost, 0
  refused, `share@5` unchanged. Refused by the **construct ratchet**: 03 `w:drawing`/`wp:anchor`
  22 → 23, 04 16 → 17 against `GOOGLE-SAFE-MARK.json`.
- **Attempt 4** (26 Dec 17:31, reverted): **single-anchor pre-turned outline** — one box,
  `rot=lineAngle`, custGeom turned by −lineAngle about the box centre. LO gains kept, but 03
  `share@5` 22.64 → 23.89: the box is the AABB of the turned frame (108.45 × 121.5 pt) and the
  un-turned frame (121.5 × 108.45 pt) does not fit, so `pt()` clamps to `[0,cx]x[0,cy]` and clips
  (ink 94,938 HEAD vs 94,023 arm; 7,041 xor px in the stamp region). Proved: the extent cannot be
  widened without moving the rotation centre — a dead end.

### `defect-group:image` — 2 spent, 4 left. Both attempts were the same landing.

- **Attempt 1** (24 Dec 00:51): `FINDINGS/docx-zip-clock-reproducibility-30NOV.patch`,
  `DocxWriter.entry()` + `FIXED_ZIP_TIME = 1980-01-01Z`, 27 added lines. Same PDF converted twice
  2 s apart: HEAD gave two different sha256 (`bcf65fe4`, `ee125305`), patched gives `36d234c1` both
  runs; 0 of 244 `.docx` moved. **Landed** (the ledger records outcome `reverted`).
- **Attempt 2** (24 Dec 01:12, outcome `lead`): the same record restated; 0 of 244 `.docx` moved;
  "Group owns no Google check so no document goes clean from it."

---

## Ledger notes a reader of this table should know

1. **Three attempts cite findings that are not in the tree.** The attempt-3 reason strings for
   `defect-group-big:column`, `:font` and `:encoding` name, respectively,
   `FINDINGS/26DEC-COLUMN-ATTEMPT-3-TXT-P2-RAISED-IS-INERT-ON-THE-WHOLE-CORPUS-26DEC-fixer.md`,
   `FINDINGS/26DEC-FONT-ATTEMPT-3-HUNK-1-ALONE-REFUSES-THE-041122-PAIR-IN-GOOGLE-AND-LO-26DEC-fixer.md`
   and `FINDINGS/26DEC-encoA-01-ENCODING-ATTEMPT-3-…-26DEC-fixer.md` (plus
   `26DEC-ENCODING-ATTEMPT-3-dropRetellings-rows-REVERTED-26DEC-fixer.patch`). None of the four
   exists in `FINDINGS/` at this HEAD. `26DEC-AGENT-FROZEN-ROWS-NEXT-ATTEMPT-AND-CLOSABILITY-26DEC-agent.md:63,88,76`
   quotes two of them at line numbers. So for those three attempts the evidence exists **only in
   `ATTEMPTS.json`**; the numbers in this file are taken from the ledger, not from a finding.
2. **`defect-group-big:field` reads `attempts: 3` with one `history` entry** (attempt 3). Attempts 1
   and 2 are not recorded anywhere in the ledger.
3. **`defect-group-big:font` `history[0]` (23 Dec 21:59) has `"reason": ""`.**
4. **`defect-group:image` `history[0]` says LANDED in its reason and `"outcome": "reverted"` in its
   outcome field**; `history[1]` is `lead`. The row's `outcomes` list is `["lead"]` only.
5. **`defect-group-big:stamp` `outcomes` is `["kept","reverted","reverted","reverted"]`** — attempt 1
   was corrected to `kept` on 26 Dec by the fixer that found it (`outcome_corrected_at`,
   `outcome_corrected_why`); `state` is still `open`.
6. **Two 26 Dec agent reads disagree on the ledger's age and both are now behind it.** The one at
   `26DEC-closA-01-…-26DEC-agent.md` reads encoding at 1/10 and stamp at 1/10; the one at
   `26DEC-AGENT-FROZEN-ROWS-…-26DEC-agent.md` reads encoding 3/10 and stamp 4/10 and still calls
   the encoding `glyph_truth` rule "untried". The live ledger values (and `skip.py::attempts_for`)
   are the ones in the table above.

---

## Can any of these rows be closed, and does any of them move the goal?

- **Closing a row, two routes only** (`frozA-01-26DEC-CLOSABILITY-ELEVEN-FROZEN-ROWS-NO-MEASUREMENT-ROUTE-EXCEPT-BOOKKEEPING-agent.md`):
  (a) the row's own Google check falls to 0 of 244 under `findings-group.py::closed_is_measured`
  (the `defect-group-big:annotation` precedent), or (b) the attempt limit is reached and the row is
  skipped (`skip.py`). **No row is at its limit** (nearest: table 5/10, image 2/6), and no row's own
  check is at 0 of 244 (nearest: field 3, font 10). Three of the seven (encoding, image, stamp)
  have **no own check** the rule accepts, so route (a) is vacuous for them.
- **Fixing any one row alone makes no document clean.** `26DEC-defeB-03-WHICH-FROZEN-ROW-CAN-MAKE-A-DOCUMENT-CLEAN-26DEC-agent.md:45`:
  "None of the 8 open frozen rows, fixed on its own, makes a single document clean in Google
  (0 for every row; clean count stays 28/244)." The only counterfactual that moves the gate is
  `18_displacement` (208 documents fail it, 45 fail it alone; fixing it would take clean 28 → 73),
  and its record is `skipped` / PARKED at 43 attempts, last attempt 23 Dec 07:21.
- **The gate today** (as reported by the 26 Dec agent read): Google clean 28 of 244, LibreOffice
  clean 75, 0 refused on both; `.txt` store `tools/p2w-bench/txt/STATE-TXT.json` reads 241 of 244
  clean, 3 failing (`Prakashan_Print_Fidelity_Handbook` `t01`+`t12`, `eq-inline-01` `t01`,
  `legal-pleading-us-02` `t08`).

---

## What was read

- `tools/p2w-bench/OWNERSHIP.md`, `GATE-SNAPSHOT.json`, `ATTEMPTS.json` (the seven rows in full),
  `skip.py` (`limit_for`, `attempts_for`, `sibling_keys`, `LIMITS`), `snapshot.py` (read, not run),
  `txt/ENGINE-STAMP.json`, `txt/STATE-TXT.json`.
- `FINDINGS/frozen-rows-next-arm-26DEC-agent.md`,
  `FINDINGS/26DEC-AGENT-FROZEN-ROWS-NEXT-ATTEMPT-AND-CLOSABILITY-26DEC-agent.md`,
  `FINDINGS/26DEC-table-next-arm-agent.md`, `FINDINGS/26DEC-field row next lever read-26DEC-agent.md`,
  `FINDINGS/26DEC-encoding-actualtext-insertion-rule-agent.md`,
  `FINDINGS/26DEC-ENCODING-ATTEMPT-2-…-26DEC-fixer.md`,
  `FINDINGS/26DEC-STAMP-ROT-ONLY-ARM-…-26DEC-fixer.md`,
  `FINDINGS/26DEC-STAMP-ATTEMPT-3-…-26DEC-fixer.md`,
  `FINDINGS/defeB-01-26DEC-IS-THE-SPLIT-ANCHOR-STAMP-ARM-SOUND-26DEC-agent.md`,
  `FINDINGS/26DEC-TABLE-V2-SPACER-…-26DEC-fixer.md`,
  `FINDINGS/26DEC-FIELD-51-FIELD-VALUES-…-26DEC-fixer.md`,
  `FINDINGS/24DEC-AGENT-TABLE-TXT-READ.md`,
  `FINDINGS/26DEC-closA-01-…-26DEC-agent.md`,
  `FINDINGS/frozA-01-…-26DEC-agent.md`,
  `FINDINGS/26DEC-frozen-row closability audit-26DEC-agent.md`,
  `FINDINGS/26DEC-defeB-03-…-26DEC-agent.md`,
  `FINDINGS/26DEC-THE-FOOTERGAP-LANDING-REGRESSED-…-26DEC-fixer.md`.
- Code sites checked for line numbers only: `DocxWriter.java:503,8536,8558,8828,8405`;
  `verify_txt.py:1265,1283,1376,1407,1955-1978`.

## Open questions

- Whether the owner of `skip.py`/the gate will accept a bookkeeping close for
  `defect-group-big:stamp` (attempt 1 landed, `STAMP_ROT` in HEAD) — the row's own check set is
  empty, so `closed_is_measured` cannot certify it. Not a lever question; recorded, not decided here.
- Whether the three missing attempt-3 findings for `column`, `font` and `encoding` were written and
  never committed, or never written. This read cannot tell, and it changes nothing in the ranking —
  but a future reader of the ledger will look for them.
- Whether `defect-group:image` may be closed on the four `*image*` checks (0 of 244) even though the
  group's own files never name them — the rule as coded says no.

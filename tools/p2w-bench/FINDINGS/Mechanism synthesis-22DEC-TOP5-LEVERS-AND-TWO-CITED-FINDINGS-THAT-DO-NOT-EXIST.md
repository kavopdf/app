# MECHANISM SYNTHESIS — p2w-bench document-fidelity pipeline

**Scope.** A reading of the pipeline's own state, findings and tools at one commit. No engine change,
no conversion, no Google Drive call was made for this file. Everything below was produced by running a
tool in the repo or by reading a file in the repo; every number carries its command or path beside it.

| | |
|---|---|
| repo | `git clone --depth 1 https://github.com/kavopdf/app` (public, no auth) |
| HEAD | `179121df959b7a07678b0ce7cf94bd568abb5e34` — "claim: fixer takes the slot", Mon Dec 21 20:46:37 2026 (`git log -1`) |
| engine in the tree | `bd92cc904b0c3beb` (`benchmarks/DEFECT-CLASSES-GOOGLE.md`, and `classify_google.py --print`) |
| findings read | the 25 newest by the date token in the filename (2 × 22DEC, 23 × 21DEC), plus 6 older files cited where a check needed them |
| write state | read-only: nothing modified, nothing committed |

---

## 1. What the tools say, right now

| quantity | value | command / file |
|---|---|---|
| pending rows | **188** | `python3 tools/p2w-bench/pending.py` → `PENDING (188)`; `pending.py --json` → `"count": 188` |
| of those, closeable by a patch | **17** | same output: `17 closeable by a patch (scored, failing a check)` |
| of those, blocked on a Google measurement | 0 | same output |
| of those, no verdict at all | **171** | same output: `171 with no verdict` |
| skipped by the skip rule | 25 | same output; `--json` → `"skipped": 25` |
| closed by a measurement (proxy) | 7 | same output; `--json` → `"proxy": 7` |
| total numbered rows printed | 195 | 188 pending + 7 proxy = 195 (`--json` → `"all": 195`) |
| Google clean | **21 of 244** | counted from `benchmarks/gverify/*.json` where `passed == total` (244 records); also printed by `classify_google.py --print` |
| LibreOffice clean | **70 of 244** | counted from `benchmarks/gverify-lo/*.json` where `ok` is true (244 records); also `classify_google.py --print` |
| Google page-count refusals | **0** | 0 of 244 `gverify` records carry `01_page_count` in `failed` |
| LibreOffice page-count refusals | **0** | 0 of 244 `gverify-lo` records carry `01_page_count` in `failed` |
| checks offered per document | 41: 8, 42: 155, 44: 2, 47: 79 | `classify_google.py --print` |
| checks the instrument knows | 46 | `python3 tools/p2w-bench/verify_google.py --list-checks \| wc -l` |
| class table | 38 rows, `up to date` | `python3 tools/p2w-bench/classify_google.py --check` |
| document ranking | `up to date` | `python3 tools/p2w-bench/docs-rank.py --check` |
| `classpick.py` | refuses with `PENDING FIRST: 36 item(s) you can close` | `python3 tools/p2w-bench/classpick.py` |

Stage B therefore holds on the two refusals (0 and 0). The pending list is the only gate left, and
`classpick.py` will not hand out a new class while it is non-empty — which it is, by every count above.

**How many pending rows actually carry a check list: 17.** `pending.py` prints a failing-check list on
exactly the 17 rows its own summary calls "closeable by a patch". The other 171 rows carry a share5
number or a defect-group title and name no check, so a per-check count over "the pending list" can
only be a count over those 17. The corpus-wide column is over all 244 documents.

---

## 2. Every failing check, with how many pending rows fail it

Source of the pending column: `python3 tools/p2w-bench/pending.py` (stdout parsed, then reconciled
against `benchmarks/gverify/<doc>.json`, because for 6 of the 17 rows the tool prints only the first
four names of a longer list — see §5, mismatch M3. The count the tool prints and the store agree on all
17 rows, so the store's list is used for the per-check tally).
Source of the document column: `benchmarks/gverify/*.json`, 244 records — identical to
`benchmarks/DEFECT-CLASSES-GOOGLE.md` and to `classify_google.py --print`.

| # | check | pending rows failing it (of 17) | pending rows where it is the ONLY failure | documents failing it (of 244) |
|---|---|---:|---:|---:|
| 1 | `18_displacement` | 17 | 2 | 217 |
| 2 | `04_chars_missing` | 10 | 0 | 61 |
| 3 | `47_margins` | 10 | 0 | 46 |
| 4 | `17_matched_runs` | 9 | 0 | 53 |
| 5 | `23_line_pitch` | 8 | 0 | 60 |
| 6 | `60_text_column_right_edge` | 8 | 0 | 56 |
| 7 | `59_shape_anchor` | 6 | 0 | 78 |
| 8 | `43_within_10pt_x` | 6 | 0 | 32 |
| 9 | `45_char_accuracy` | 5 | 0 | 45 |
| 10 | `44_header_footer` | 4 | 0 | 30 |
| 11 | `05_chars_extra` | 4 | 0 | 12 |
| 12 | `25_invisible_text` | 2 | 0 | 15 |
| 13 | `10_font_sizes` | 2 | 0 | 11 |
| 14 | `38_list_markers` | 2 | 0 | 7 |
| 15 | `13_text_colours` | 1 | 0 | 33 |
| 16 | `37_super_subscript` | 1 | 0 | 9 |
| 17 | `66_table_cell_width` | 1 | 0 | 8 |
| 18 | `62_table_columns` | 1 | 0 | 5 |
| 19 | `53_embedded_faces` | 1 | 0 | 5 |
| 20 | `32_stroke_lines` | 1 | 0 | 4 |
| 21 | `42_justification_edges` | 1 | 0 | 4 |
| 22 | `65_table_span_down` | 1 | 0 | 3 |
| 23 | `14_filled_shapes` | 1 | 0 | 2 |
| 24 | `34a_span_size_match` | 1 | 0 | 2 |
| 25 | `26_text_overlap` | 0 | 0 | 13 |
| 26 | `35_rotation` | 0 | 0 | 12 |
| 27 | `34c_span_weight_match` | 0 | 0 | 7 |
| 28 | `63_table_rows` | 0 | 0 | 6 |
| 29 | `51_field_values` | 0 | 0 | 3 |
| 30 | `36_underline_rules` | 0 | 0 | 3 |
| 31 | `52_outline` | 0 | 0 | 2 |
| 32 | `46_text_crossing_rule` | 0 | 0 | 2 |
| 33 | `50_annotation_text` | 0 | 0 | 1 |
| 34 | `27_text_off_page` | 0 | 0 | 1 |
| 35 | `34b_span_colour_match` | 0 | 0 | 1 |
| 36 | `40_link_targets` | 0 | 0 | 1 |
| 37 | `31_pages_lost_their_text` | 0 | 0 | 1 |
| 38 | `64_table_span_across` | 0 | 0 | 1 |
| — | **totals** | **103 failing-check instances over 17 rows** | **2 rows fail exactly one check** | **38 checks, 244 documents** |

Read the two "pending rows" columns together: **no check closes more than 2 pending rows on its own**.
The pending list is dominated by documents that fail 4–10 checks at once, so leverage on this list is
"how many rows does this check appear in", not "how many rows does it finish".

---

## 3. Per check: what is already REFUTED, and what is still LIVE

One line per mechanism. A finding is named by file and by the date in its own header. "Refuted" means
a measurement in that file falsified the mechanism; it does not mean the check is closed.

### `18_displacement` — 17 pending rows, 217 of 244, sole failure on 2 pending rows

REFUTED:

* a global line-height constant — `-Dp2w.autoEm=1.10` on all 185 documents it touches: 182 held, **3 newly refused** — `FINDINGS/21DEC-THE-AUTOEM-ARM-IS-REFUTED-3-NEW-GOOGLE-REFUSALS-ON-185-MEASURED-21DEC-relay.md` (21 Dec)
* guarding that constant per paragraph — no predicate at `DocxWriter.java:371` can save a page; the sum does not exist until `:2736` — `FINDINGS/21DEC-AUTOEM-BOX-GATE-SPEC-NO-PREDICATE-AT-371-NEEDS-A-PAGE-POST-PASS-21DEC-agent.md` (21 Dec)
* the source's own baseline pitch carried in `w:spacing w:before` (the arm the 22-of-47 decomposition asked for) — refuted in the LibreOffice leg — `FINDINGS/20DEC-THE-PER-LINE-PITCH-ERROR-IS-THE-FACES-OWN-TYPO-BOX-20DEC-fixer.md` (20 Dec)
* moving the whole spacer gap into `w:before` (`SPACER_SPEND_FRAC` 0.70 → 1.00): 3 better, 7 worse, **0 newly clean** — `FINDINGS/THE-SPACER-SPEND-100-ARM-IS-REFUTED-ON-GOOGLE-20DEC-fixer.md` (20 Dec)
* a `w:after` row-height arm — priced and self-defeating; Google's 0.75 pt sits on top of a correct LO model — `FINDINGS/THE-W-AFTER-ROW-HEIGHT-ARM-IS-SELF-DEFEATING-AND-THE-RULE-IS-CHARGED-ONCE-20DEC-subagent.md` (20 Dec)
* row height as the family's cause — the lever reaches **2 of the closest 8**; the other six carry no table — `FINDINGS/21DEC-THE-CLOSEST-FIVE-OF-THE-47-AND-THE-31-ATTEMPTS-THAT-NEVER-NAMED-THEM-21DEC-agent.md` (21 Dec)
* the 0.75 pt/row charge as a corpus mechanism — at most **9 of 244**, a lower bound — `FINDINGS/21DEC-THE-075PT-RAMP-IS-9-DOCUMENTS-NOT-THE-CORPUS-21DEC-agentA.md` (21 Dec); and the `insideH` → `w:pBdr` arm that exploits it clears **0 documents, loses 1 check** — `FINDINGS/22DEC-THE-075PT-CHARGE-IS-INSIDEH-AND-THE-TABLE-TOP-IS-A-SEPARATE-591PT-22DEC-fixer.md` (22 Dec)
* the foot gap as row 1's cause — suppressing it moves the emitted gap by 299 twips, not the 1830 `debugFlow` prints — `FINDINGS/21DEC-ROW1-THE-INVENTED-CELL-CHARGE-AND-THE-FIVE-DOCUMENTS-THAT-REFUSE-IT-21DEC-fixer.md` (21 Dec)

LIVE and untested:

* **the per-face typo line box** — 20 Dec proved the shortfall is the face's own box and that the flat `AUTO_LINE_EM = 1.15` is wrong for every face but Arial; no arm has ever read a face (every arm was a global constant or a guard on one)
* **the rowgap arm's Google-leg cost/benefit over the 47** — the arm is landed dormant (`P2W_ROWGAP=1`, `rowgap.py`) and measured on one document (Google +6.55 → +0.63 pt, LO untouched at trim 0, `FINDINGS/21DEC-ROWGAP-ARM-BODY-OFFSET-GONE-LO-UNTOUCHED-AT-TRIM-0-21DEC-fixer.md`, 21 Dec), but `eway-bill` keeps 25.6 of 33.1 pt, so the family is not the spacer; the panel is explicitly unmeasured — `FINDINGS/TABLE-START-IS-THE-SPACER-PARAGRAPH-AND-GOOGLE-CHARGES-IT-A-FLOOR-21DEC-fixer.md` §7 (21 Dec)
* **the page-border-joined-to-rules construct** — measured, reverted, never landed — `FINDINGS/22DEC-THE-PAGE-BORDER-IS-JOINED-TO-THE-FORMS-RULES-AND-THE-WHOLE-PAGE-BECOMES-A-TABLE-22DEC-fixer.md` (22 Dec)

Attempt history: `ATTEMPTS.json` → `18_displacement` **38 attempts**, last `2026-12-22 01:19`, `reverted`.

### `04_chars_missing` — 10 pending rows, 61 of 244

REFUTED:

* taking the run size from `Tf` globally — `PATCH-AUDIT.md` records `run-size-from-sizePt-not-Tf` as **REJECT** (fixes `360_restaurant_menu` 34.43 → 1.31, breaks `392_statistical_console_output` 1.61 → 13.94) — quoted in `FINDINGS/21DEC-THE-DRAWN-SIZE-IS-THE-TEXT-MATRIX-SCALE-PROVEN-AND-THE-LAYOUT-BOXES-ARE-THE-SECOND-LEG-fixer.md` (21 Dec)
* making a rotated `wps:txbx` readable by Google — Google exports **no text at all** from an anchored box: `05_round_company_seal_curved_text` reads `04_chars_missing source=0 render=86`, `59_shape_anchor source=63 render=0` — `FINDINGS/21DEC-GOOGLE-DOES-NOT-EXPORT-TEXTBOX-TEXT-AT-ALL-21DEC-agent.md` (21 Dec). The engine says so itself at `DocxWriter.java:665-672`, naming nine documents (27, 55, 61, 67, 20, 13, 06, 09, 66) whose missing characters are fully explained by their anchored boxes.

LIVE and untested:

* **the drawn size, gated** — the size *is* the text matrix's vertical scale (proven on four documents against an independent instrument) but cannot land alone, because the layout boxes are sized from the same wrong number — `FINDINGS/21DEC-THE-DRAWN-SIZE-IS-THE-TEXT-MATRIX-SCALE-PROVEN-AND-THE-LAYOUT-BOXES-ARE-THE-SECOND-LEG-fixer.md` (21 Dec); and the version writing only `w:sz` turns a page-count pass into a failure — `FINDINGS/THE-SIZE-FIX-WORKS-AND-THE-PAGE-COUNT-IS-THE-BLOCKER-21DEC-relay.md` (21 Dec)
* **the phantom table column that blocks it** — named, not fixed — `FINDINGS/font-size-missing-text-matrix-BLOCKED-BY-PHANTOM-TABLE-COLUMN-21DEC-fixer.md` (21 Dec)
* **the OCR sidecar for the 8 scans** — they build empty because `tesserocr` is not provisioned; with it, all eight write text — `FINDINGS/21DEC-THE-SCANS-BUILD-EMPTY-BECAUSE-TESSEROCR-IS-NOT-PROVISIONED-21DEC-agentB.md` (21 Dec). A provisioning defect, not a construct.

Attempt history: `ATTEMPTS.json` → 2 attempts, last `2026-12-07 04:27`, `reverted`.

### `47_margins` — 10 pending rows, 46 of 244

**No finding among the 25 newest names this check.** The mechanism work is older and was read for this file.

* the check is a **left-ink-edge** check, not four margins: (a) the page anchor, (b) the indent structure, both Google-only — `FINDINGS/47_margins-MECHANISM-133500-f2.md` (20 Nov)
* **LIVE, proven, never landed:** the cell's own border is paid twice — `DocxWriter.insetTw()` measures text x from the cell's page edge and the writer then draws a rule on that edge, so text lands at `edge + borderWidth + w:ind`; measured on nine documents, **two improved / none worse** — `FINDINGS/47_margins-CELL-BORDER-PAID-TWICE-034500-f1x.md` (21 Nov). Its patch, `patches/47-margins-cell-border-inset.patch`, **is not in the tree** (§5, M7).
* the 21 Nov file counted "26 documents in Google"; the class table prints 46 today. Date drift, not a contradiction — but a landing run must re-count before sizing the win.

Attempt history: `ATTEMPTS.json` → 2 attempts, last `2026-12-07 05:46`, `kept`, 1 document moved.

### `17_matched_runs` — 9 pending rows, 53 of 244

* **CONFIRMED, not refuted:** Google merges adjacent table cells into one run, so a run the page drew is charged as missing; one document moved to clean — `FINDINGS/17-matched-runs-MERGED-RUN-ONE-POINT-TWO-SHORT-28NOV-fixer.md` (28 Nov)
* **LIVE and untested:** the same 1.0 pt coverage test guards every pairing in `18_displacement`, `43` and `21`, so a run it refuses is **invisible** — not in the median, not in `n_out`. That file's closing paragraph asks it; no later finding answers it.
* no attempt record: `ATTEMPTS.json` has no `17_matched_runs` key.

### `23_line_pitch` — 8 pending rows, 60 of 244

Same family and the same refutations as `18_displacement` (global em constant; the `w:before` pitch arm).
LIVE: the per-face line box. `ATTEMPTS.json` has no `23_line_pitch` key — no class attempt ever recorded.

### `60_text_column_right_edge` — 8 pending rows, 56 of 244

* **REFUTED, by code comment and measurement:** a negative `w:ind w:right` does not move the column (`-10`/`-20` → 16.18 pt, `-30`/`-60` → 7.67 pt) — `DocxWriter.java:180-183`
* **LIVE, and only INFERRED:** `FINDINGS/60-text-column-right-edge-ROOTCAUSE-2110-agentA.md` (26 Nov) tags every Google-side claim INFERRED — that sandbox had no renderer — and leaves four open questions, two of them cheap: which face Google resolves for `DejaVuSerif`/`DejaVuSans` (one reading of the embedded faces replaces both constants 0.819 and 0.887), and whether Google honours `w:rPr/w:spacing`
* no attempt record: `ATTEMPTS.json` has no `60_text_column_right_edge` key.

### `59_shape_anchor` — 6 pending rows, 78 of 244

* **REFUTED:** a shape whose text lives in an anchored box can never be anchored in Google's export, because the text is not there (`source=63 render=0`) — `FINDINGS/21DEC-GOOGLE-DOES-NOT-EXPORT-TEXTBOX-TEXT-AT-ALL-21DEC-agent.md` (21 Dec)
* **LIVE:** place the same characters as ordinary inline body text, and prove `05_chars_extra` does not rise (that file's own next step)
* attempt history: `ATTEMPTS.json` → 1 attempt, `reverted`.

### The remaining 31 checks

`43_within_10pt_x` (6 rows), `45_char_accuracy` (5), `44_header_footer` (4), `05_chars_extra` (4),
`25_invisible_text` (2), `10_font_sizes` (2), `38_list_markers` (2) and the ten checks with one pending
row each are downstream of the seven above in every finding read: a missing character also fails `45`,
a run that moved also fails `43`, and a text box Google cannot read also fails `44` (the comment at
`DocxWriter.java:665-672` says so). No finding among the 25 newest proposes an independent mechanism for
any of them: they are **LIVE and untested as primary causes**, and should not be attacked before the
check that carries them.

## 4. Top 5 mechanisms a fixer should attempt next

Ranked by (pending rows the check appears in) × (evidence already in hand) ÷ (measurement cost).
"Closes outright" is the number of pending rows where this check is the **only** failure — the honest
ceiling on rows closed by fixing this check alone.

### 1. `47_margins` — stop charging the cell's own border a second time

| | |
|---|---|
| check | `47_margins` |
| pending rows | **10 of 17** appear in; **0** closed outright |
| evidence | mechanism proven, measured on 9 documents, **2 improved / 0 worse**, never landed (21 Nov) |
| where it lands | `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java` — `insetTw()` defined `:11009`, used at `:9046` and `:10001`; the `w:tblBorders` / `w:insideV` emission it double-counts |
| cost | cheapest of the five: a subtraction inside an existing function, no new construct |
| prove it worked | on the 10 pending rows: `47_margins` per-page left-edge delta (`verify_google.py --json`, field `47_margins` = worst median pt) must fall below the 3.0 pt anchor tolerance on at least one page-set, `01_page_count` must stay passing, and the **LibreOffice** leg (`benchmarks/gverify-lo`) must not lose `47_margins` on any of them |
| prove it failed | any of the 10 rows gains a check, or any `gverify-lo` record loses one, or a page-count refusal appears on either renderer |

### 2. `18_displacement` — read the face's own typo line box instead of the flat 1.15 em

| | |
|---|---|
| check | `18_displacement` (carried by every pending row that has a check list) |
| pending rows | **17 of 17** appear in; **2** closed outright (`two-tables-stacked-with-no-gap`, `table-with-merged-cells`) |
| evidence | the shortfall is the face's line box and the flat constant is wrong for every face but Arial (20 Dec); every arm tried so far was a global constant or a per-paragraph guard, and both are refuted |
| where it lands | `DocxWriter.java:322-323` (`AUTO_LINE_EM`, `-Dp2w.autoEm`, default 1.15) consumed at `:371` (`boxTw`) inside the `spacing` helper `:355-410`; read back by `spacingTw()` at `:756` |
| cost | highest of the five: a page-wide change, and the page budget at `:2736` is blind to the box (`spacingTw` reads `w:line="240"` as 12 pt whatever box was subtracted) |
| prove it worked | Google render of a fixed panel (`gmeasure.py --drive` → `verify_google.py --json`): per document `displacement.med_dy` and `n_out` against the control, and `18_displacement` passing on rows where the whole residual is the accumulating class (the 22 of 47 in `FINDINGS/18-DISPLACEMENT-RESIDUAL-CLASSES-22-OF-47-ARE-A-PER-LINE-PITCH-SHORTFALL-20DEC-agent.md`) |
| prove it failed | any document's `01_page_count` fails on either renderer (the arm that did this was refused at 3 of 185), or `regress.py --check` is not PASS on the LibreOffice leg, or `med_dy` moves away from 0 on the control documents |

### 3. `04_chars_missing` — take the anchored text box's characters out of the anchor

| | |
|---|---|
| check | `04_chars_missing` |
| pending rows | **10 of 17** appear in; **0** closed outright |
| evidence | Google exports **no** text from `wps:txbx`, proven on one document (86 characters lost) and already written into the engine's own comment for nine documents |
| where it lands | `DocxWriter.java:8709` (`<wps:txbx><w:txbxContent>` emission) and the page-furniture rule above it at `:662-680`, which is the code that decides whether a line may leave the anchor at all |
| cost | medium: the characters already exist and are already placed; the work is the second copy's placement and the overlap it creates |
| prove it worked | on the 10 rows: `04_chars_missing` render count falls toward 0 while `05_chars_extra` render count stays 0, `45_char_accuracy` rises, and `59_shape_anchor` does not regress (it is the check that reads the anchor) |
| prove it failed | `05_chars_extra` rises on any of the 10 (the failure mode the 21 Dec file names: the inline copy is drawn on top of the box) or a page-count refusal appears |

### 4. `59_shape_anchor` — give the anchor a real text layer, not a text box

| | |
|---|---|
| check | `59_shape_anchor` |
| pending rows | **6 of 17** appear in; **0** closed outright |
| evidence | the textbox route is refuted outright (`source=63 render=0`); the alternative is named and unbuilt |
| where it lands | same two sites as #3 — the decision at `DocxWriter.java:662-680` and the emission at `:8709`; the anchored object itself is built in `PdfToWord.java` (`buildTables` `:9498` is the ruled pass; the anchor path is the text-position walk at `:2226`) |
| cost | medium, and it shares all of its work with #3 — the two should be one arm |
| prove it worked | `59_shape_anchor` render count rises above 0 on `05_round_company_seal_curved_text` and the other 5 rows, with `04_chars_missing` and `05_chars_extra` unchanged |
| prove it failed | the render's enclosing box is still absent (`verify_google.py:2719` prints "anchored run(s) unjudged" when the box is missing) — in that case the check cannot pass and the row must be reported as a renderer split, not fitted away |

### 5. `60_text_column_right_edge` — measure which face Google resolves, before touching the column

| | |
|---|---|
| check | `60_text_column_right_edge` |
| pending rows | **8 of 17** appear in; **0** closed outright |
| evidence | every Google-side claim in the only root-cause file is **INFERRED**; the two constants it depends on (0.819, 0.887) assume Liberation/Arial metrics nobody has read back |
| where it lands | no engine change yet: one export reading of the embedded faces (`53_embedded_faces` already reads them) replaces both constants; only then does the question become whether `w:rPr/w:spacing` is honoured, which would land in the run-properties emission at `DocxWriter.java:7727-7730` |
| cost | lowest measurement cost of the five: one Drive round trip per document, no build |
| prove it worked | the predicted right-edge error is recomputed from the *measured* face metrics and matches the render's on the 8 rows — then, and only then, the arm |
| prove it failed | the measured face metrics do not reproduce the render's right edge, which retires the quantisation model rather than the check |

**Sixth, for the record:** `23_line_pitch` (8 rows, 60 of 244) is the same mechanism as #2 and should
be measured in the same panel; `17_matched_runs` (9 rows) is blocked on a question nobody has asked —
whether the 1.0 pt coverage test hides runs from `18`, `43` and `21`.

---

## 5. Where a state file or a report disagrees with a tool — both sides quoted

**M1. The size of the pending list. Five different numbers, none of them the tool's.**

* the task framing: "178 pending rows".
* `python3 tools/p2w-bench/pending.py` → `PENDING (188) - this is the work.` and `188 a fixer can take`.
  `pending.py --json` → `"count": 188`.
* `tools/p2w-bench/HANDOFF.md` → `PENDING FIRST: 179 item(s) you can close` and, in the same file,
  `the queue is 194, not 243`.
* `FINDINGS/22DEC-THE-PAGE-BORDER-...-22DEC-fixer.md` → `Stage: B — Google refused 0 of 244,
  LibreOffice refused 0 of 244, pending 177`.
* `FINDINGS/THE-SIZE-FIX-WORKS-AND-THE-PAGE-COUNT-IS-THE-BLOCKER-21DEC-relay.md` → `pending 183`;
  `FINDINGS/20DEC-THE-PER-LINE-PITCH-ERROR-...-20DEC-fixer.md` → `pending 185`.
* `HANDOFF.md` also describes an agent as having `ranked the 177 pending rows`.

The tool is `pending.py` and it says **188**. The findings' numbers are snapshots taken before the
current tree and each was true of its own run; the 194 and 179 in HANDOFF.md are true of no state I can
reach from HEAD.

**M2. "How many items block a new class": `classpick.py` says 36, `pending.py` says 188.**

* `python3 tools/p2w-bench/classpick.py` → `refused: PENDING FIRST: 36 item(s) you can close. Take them
  in the order pending.py gives - nothing new starts until that list prints zero.`
* `python3 tools/p2w-bench/pending.py` → `PENDING (188)`.

Both are correct about different populations, and the brief does not say so. `classpick.py:716-721`
filters the live list through `snapshot.status()`, which reports `frozen 68, open_ids 36, deferred 152,
taken_at 2026-12-07 17:06` (`python3 -c "import snapshot; print(snapshot.status())"` in
`tools/p2w-bench`). So the gate is counting a **7 Dec watermark**, and 152 rows filed since then do not
block it. A fixer reading only `classpick.py` would believe 36 items stand between it and new work.

**M3. `pending.py` prints a count and a name list that disagree, on 6 of its 10 `open` rows.**

* `pending.py` output, row 16: `Google fails 10 check(s) on the engine in the tree: 04_chars_missing,
  17_matched_runs, 18_displacement, 23_line_pitch` — four names after the word "10".
* `benchmarks/gverify/script-gujarati-04.json` → `failed` lists **10**: `04_chars_missing,
  17_matched_runs, 18_displacement, 23_line_pitch, 25_invisible_text, 43_within_10pt_x,
  44_header_footer, 47_margins, 59_shape_anchor, 60_text_column_right_edge`.

Cause, in the tool: `tools/p2w-bench/pending.py:1234-1235` formats `len(_fails)` and
`", ".join(_fails[:4])`. The **regression** branch 30 lines above carries a comment saying this exact
truncation was fixed there on 20 Dec ("EVERY FAILING CHECK, NOT THE FIRST FOUR"); the `open` branch was
not fixed with it. Affected rows, verified against the store: `script-malayalam-06` (4 of 5),
`script-telugu-03` (4 of 6), `script-devanagari-heavy-08` (4 of 7), `table-with-rotated-header`
(4 of 5), `script-gujarati-04` (4 of 10), `311_fir_police_form` (4 of 5).

**M4. `HANDOFF.md` records five findings as landed that are not in the repository.**

Checked with `grep -o "FINDINGS/[A-Za-z0-9._-]*\.md" HANDOFF.md` and `test -f` on each:

| named in HANDOFF.md | present at HEAD? |
|---|---|
| `FINDINGS/20DEC-ROW1-PAYSLIP-THE-FOOT-BAND-IS-82PT-HIGH-AND-THE-PAGE-HAS-ROOM-20DEC-relay.md` | yes |
| `FINDINGS/DOCS-ROOT-CAUSES-24NOV.md` | yes |
| `FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md` | yes |
| `FINDINGS/21DEC-18DISPLACEMENT-IS-47-DOCUMENTS-AND-74-PERCENT-ARE-A-ROW-HEIGHT-21DEC-fixer.md` | **no** |
| `FINDINGS/21DEC-60-TEXT-COLUMN-RIGHT-EDGE-IS-A-HALF-POINT-FONT-SIZE-QUANTISATION-21DEC-agent.md` | **no** |
| `FINDINGS/21DEC-ROW-HEIGHT-NEVER-OVERSHOOTS-THE-SOURCE-PITCH-MEASURED-47-21DEC-explore.md` | **no** |
| `FINDINGS/21DEC-THE-LO-STORE-HAS-NO-NAME-FIELD-AND-ONE-READER-DIED-ON-IT-21DEC-explore.md` | **no** |
| `FINDINGS/21DEC-THE-RUNG-LAW-IS-ONE-BUCKET-WRONG-AND-GOOGLE-SAYS-SO-21DEC-fixer.md` | **no** |

HANDOFF.md's own agent table records two of these as `landed` with the finding path in the same row, so
the state file claims a measurement the tree cannot produce. Two of them are the only source for claims
this synthesis would otherwise cite (the "74% row height" and the half-point quantisation of `60`), and
both are therefore recorded here as **not found** rather than as evidence.

**M5. The Google denominator: 243 or 244.**

* task framing: "Google clean = 21 of 243".
* `classify_google.py --print` → `Google Docs   21 of 244 pass every check they were offered`.
* counted from the store: 244 `gverify` records, 21 with `passed == total` → **21 of 244**.

The count 21 agrees; the base does not. 244 is the number both the table and the store carry.

**M6. "The Google store is complete at 244 of 244" is coverage, not currency — and the difference is 217 documents.**

* `FINDINGS/21DEC-THE-AUTOEM-ARM-IS-REFUTED-3-NEW-GOOGLE-REFUSALS-ON-185-MEASURED-21DEC-relay.md`
  headline: `THE GOOGLE STORE IS NOW COMPLETE AT 244 OF 244`.
* `classify_google.py --print`, same tree: `HEAD is bd92cc904b0c3beb and 27 of the 244 Google results
  were measured on it; the rest came from a252139c6eb989ca (208), 52aee07e3fb0f26f (9)`.
* counted from the store's own `engine` field: `a252139c6eb9` 208, `bd92cc904b0c` 27, `52aee07e3fb0` 9.

Both statements are true and a fixer can be misled by the first: **217 of the 244 Google verdicts were
measured on an engine that is not in the tree.** The LibreOffice store is the current one
(`bd92cc904b0c` 234 of 244).

**M7. A finding names a patch that is not in the repository.**
`FINDINGS/47_margins-CELL-BORDER-PAID-TWICE-034500-f1x.md` (21 Nov) says "The patch is
`patches/47-margins-cell-border-inset.patch`". `ls patches` → 16 files; none of that name, and
`grep -rl "cell-border-inset"` finds it only in `ATTEMPTS.json`, `ATTEMPTS.json.bak` and the finding
itself. Candidate #1 in §4 therefore starts from a re-derivation, not from an apply.

**Checked and found consistent (no mismatch):** `21 of 244` Google clean and `70 of 244` LibreOffice
clean (store vs table vs tool); `0` page-count refusals on both renderers (store, 0 of 244 each);
`38` class rows (`classify_google.py --check` → `up to date - 38 rows`); `244` documents with both
renders; the `47`-document one-check CSV (`tools/p2w-bench/18DEC-18dis-one-check-47.csv` → 47 data
rows) and its reconciliation to `benchmarks/gverify/*.json` (0 mismatches, per
`FINDINGS/21DEC-THE-CLOSEST-FIVE-...-21DEC-agent.md`); `18_displacement` at 38 attempts
(`ATTEMPTS.json` vs HANDOFF.md's "attempt 38 ... reverted").

---

## 6. Not found, and not guessed

* The half-point font-size quantisation root cause for `60_text_column_right_edge`: the finding
  HANDOFF.md names for it is absent from the tree (M4). The only root-cause file present
  (`FINDINGS/60-text-column-right-edge-ROOTCAUSE-2110-agentA.md`, 26 Nov) tags its Google-side claims
  INFERRED and had no renderer access. **not found.**
* Any finding that measures `47_margins` in Google after 21 Nov. **not found.**
* Any arm that reads a face's typo box: the 20 Dec file is a reading, and no later file builds the arm.
  **not found.**
* The Google-leg cost/benefit of the rowgap arm over the 47 documents: explicitly deferred by the
  finding that built it. **not found.**
* `tools/p2w-bench/RANKING.csv` is the LibreOffice pixel ranking (245 lines, `renderer` column
  `lo-7.4.7.2-c2cb43f9c758a342`) and carries **no check column**; the per-check table is
  `benchmarks/DEFECT-CLASSES-GOOGLE.md`, which `classify_google.py --check` reports as `up to date`.
  `tools/p2w-bench/RANKING-TXT.csv` is marked `STALE. Do not read this file for the txt state.`
* `python3 tools/p2w-bench/pending.py --help` prints the pending list, not a help text: `pending.py`
  has no argument parser (`grep -n "argparse\|add_argument" pending.py` → no match; the only CLI hook is
  `sys.exit(main(sys.argv))` at `:1959`). The documented switches are `--json`, `--decisions`.

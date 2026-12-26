# Frozen rows of the gate snapshot — next attempt, and the two measurement questions

Repo `kavopdf/app` cloned read-only to `/scratch/work/CS`, HEAD `6fe181455` ("claim: fixer takes the
slot", 2026-12-26 14:31 UTC). Nothing in the clone was edited, built or pushed (the one side effect —
`pending.py`'s heartbeat lines appended to `tools/p2w-bench/TIMELINE.jsonl` — was reverted with
`git checkout --`, tree clean).

State read from the tools, not from prose:

```
snapshot.py            -> snapshot taken 2026-12-07 17:06: 68 frozen, 9 still open, 135 deferred
                          still owed: defect-group-big:chars-missing, :column, :encoding, :field,
                          :font, :table, defect-group:image, defect-group-big:margin, :stamp
gverify.py --report    -> 244 verified | 28 pass every check offered | 216 fail at least one |
                          0 refused (page count) | clean on google 28, on libreoffice 75
skip.py --status       -> the nine rows' tallies, below
pending.py | head -20  -> 144 deferred items, gate is the frozen snapshot
```

Engine in the tree: `658d89848a3cca19`. Google store `benchmarks/gverify/*.json`: 244 records, 200 on
`86cd59adce42ed88`, 44 on `658d89848a3cca19`; `gverify --report` counts 244 of 244 "current against
the engine in the tree" because the `docxml` hash is the one this build emits.

---

## 1. The nine open rows: attempts used / limit, and whether a finding names an UNTRIED lever

Limits are `skip.py::LIMITS` (`defect-group-big` 10, `defect-group` 6); the tally is
`skip.py::attempts_for`, which sums the re-keyed sibling keys (`sibling_keys`, skip.py:235-251).

| row | attempts / limit (left) | untried lever named in the findings? |
|---|---|---|
| `defect-group-big:chars-missing` | **7 / 10** (3) | **yes** — a per-line placement test inside the hoist flush, in `DocxWriter.flowFromBox` |
| `defect-group-big:column` | **3 / 10** (7) | no — "do not rebuild this arm again" |
| `defect-group-big:encoding` | **3 / 10** (7) | **yes** — a fourth rule in `glyph_truth` of `verify_txt.py` (measurer, not the engine) |
| `defect-group-big:field` | **3 / 10** (7) | no — "Answer: no lever" |
| `defect-group-big:font` | **3 / 10** (7) | no — "Do not rebuild either subset of this patch again" |
| `defect-group-big:table` | **5 / 10** (5) | no — "every named engine lever on this row is refuted" |
| `defect-group:image` | **2 / 6** (4) | no — the group owns no Google check |
| `defect-group-big:margin` | **9 / 10** (1) | no — the lead-tab lever dead-ended at the `i == 0` form |
| `defect-group-big:stamp` | **4 / 10** (6) | no untried lever; two levers are tried-and-refused by ratchets, not by measurement |

Notes on two tallies: `margin` reads 9, not 8 — `ATTEMPTS.json` holds 8 under
`defect-group-big:margin` plus 1 under the old key `defect-group:margin` (the row was re-keyed when
its size tier changed; pending.py:2139-2141 records the same correction). `stamp` reads 4 with
outcomes `["kept","reverted","reverted","reverted"]`.

### The quotes

**chars-missing — untried lever named.**
`tools/p2w-bench/FINDINGS/26DEC-CHARS-MISSING-ATTEMPT-7-THE-PAGE-SLACK-GUARD-ADDS-THREE-REFUSALS-AND-DOES-NOT-CLEAR-PRAKASHAN-26DEC-fixer.md:115`:

> "The next arm is a per-line placement test inside the flush (`flowFromBox`'s `ZERO_GAP_ANCHOR`
> branch, next to the `thisBoxBottom <= prevBoxTop` test) — a construct, not a dose."

A second, larger untried arm is named in
`tools/p2w-bench/FINDINGS/26DEC-hoist-inplace-refusal-discriminator-agent.md:177`:

> "the arm that would clear it is the one attempt 5 named but did not try: hoisting into real
> `PdfToWord.Para` blocks inside a per-page copy of `page.blocks`, so that `pageFits` … and the
> guard see the same page the writer does"

**column — nothing untried.** `FINDINGS/26DEC-COLUMN-ATTEMPT-3-TXT-P2-RAISED-IS-INERT-ON-THE-WHOLE-CORPUS-26DEC-fixer.md:51`:

> "The row has 7 attempts left; do not rebuild this arm again, and do not rebuild
> `TXT-RESIDUAL-REBASED` (attempt 2: Google 7 checks lost, 2 clean documents lost)."

**encoding — an untried lever, but on the measurement side.**
`tools/p2w-bench/FINDINGS/26DEC-encoding-actualtext-insertion-rule-agent.md:3`:

> "**Answer: YES — but not the rewrite the finding asks for.** It is implementable as **one change in
> one file**, with **no engine change, no new file**, and **no change to the 244-document `.txt`
> verdicts except the one document the row is about**."

And the fixer's own next step for its engine lever (dropRetellings, `PdfToWord.java`) in
`FINDINGS/26DEC-encoA-01-ENCODING-ATTEMPT-3-THE-ROW-RETELLING-REMOVES-THE-DUPLICATE-BUT-CROSSES-13-TEXT-COLOURS-26DEC-fixer.md`:

> "The next attempt on this row must first measure HEAD's own colour-mass deviation for Prakashan
> (one Google export of the HEAD bytes) to know how far from the 10 % floor HEAD sits."

**field — nothing untried.** `tools/p2w-bench/FINDINGS/26DEC-field row next lever read-26DEC-agent.md:13`:
"## Answer: no lever"; and
`FINDINGS/26DEC-FIELD-51-FIELD-VALUES-THREE-FAILURES-ARE-DISPLACEMENT-NOT-LOST-VALUES-26DEC-fixer.md`:

> "The next run should not spend an attempt looking for a field-value lever - there is no value
> missing to put back. The row closes the only way left: its attempt limit (10)"

**font — nothing untried.** `FINDINGS/26DEC-FONT-ATTEMPT-3-HUNK-1-ALONE-REFUSES-THE-041122-PAIR-IN-GOOGLE-AND-LO-26DEC-fixer.md:51`:
"Row is at 3 of 10 attempts. Do not rebuild either subset of this patch again." (Both halves of the
22DEC patch now refuse the 041122 pair: emission half → LO refusals 0→2; glyph-field half → Google
refusals 0→2.)

**table — nothing untried.** `tools/p2w-bench/FINDINGS/26DEC-table-next-arm-agent.md:7`:
"**Answer: none — every named engine lever on this row is refuted.**" Its §7 "the one thing I would
take next — and it is not an engine lever" is a change to `tools/p2w-bench/tablechecks.py`
(measurement side, a different owner).

**image — nothing untried.** `ATTEMPTS.json` → `defect-group:image` history[1] (outcome `lead`):
"Group owns no Google check so no document goes clean from it; the gain is that every before/after
instrument now compares content, not a build timestamp." Attempts 1-2 landed zip-clock determinism
(`DocxWriter.entry()` + `FIXED_ZIP_TIME`), 0 of 244 `.docx` moved.

**margin — nothing untried.** `tools/p2w-bench/FINDINGS/26DEC-MARGIN-ATTEMPT-8-THE-LEAD-TAB-STOP-ON-THE-FIRST-RUN-MOVES-10-DOCS-GAINS-3-LOSES-2-AND-BREAKS-A-CLEAN-DOCUMENT-26DEC-fixer.md:46`:

> "**The lead-tab lever stops at the i>0 form that landed**; the `b.runs.size() > 1` clause was
> load-bearing, and the i==0 population (39 paragraphs, 10 documents) is a documented dead end."

and `26DEC-MARGIN-ATTEMPT-5-THE-ONE-LINE-SCOPE-IS-INERT-77-0-0-26DEC-fixer.md:60`:
"**Do not re-spend**: the `sz < 8` border-inset (unguarded = attempt 2, wrap-count guard = …)".

**stamp — no untried lever; two levers refused by ratchets.**
Attempt 1 LANDED (`STAMP_ROT`, oblique tilts). Attempt 2 (rot-only attribute, `DocxWriter.stampBox`):
Google 03 36→37/44, 04 36→37/42, LO 38→39/44 and 39→40/42, **0 checks lost, 0 refused**, refused by
the p2w debt ratchet on a share@5 rise inside the 6.8 noise floor (03 22.64→25.85, 04 3.28→6.94).
Attempt 3 (split anchor): same gains in both renderers, refused by the construct ratchet
(`w:drawing`/`wp:anchor` 22→23, 16→17 against `GOOGLE-SAFE-MARK.json`). Attempt 4 (pre-turned
outline): dead end, 03 22.64→23.89, ink clipped. Findings:
`26DEC-STAMP-ROT-ONLY-ARM-MEASURED-LO-NEUTRAL-GOOGLE-UNMEASURED-26DEC-fixer.md`,
`26DEC-STAMP-ATTEMPT-3-…-THE-CONSTRUCT-RATCHET-REFUSES-IT-26DEC-fixer.md`,
`defeB-01-26DEC-IS-THE-SPLIT-ANCHOR-STAMP-ARM-SOUND-26DEC-agent.md`. None names a fifth lever.

---

## 2. The single row with a lever a fixer can attempt in under ~45 minutes

**`defect-group-big:chars-missing` (7/10, 3 attempts left).**

**The exact lever.** The untried arm named at
`FINDINGS/26DEC-CHARS-MISSING-ATTEMPT-7-…-26DEC-fixer.md:115`: a **per-line placement test inside the
hoist flush** — a predicate in `DocxWriter.flowFromBox`'s `ZERO_GAP_ANCHOR` branch, next to the
existing `thisBoxBottom <= prevBoxTop` test, that decides per hoisted line whether the flush may
place it, instead of the page-level `ctx.flowTw`/`ctx.budgetTw` guard attempt 7 spent. It is an
edit to `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java` only.

**Its cost, in the currency the question asks for.**

| step | cost, from the repo's own measurements |
|---|---|
| the arm's base bytes | already saved: `tools/p2w-bench/FINDINGS/26DEC-HOIST-ARM-ATTEMPT7-RECONSTRUCTED.patch`, 394 lines — I ran `git apply --check` at HEAD `6fe181455`: **applies clean**. (Attempt 7's finding insists the next run must start from this patch, because two rebuilds of the same prose recipe produced different 330 docxml.) |
| the edit | one guard in `DocxWriter.flowFromBox` (plus nothing else) |
| rebuild | `build-engine.sh`: **7-8 s** (stamp 7 s, table 8 s, colour 7 s) |
| 244-document reconversion | `corpus-convert.py`: **3.3-4.3 min** (attempt 6: 3.8 min; font attempt 3: 3.3 min; table attempt 5: 4.3 min) |
| moved documents | the hoist arm moves **32-34 of 244** (attempt 6: 32; attempt 7: 34) |
| Google measurement | `gcheck.py` on only those moved documents — attempt 7 scored 31 of 34; attempt 5 measured 32 |
| whole attempt | fits one fixer slot (the slot that ran margin attempt 8 was **34 min** end to end, "fix" phase 25 min) |

**Why it is the answer and not the others.**

* It is the only row whose untried lever is an **engine source edit** in
  `app/src/main/java/com/kavopdf/app/engine/` — the exact shape the question describes. The other
  untried lever (encoding) is in `tools/p2w-bench/verify_txt.py`, needs no build, no reconversion and
  no Google render at all.
* The pipeline's own handoff already points here: `REPORT.md` "Next run" and `HANDOFF.md` "What the
  next run should do first" both name `defect-group-big:chars-missing`, and
  `ROTATION.json` carries `"docx": {"class": "04_chars_missing", "since": "2026-12-07 08:38"}`.

**The honest caveats a fixer must read before spending the attempt** (they are in the same findings):

1. The row has **two** blockers, and the per-line placement test addresses only the second.
   `26DEC-charsmissing-attempt-7-guard-read-agent.md`: "No. There is no single guard that makes
   attempt 6's arm landable" — the 7 losses (`26_text_overlap` ×5, `23_line_pitch` ×2, `47_margins`
   ×2 on 400 and magazine) and the one Google page-count refusal (`Prakashan_Print_Fidelity_Handbook`
   11 pages for 10) "are not one blocker with two symptoms".
2. The refusal has no known lever: attempt 5's variant C cleared Prakashan and refused
   `330_cad_drawing_sheet`; attempt 7's page-slack guard "is closed as inert: it cannot be the
   mechanism that clears Prakashan because it never fires there". The discriminator's next step is a
   **Google render of the arm's Prakashan .docx with page bodies split** to find which sheet is the
   extra one — a measurement, cheap, and it should be taken first.
3. Attempts 4-7 on this row all gained checks and all lost at least one; "no document gets worse"
   refused every one of them (attempt 5: 10 documents gained, 5 lost, refusals 0→1; attempt 6: 7
   named gains, 7 losses, 1 refusal; attempt 7: 27 documents gained, 2 lost, refusals 0→3). A
   per-line test that does not shut on the 7 losers is another refused attempt.

Runners-up, for the record: **encoding** is cheaper than any engine attempt (one file, one rule, one
document — `verify_txt.py`'s `glyph_truth`; no rebuild, no 244 reconversion, no Google run) but it is
a measurer change and moves the .txt store, not a Google check; **stamp** would be the cheapest
engine edit of all (2 of 244 documents move, 2 Google renders) but both its levers are already
measured and refused by the ratchets, so there is nothing new to try.

---

## 3. Does any open row close by a measurement already in the stores?

**No.** Rule applied (`findings-group.py::closed_is_measured`, :241-274, and the precedent
`FINDINGS/26DEC-ANNOTATION-ROW-MEASURED-CLOSED-ITS-OWN-CHECK-FAILS-ON-0-OF-244-26DEC-fixer.md`): a
group's own check is a check id in the 48-id registry of `tools/p2w-bench/verify_google.py` that
(a) is named in the group's own finding files and (b) carries the group's key with `_`/`-` folded.
Counts below are my own count over the 244 `failed` lists in `benchmarks/gverify/*.json`.

| row | own Google check(s) | documents failing it, of 244 |
|---|---|---:|
| `defect-group-big:chars-missing` | `04_chars_missing` | **61** |
| `defect-group-big:column` | `60_text_column_right_edge` (55), `62_table_columns` (5) | **56** (union) |
| `defect-group-big:encoding` | none — no check id carries "encoding" | 0 of 244, **vacuous** |
| `defect-group-big:field` | `51_field_values` | **3** |
| `defect-group-big:font` | `10_font_sizes` | **10** |
| `defect-group-big:table` | `62_table_columns` 5, `63_table_rows` 6, `64_table_span_across` 1, `65_table_span_down` 3, `66_table_cell_width` 8 | **15** (union) |
| `defect-group:image` | none under the rule — the four image ids (`08_image_count`, `39_image_position`, `48_image_area`, `54_image_dpi`) never appear in the group's 14 files | 0 of 244, **vacuous** |
| `defect-group-big:margin` | `47_margins` | **42** |
| `defect-group-big:stamp` | none under the rule — no check id carries "stamp" | 0 of 244, **vacuous** |

Verified independently: the registry has exactly 48 ids; none contains "stamp" or "encod"; the four
that contain "image" exist but no file of the `image` group names any of them
(`findings-group.py --key image`, 14 files, 0 hits).

Two things to state plainly:

* **The only zeros are the vacuous ones.** `encoding`, `image` and `stamp` own no check that the rule
  accepts, so "0 of 244" over an empty check set is not a measurement. `defect-group-big:image` is
  the one arguable case: the four `*image*` checks do fail on **0 of 244** — but they are never named
  in the group's own files, so `closed_is_measured` returns nothing for it, and the annotation
  precedent required a check that is offered and passes on the documents it applies to.
* **A non-Google route exists for `encoding` only.** `tools/p2w-bench/FINDINGS/defeA-05-26DEC-WHICH-FROZEN-ROW-CLOSES-BY-MEASUREMENT-26DEC-agent.md`
  finds the .txt store's `t06_encoding` at 0 of 244 (so the row is closable in the .txt store), with
  the caveat that the group's 50 files are mostly about `t12_word_invention`, which still fails on
  `Prakashan_Print_Fidelity_Handbook`. That is not the Google route the question asks about.
* Nearest to clean, if the rule is relaxed: `field` (3 of 244) and `font` (10 of 244) — both need an
  engine attempt, not a re-measurement.

---

## 4. Is `defect-group-big:stamp` closable now because attempt 1 LANDED?

**No — not on the gate's own rules. It is a ledger/state correction, not a closure.** The landing is
real and verifiable; the row's exit route is not "the attempt landed".

### Evidence FOR the landing

* `tools/p2w-bench/ATTEMPTS.json` → `defect-group-big:stamp`, `history[0]`: `"outcome": "kept"`,
  corrected on 2026-12-26 (`outcome_corrected_at`, `outcome_corrected_why`):
  "The reason string on this same entry says LANDED and 'Committed 2449c5171 + 6cfe2fd88, pushed',
  and the change IS in the tree: git log -S STAMP_ROT finds 2449c5171 and DocxWriter.java:503
  STAMP_ROT is default ON". `outcomes` is now `["kept","reverted","reverted","reverted"]`.
* The code is in HEAD: `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java:503`
  `private static final boolean STAMP_ROT = !"0".equals(System.getProperty("p2w.stampRot"));`
  — javadoc at :487-502 says "DEFAULT ON since 23 Dec 2026; `-Dp2w.stampRot=0` turns it off", and the
  git commits exist in the clone: `2449c5171` "stamp: a rotated stamp box carries its angle in a:xfrm
  rot - 10 documents +1 check in Google, none lost" (23 Dec 13:04) and `6cfe2fd88` "measure: the
  stamp arm on the merged tree - 244 of 244 on both renderers, table stamped".
* It is in use: `DocxWriter.java:8536` `boolean rotBox = STAMP_ROT && Math.abs(ux * uy) > 1e-3;`.
* Its measurement was clean: Google 10 documents +10 checks, all `35_rotation`, 0 lost, 233 of 244
  byte-identical, `regress.py --check` PASS, txt gate PASS.
* The store shows the effect: `35_rotation` now fails on **2 of 244** records only —
  `03_stamp_vertical_90deg` (36/44) and `04_stamp_180deg_upside_down` (36/42) — down from the 10
  documents attempt 1 gained it on.

### Evidence AGAINST closure

* **The row's own check set is empty.** No check id in the 48-id Google registry carries "stamp"
  (verified). `closed_is_measured` therefore returns nothing, so the measurement route that closed
  `defect-group-big:annotation` cannot certify this row. `26DEC-closA-01-…` and
  `defect-group-big:stamp`'s own entry in it say exactly this.
* **The check its findings actually name still fails.** `35_rotation` (the check every stamp finding
  and every attempt measures) fails on 2 of 244 today. A row is not closed by "its fix landed"; the
  closure rule is (a) the row's own check at 0 of 244, or (b) the attempt limit reached and the row
  skipped. Neither holds: 4 of 10 attempts used, and the ledger `state` is `"open"`
  (`skip.py --status`: "OPEN defect-group-big:stamp attempts 4/10").
* **The remaining 2 documents are exactly what attempts 2-4 spent.** `STAMP_ROT`'s own guard
  (`|ux*uy| > 1e-3`, :8536) excludes quarter and half turns by design, and the three later attempts
  on 03/04 were all reverted: rot-only attribute (refused by the p2w debt ratchet on a share@5 rise
  within the 6.8 noise floor), split anchor (refused by the construct ratchet), pre-turned outline
  (clips on 03). So the landing did not finish the row, and the row's history since is three
  refusals, not a no-op.
* **A "kept" attempt is not a closed row anywhere in this pipeline**: `LAST-MESSAGE.md` records
  "Kept attempts vs documents clean: 42 classes with a kept attempt, 28 documents clean - a kept
  attempt is progress inside a class, not a finished document".

### What is legitimately available

The one thing the evidence supports is a **record/state correction** (already partly done: the
outcome was corrected to `kept`), plus — if the owner of `skip.py` accepts it — a `skip.py --skip`
with the landing as the reason, the same mechanism the annotation row used, on the ground that the
fix is in HEAD and the check it addresses now fails on 2 of 244 (attempt 1 gained it on 10 documents,
so 12 carried it before). That is a bookkeeping close,
not a measurement close, and it needs the owner's ruling. What is **not** available is a claim that
the row is closed by measurement: `35_rotation` still fails on 2 of 244 and the row has no own check
the rule accepts.

---

## Open questions

* Whether the owner of `skip.py`/the gate will accept a bookkeeping skip for
  `defect-group-big:stamp` on the strength of the landing (attempt 1 `kept`, `STAMP_ROT` in HEAD at
  `DocxWriter.java:503`), given that `closed_is_measured` cannot certify it and `35_rotation` still
  fails on 2 of 244.
* Whether the owner of the measurer wants the `tablechecks.py` page-side band test that
  `26DEC-table-next-arm-agent.md` §7 names for `75_merged_header_cell_three_columns` (a check-side
  fix, not an attempt this row can spend).
* Whether the `defect-group:image` row may be closed on the four `*image*` checks at 0 of 244 even
  though the group's own files never name them — the rule as coded says no.

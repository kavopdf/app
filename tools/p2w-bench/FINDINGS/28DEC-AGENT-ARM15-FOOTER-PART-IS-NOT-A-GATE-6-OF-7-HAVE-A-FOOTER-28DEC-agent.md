# Is "this document has NO word/footer1.xml part" a valid gate for the 18_displacement arm15 change?

**28 Dec 2026 — read-only check on kavopdf/app (clone at commit `edddae53957f6db709ea5c284e9a62edd9c05c01`). No repo file was modified.**

## Verdict

**Coincidence, not a valid gate — and the premise it rests on does not hold on the build the
pipeline actually measures.**

The construct *does* happen to separate the one measured regression (`402_calendar_month_grid`)
from the one measured gain (`table-with-no-header-row`) — but it does so for a reason that has
nothing to do with arm15's mechanism, it is a property of the engine's own footer-hoist heuristic
rather than of the document class, it admits 54 documents of which 53 have never been measured,
and the five "unchanged" documents that appear to support it are documents arm15's bytes do not
even reach.

---

## 1. The premise is false on the engine the pipeline measures

Engine id `d18f7d0f42813e8d` is the sha256 of `app/src/main/java/com/kavopdf/app/engine/*.java`
(excluding `TxtWriter.java`), the same quantity `corpus-convert.py:engine_sources()` computes.
Recomputed from this clone it is **exactly `d18f7d0f42813e8d`** — the engine of the whole
`benchmarks/gverify-lo` store and the engine the corpus build is keyed on.

I rebuilt that engine from the tree, fetched the 244 corpus PDFs with `corpus-fetch.sh`, and
converted the seven documents in question. Proof that these are the packages the pipeline
measures: the sha256 of `word/document.xml` matches `benchmarks/DOCX-HASHES.json` **for all seven**
(the build reproduces 189 of 244 manifest hashes overall; 55 differ, none of them here).

| document | `word/footer1.xml` | `w:insideH` | spacer `w:before="172"` | `wp:anchor` | solo-18? |
|---|---|---|---|---|---|
| `402_calendar_month_grid` | **yes** | single (000000) | no | 48 | yes |
| `table-with-no-header-row` | **NO** | single (9B9B9B) | **yes** (1) | 2 | yes |
| `365_recipe_card` | **yes** | nil | no | 2 | yes |
| `29_dot_leaders_txtpos` | **yes** | nil | no | 3 | yes |
| `73_marksheet_subject_marks_grade` | **yes** | nil | no | 2 | yes |
| `16_right_aligned_amounts_txtpos` | **yes** | nil | no | 17 | yes |
| `22_invoice_four_columns_txtpos` | **yes** | nil | no | 4 | yes |

**Six of the seven packages contain `word/footer1.xml`. The one that does NOT is
`table-with-no-header-row` — the document arm15 HELPS.** The claim that among the six only 402 has
a footer part and the other five have no footer/header parts at all is not true of this build.

What is true, and is what the gate is really reading: `footPart()` hoists the foot band into a real
`word/footer1.xml` when its guards pass. For `table-with-no-header-row` the foot paragraph's
`w:before` is 98 tw, below the floor `0.04 * pageHeightTw` = 673 tw at `DocxWriter.java:3813`, so
the hoist is declined and the foot line stays as the last body paragraph — the −216 pt run of
attempt 44. For the other six the guards pass and the foot line is in a footer part.

## 2. The five "unchanged" documents are not evidence about the footer

Arm15's two byte edits have no substrate in five of the seven documents: their `w:tblBorders` are
already `nil` on all six sides (`insideH` is not `single`), and they carry no spacer with
`w:before="172"`. Only **two** documents in the whole set contain the bytes arm15 edits:

    insideH single + the 172 spacer:  table-with-no-header-row  -> helped (n_out 196 -> 4, med_dy 11.1 -> -1.2)
    insideH single, no spacer:        402_calendar_month_grid   -> LOSES 59_shape_anchor (46/47 -> 45/47)

That is **n = 2, one positive and one negative**. Any binary property that differs between those
two "separates" the outcome; with one negative it cannot be distinguished from coincidence. The
five neutral documents say nothing either way, because arm15's bytes are not in them — a fact
independent of whether they have a footer part.

## 3. The gate's population is 54 documents, not 2

From the 244 converted packages on this engine:

- `word/footer1.xml` **absent**: **147 of 244** (present: 97)
- `w:insideH` single (arm15's substrate): 82 of 244
- **gate passes AND arm15 has substrate: 54 documents** — of which exactly **one** has ever been
  measured under arm15 (`table-with-no-header-row`)
- solo-18 documents without a footer part: 30 of 53

So the construct is not narrow: it would let arm15 loose on 54 documents on the strength of one
measurement, and it excludes 28 documents that carry `insideH` single.

## 4. The mechanism does not connect the construct to the arm

- **Arm15** edits table rule geometry (`w:tblBorders/w:insideH` -> `val="none"`, per-cell
  `w:pBdr/w:bottom` on every cell's last paragraph in every row but the last) and the empty spacer
  above the table (`w:before` 172 -> 55). Nothing in the arm reads, moves or depends on where the
  foot band lives.
- **The footer-as-body-paragraph construct** is the *tail clause* of `18_displacement` — the one
  remaining 216 pt run of attempt 44 and the FOOTERGAP shave of attempt 45. It is the subject of a
  different arm, not of arm15. The two are independent: attempt 45's own finding is that neither
  half clears the document alone.
- **402's loss is `59_shape_anchor`**, not `18_displacement`. 59 is the drawn-shape/text-position
  check (see `tools/p2w-bench/postpass-cellbox-natural.py:1-30`: "a row whose band lands within
  `ANCHOR_RECT_TOL` of the source's but whose text sits lower inside it - 59_shape_anchor
  convicts"). 402 carries **48 page-anchored `wp:anchor` wps shapes** and 11 cells with a
  collapsed `w:line="1" w:lineRule="exact"` box; `table-with-no-header-row` has 2 anchors and 0
  collapsed cells. The plausible discriminator is the drawn-shape/collapsed-line-box construct —
  and the footer gate does not screen for it at all: **20 of the 54 gate-passing documents carry
  ≥ 48 anchored shapes** (up to 2568 on `Account_Opening_Form_Fillable_filled`; also
  `041122-Account_Opening_Form` 2565, `324_loan_amortisation_schedule` 1483,
  `Prakashan_Print_Fidelity_Handbook` 499, `375_attendance_register` 456,
  `341_shipping_manifest` 301, `305_vaccination_certificate` 276), and 9 of the 28 documents the
  gate excludes also carry ≥ 48. If anchored shapes are the risk variable, the gate admits worse
  cases than the one it excludes.

## 5. The variable is a property of the engine version, not of the document class

`word/footer1.xml` exists only when `footPart()` fires, and `footPart()` is a chain of heuristics
(`DocxWriter.java:3789-3885`): single page only (`:3741`), last text-bearing paragraph, nothing
after it carries text, `w:before >= 0.04 * pageHeightTw` (`:3813`), the body must not be emptied,
the foot band must sit in the bottom 10 % (`:3830`, `:3865`), and the line must not be the only
user of a face (`:3859`). Two engine commits on 25-26 Dec rewrote exactly that band
(`74430aba9`, `5fff33114`; listed in
`FINDINGS/28DEC-AGENT-18_DISPLACEMENT-EVERY-REFUTED-ARM-PREDATES-TODAYS-ENGINE-28DEC-agent.md:15,57,66`).
A gate whose truth value moves when the footer-hoist heuristic is edited — for documents where
arm15's bytes do not exist — is an artefact of one snapshot, not a construct.

## 6. What would settle it

- Apply arm15 to the other 53 gate-passing documents that carry `insideH` single, at minimum the
  20 with ≥ 48 anchored shapes, and check `59_shape_anchor` on them.
- Apply arm15 to the 28 documents the gate excludes (footer part + `insideH` single), at minimum
  the 9 with ≥ 48 anchored shapes, to see whether the excluded side is really safe.
- If the aim is a gate that survives engine changes, the construct to test is "the table's rules
  are drawn as table borders and the cells carry collapsed `w:line="1"` boxes / page-anchored
  shapes", not the presence of a footer part.

---

## Exact files and lines read

**Repo (all under `/scratch/work/CS`, clone of `kavopdf/app`, commit `edddae53`):**

- `tools/p2w-bench/FINDINGS/28DEC-18_DISPLACEMENT-ATT15-REMESURED-ARM15-ALONE-FAILS-ARM15-PLUS-UNSHED-FOOTER-CLEARS-BOTH-RENDERERS-28DEC-fixer.md` — whole file (§1 the arm-15 numbers, §2 FOOTERGAP, §3 arm15+unshaved, §4 why not landed)
- `tools/p2w-bench/ATTEMPTS.json` — key `18_displacement`, `history[18]` (attempt 44) and `history[19]` (attempt 45)
- `tools/p2w-bench/FINDINGS/22DEC-THE-075PT-CHARGE-IS-INSIDEH-AND-THE-TABLE-TOP-IS-A-SEPARATE-591PT-22DEC-fixer.md` — lines 1-80 (arm 15's byte definition, the 172 spacer)
- `tools/p2w-bench/FINDINGS/28DEC-AGENT-18_DISPLACEMENT-EVERY-REFUTED-ARM-PREDATES-TODAYS-ENGINE-28DEC-agent.md` — lines 15, 49, 57, 66
- `tools/p2w-bench/FINDINGS/10DEC-THE-REFUSAL-IS-THE-FOOTER-PARAGRAPH-AND-A-REAL-FOOTER-CLOSES-IT-agent.md` — line 49
- `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java` — lines 2060-2200 (`write()`, `:2099` the `word/footer1.xml` entry, `Ctx.footXml` doc at 2147-2151), 3700-3790 (`:3741` single-page guard, `:3744` the `footPart` call), 3789-3890 (`footPart()`; `:3813` the 0.04 floor, `:3830`/`:3865` the 0.90 foot-band tests, `:3859` the only-user-of-a-face guard)
- `tools/p2w-bench/corpus-convert.py` — lines 240-290 (`engine_sources()`, the engine id definition)
- `tools/p2w-bench/build-engine.sh`, `tools/p2w-bench/jdk-fetch.sh`, `tools/p2w-bench/corpus-fetch.sh` — read to build the engine and fetch the 244 PDFs
- `tools/p2w-bench/postpass-cellbox-natural.py` — lines 1-40 (what 59_shape_anchor convicts on)
- `tools/p2w-bench/corpus-changed.py` — lines 1-60 (manifest hashes `word/document.xml`, not the zip)
- `benchmarks/DOCX-HASHES.json` — used to prove the rebuilt packages are the measured ones
- `benchmarks/gverify/{402_calendar_month_grid,table-with-no-header-row,365_recipe_card,29_dot_leaders_txtpos,73_marksheet_subject_marks_grade,16_right_aligned_amounts_txtpos,22_invoice_four_columns_txtpos}.json`
- `benchmarks/gverify-lo/{same seven}.json`

**Measured (sandbox, this session):** engine built from the tree; 244 PDFs fetched; all 244
converted with `ConvertAll`; packages inspected with Python `zipfile`/`re`. Output dirs
`/scratch/work/allout` (244 `.docx`), `/scratch/work/outdocx` (the seven).

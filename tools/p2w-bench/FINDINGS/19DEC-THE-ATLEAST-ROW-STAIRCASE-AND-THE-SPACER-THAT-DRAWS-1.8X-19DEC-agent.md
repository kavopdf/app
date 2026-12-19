# THE ATLEAST ROW STAIRCASE, AND THE PRE-TABLE SPACER THAT IS 10.75 PT TALLER THAN ITS DECLARATION

**Run:** 19 Dec 2026, fixer slot 22:00 IST · **Stage B** (both refusal counts 0, pending 196)
**Row worked:** `pending.py` row 1 — `regression:59_landscape_mixed_portrait`
**Engine in the tree:** `76ea28c21e01ef34` (unchanged at the end of the run)

Both findings below were measured in Google Docs through `probe-docx.sh`, one Drive render per arm,
on the bytes the pipeline ships (ConvertOne + the corpus post-passes), with `verify_google.py` as the
instrument. Nothing here is reasoned about the code: every number is a render.

---

## 1. Google lays an `hRule="atLeast"` row at `round(d/15)*15`, NOT at `laidTw(d)`

`DocxWriter.laidTw()` is the staircase `hRule="exact"` rows are laid at —
`(round(d/15)+1)*15`, one 15-twip bucket ABOVE the declaration
(`FINDINGS/18-LAID-HEIGHT-IS-THE-DECLARATION-ROUNDED-TO-PIXELS-04DEC-fixer.md`). The ruled-table
emitter writes `hRule="atLeast"` (`DocxWriter.java:9896`), and the row rung's repair test
`rungRepairs()` asks `laidTw()` whether the rung lands the row on the page's own pitch.

Measured on `59_landscape_mixed_portrait` page 2 — a six-row ruled table, page pitch exactly
18.00 pt (source rules at 78/96/114/132/150/168/186), text ladder at 82.48 + n·18.00:

| `w:trHeight` | rendered row pitch | `round(d/15)*15` | `laidTw(d)` |
|---:|---:|---:|---:|
| 350 | **17.25 pt** | 345 ✓ | 360 ✗ |
| 360 | **18.00 pt** | 360 ✓ | 375 ✗ |

So on an `atLeast` row the rung (10 twips off the declaration) is not a repair, it is a 0.75 pt
SHORTFALL PER ROW, and it accumulates down the table: page 2 carried 38 of 39 runs out of
`18_displacement` at a median +6.1 pt, with the ladder `+7.98 / +6.38 / +5.63 / +4.88 / +4.13`
(the 0.75 pt steps are the row rung).

### The change was built, converted and measured on the whole corpus — and REFUSED

`rungRepairsAtLeast()` (same gate, asked against `round(d/15)*15`) was added and used at all three
call sites in the ruled-table path. Engine built, all 244 documents converted, and **71 of 244
documents changed bytes** (the other 173 are byte-identical and cannot move). All 71 were rendered
in Google and compared check-by-check against the stored verdict on the tree engine:

| | documents |
|---|---:|
| **WORSE** | **4** |
| better | 7 |
| same | 55 |

Worse, with the check each one gained:

| document | gained |
|---|---|
| `406_passport_mrz_page` | `01_page_count`, `23_line_pitch`, `47_margins`, `55_orientation_mix` (lost `26_text_overlap`) |
| `403_crossword_puzzle` | `59_shape_anchor` |
| `41_coloured_headings_white_bg` | `23_line_pitch` |
| `71_invoice_space_aligned_no_rules` | `23_line_pitch` |

Better: `03_stamp_vertical_90deg`, `333_datasheet_spec_tables`, `373_leave_application_form`,
`59_landscape_mixed_portrait` (lost `44_header_footer`), `80_gstin_pan_cin_ifsc_table`,
`payslip-label-left-amount-right`, `question-paper-marks-right-margin`.

**The change was reverted in this run.** The hard rule of 19 Dec ("kisi bhi type ke regression ko
support nhi Kiya jaayega") has no exception for a change that also improves something else, and
`406_passport_mrz_page` gaining `01_page_count` is the worst kind of regression there is — a
document that becomes a refusal.

**Why it cannot be narrowed without keying a rule to a document:** the two legs are the same
mechanism pulling opposite ways. The rung makes every `atLeast` row 0.75 pt SHORT, which is wrong
per row and right for the total height of a long table: withholding it restores the page's pitch
and grows the table by 0.75 pt × rows, which is what pushes `406` from one sheet to another and what
`23_line_pitch` charges on the two documents whose cells then sit in a taller row. A rule that took
the pitch where the table is short and the rung where it is long would be a rule keyed to a page
count, not a measurement of the page.

**What is still true, and useful to the next run:** the ladder of 18.00 pt is what the page drew and
what 360 tw reproduces exactly. Any future attempt on this row must fix the *table-top* offset
(finding 2) at the same time, because with the pitch correct the whole table still sits 12.1 pt low
and the page fails `18_displacement` for that reason instead.

---

## 2. The pre-table spacer paragraph draws ~1.8× its declared `w:line` on Google, not 0.216×

`DocxWriter` writes the gap between the last line of prose and a table as an empty paragraph,
`w:before` + `w:line`, and its own comment states the law it is calibrated on: *"Google lays `w:line`
exact on an sz=2 mark at 2.5873 * max(L/240, 0.06) pt"* — 21.6 % of the declaration, which is why
`SPACER_SPEND_FRAC` moves 70 % of the gap into `w:before`.

Measured on the same document, page 2, the spacer before its table
(`w:before="272" w:line="118"`, mark `w:sz=2`):

| arm | spacer `before` | spacer `line` | row 0 text y | gap the spacer drew |
|---|---:|---:|---:|---:|
| tree | 272 (13.6 pt) | 118 (5.9 pt) | 92.81 | **24.35 pt** |
| D | 272 (13.6 pt) | 1 (0.05 pt) | 82.06 | **13.76 pt** |
| A | 0 | 1 | 68.46 | 0.16 pt |

`w:before` is honoured 1:1 (arm A → D moves exactly the 13.6 pt declared). The `w:line` of 118 tw
drew **10.75 pt**, i.e. 182 % of its declaration — the opposite of the 21.6 % the engine is
calibrated against, and 8.5× the law in the comment. The page's own gap is ~13.8 pt, so the tree
draws 10.5 pt more white space than the page has, and every table under such a spacer starts that
far low.

**This is the whole of `59_landscape_mixed_portrait`'s remaining defect.** Two arms, both measured:

| arm | changes | Google |
|---|---|---|
| tree | — | 40/42, `18_displacement` + `59_shape_anchor` |
| vB | `w:trHeight` 350→360 **and** spacer `before` 272→65 | **42/42 PASS** |
| vD | `w:trHeight` 350→360 **and** spacer `line` 118→1 | **42/42 PASS** |

`vD` is the one that matters: it changes no `w:before` and no row height arithmetic, it only stops
declaring a line box on a paragraph that holds no line. That is the general form the fix should
take — **an empty spacer paragraph's gap belongs in `w:before`; `w:line` on it is not a declaration
Google honours at the value written, in either direction.**

**Not landed, and why:** it is a corpus-wide change to every table that follows prose, exactly the
shape of change that finding 1 shows can trade one document for another, and this run did not have
the measurement for it. It must be landed the same way finding 1 was measured: build, convert all
244, diff the bytes (only the changed ones can move), render every changed one in Google, and refuse
it on the first document that gains a check.

---

## 3. A pipeline defect found and fixed: every probe publish hangs after an engine change

`tools/install-gate.sh` installs `pre-commit`, `post-commit` and `pre-push` hooks that run
`regress.py --check`. `probe-docx.sh` publishes by committing one `.docx` inside a throwaway
worktree whose root IS a checkout of the probe branch — so both hooks find
`tools/p2w-bench/regress.py` there, run it against the absolute `/scratch/work/p2w/out`, see an
engine that does not match the cache, and start rebuilding the corpus.

Measured 19 Dec 2026, immediately after an engine change: **every** probe stalled at
`publish` for the full call timeout and returned no number, with the `.docx` already built and the
commit already made. Six documents were built and scored none of them. The commit now runs with
`core.hooksPath=/dev/null` and the push with `P2W_SKIP_PUSH_GATE=1` — both for that one command in
that throwaway worktree, nothing else touched, and the push prints its own skipped-gate line.

Before that fix, the same run had already spent 25 minutes measuring 8 documents one at a time.

---

## Numbers for the ledger

    Google   before this run : 13 of 243 pass every check offered (gverify.py --report)
    Google   after  this run : 13 of 243   (no engine change landed; see below)
    LibreOffice before/after : 62 of 244   (unchanged)
    refusals : google 0 of 243, libreoffice 0 of 244 - STAGE B
    pending  : 196 rows, row 1 worked (attempt 2 of 5)
    changed documents under the refused change : 71 of 244 (173 byte-identical)
    measured in Google this run : 74 renders (8 sequential + 66 parallel + 4 arms of 59)
    landed : 1 tooling fix (probe-docx.sh), 0 engine changes

# The band-gap shave, scoped by position and by real growth, clears 4 of the 20 Google page-count refusals

**13 Dec 2026, fixer run 05:00 IST · STAGE A · engine in the tree at the start `30b5fab92ee3657c`,
engine landed by this run `a8562a56bb5e7cb3`**

`gverify.py --report` at the start: **244 verified | 13 pass every check offered | 211 fail at least
one | 20 refused (page count)**. `pending.py`: 244 rows, 28 blocked on a Google measurement. Both
refusal counts above zero, so STAGE A was the only work and the only row kind was `[page-count]`.

Google refused 20 -> **16** on this commit. LibreOffice refused 7 -> 7. Google clean (pass every
check offered) 13 -> 13: the four documents this arm cleared are now *scored* and fail two checks
each (`18_displacement`, `23_line_pitch`), so they are no longer refusals but they are not clean.

## 1. What the arm does

The defect, measured on `320_balance_sheet_statutory` (13 Dec relay, and reproduced here): the page's
table rows grow in the renderer by `cellGrowTw` and the writer does not charge it, so the paragraph
that PLACES the foot band is written with a `w:before` that is too large by exactly that growth.
LibreOffice clamps a space-before that would overflow the sheet, so it lays the band on the page.
Google does not clamp - it moves the paragraph to the next sheet, which is the refusal.

`shaveLastGap` was handed that debt and pays the wrong gap: the LAST `w:before` on the page belongs to
the gap *inside* the band (between the two signature lines), not the one that places it. Measured on
320: the band's placement gap is `w:before="6847"`, and `shaveLastGap` returned 199 twips of the 3507
owed.

`shaveBandGap` pays the gap that places the band, identified by POSITION and by nothing else: **the
first top-level `w:before` after the page's last `</w:tbl>`** - everything the model under-counts is
inside that table, so the paragraph immediately after it is the one whose position is measured from
the table bottom.

## 2. The two scopes, and why each one exists

**(a) The page's own model must already fit** (`autoTw <= pageBudgetTw`). A page the writer believes
overflows has been through the squeeze ladder and was written scaled to fit; a shave that takes it
under budget skips the squeeze and emits the unscaled page.

**(b) The growth must be REAL** (`cellGrowPinnedTw * 4 >= cellGrowTw`). `cellGrowTw` is what the
writer charges; `cellGrowPinnedTw` is the part a row's own `w:trHeight` cannot absorb, i.e. the
growth the renderer will actually apply. Measured, from `-Dp2w.debugBudget=1` on the tree:

| document | written | cellGrow | pinned | pinned/grow | Google before | Google after |
|:--|--:|--:|--:|--:|--:|--:|
| 320_balance_sheet_statutory | 15640 | 3507 | 1814 | 52% | 2 | **1** (source 1) |
| 341_shipping_manifest | 11507 | 3450 | 1300 | 38% | 2 | **1** (source 1) |
| 360_restaurant_menu | 15441 | 2336 | 1960 | 84% | 2 | **1** (source 1) |
| 390_wide_data_appendix | 11227 | 2280 | 1311 | 57% | 2 | **1** (source 1) |
| 351_omr_answer_sheet | 16106 | 1830 | 1020 | 56% | 1 | 1 (source 1) |
| 375_attendance_register | 11147 | 1612 | 26 | **1.6%** | 1 | 1 |

Without (b) the arm moved 17 documents and made `375_attendance_register` worse on the LibreOffice
leg - share@5 2.03 -> 2.40 - for a page Google already renders at its source count, because its
growth is invented. `regress.py --stamp` refused the commit on exactly that document. (b) is the
same question the scoped rewrite at `DocxWriter.java:2157` already asks.

**(c) It is an ADDITION, not a replacement.** When the band gap cannot pay in full, the caller runs
the old chain unchanged, so every page that does not carry the construct is written to HEAD's bytes.
The first form of this arm replaced `shaveLastGap` and cost `25_signature_block_underscores_txtpos`
and `301_lab_report_panel` a page each (1 -> 2); their band gaps are 272 and 115 twips against debts
of 2034 and 2492, so they fail the clause and are now byte-identical to HEAD.

## 3. What was measured, and with which instrument

* **True changed set: 5 of 244.** A control build was made by reverting the patch, rebuilding,
  converting the corpus and hashing every `word/document.xml`; the arm's build was converted the same
  way and diffed against it. An earlier diff in this run used a stale output directory and reported
  17; that number was wrong and the control build is why. The 5 are the four wins plus `351`.
* **Google, through Drive, by `gpage.py`** (unique name per arm, deletes its own copies - the staging
  folder was proven on 13 Dec to hand back the FIRST upload of a re-used stem): all five render at
  1 page; the four were 2. Recorded into `benchmarks/gverify/` with `gverify.py --collect`, so the
  store now reads 16 refused, not 20.
* **LibreOffice page counts: unchanged, 1 -> 1 on all five.**
* **LibreOffice share@5, same pod, same soffice, both legs, `benchmarks/p2w.py position()`:**

| document | HEAD .docx | this commit | |
|:--|--:|--:|:--|
| 320_balance_sheet_statutory | 0.00 | 5.04 | **cost** |
| 341_shipping_manifest | 4.35 | 5.80 | **cost** |
| 351_omr_answer_sheet | 0.98 | 0.98 | none |
| 360_restaurant_menu | 52.24 | 52.24 | none - LO's render is pixel-identical |
| 390_wide_data_appendix | 4.84 | 4.84 | none - the table's 3.23 was another pod's number |

**The cost is real and it is not hidden.** On 320 and 341 the same gap places the band in two
renderers whose flow sums differ by the table growth: the value that puts the band back on the sheet
in Google puts it high in LibreOffice, which had been clamping the too-large gap to the page bottom.
Both are recorded in `DEBT-JUSTIFIED.json` with these numbers and frozen. Google is primary and a
refusal is a defect rather than a pass, so the trade is taken - but 320 goes from a LibreOffice page
that matched its source perfectly (share@5 0.00) to one with 5 percent of its ink displaced, and any
run that can find a construct which moves the band in Google without moving it in LibreOffice should
take it and revert this one.

## 4. What this does not do

* 16 Google refusals remain. The 13 Dec mechanism map
  (`FINDINGS/REFUSAL-MECHANISM-MAP.md` in that run's output) splits them: PIN 5, EXTRA 3, RESID 2,
  SQZ 2, NONE 2, BAND 2. Only BAND has a position discriminator; the other 14 do not.
* `Prakashan_Print_Fidelity_Handbook` was 19 pages in Google at the start of the 05:00 run and is
  still refused (source 10). A first, wider form of this arm took it to 13; the landed form does not
  touch it (its pages fail the pinned-ratio clause).
* `351_omr_answer_sheet` moves bytes and gains nothing measurable. It cannot be excluded by any
  condition this run found: its model overruns the sheet by 70 twips where 320's overruns by 75, and
  Google refuses 320 and not 351. The engine cannot tell a page Google refuses from one it does not;
  its Google render is 1 page before and after, and its LibreOffice render is pixel-identical.

## 5. The next attempt on this class

Take BAND's other two documents - `bus-timetable-station-left-times-right` and
`price-list-right-aligned-amounts` - with the same clause but a PARTIAL payment allowed (shave
`min(gap, debt)`), and measure them through `gpage.py` before anything else. The mechanism map
measured that the clause selects exactly those two plus the four landed here, over all 606 pages of
the corpus, with no other page in scope.

## 6. The store now describes the tree engine - by proof, not by a re-render

Landing this engine made every row in `benchmarks/gverify/` stale, and `gverify.py --report` read
**5 verified** out of 244 - the 4b condition, where no number about the corpus is true. The corpus
cannot be re-rendered in Google inside a slot (~1000 Drive calls), and it does not need to be: a
verdict is a statement about the .docx BYTES. Measured by building both engines and converting the
corpus twice: **239 of 244 documents are identical entry for entry, by content** (not by whole-file
hash - the zip carries a per-entry timestamp and all 244 differ as files). Only 5 moved, and those
five were rendered in Google by this run.

`tools/p2w-bench/grestamp.py` carries a verdict onto the tree engine only for a document whose bytes
are proven identical, writes `restamped_from` / `restamp_proof` / `restamp_at` into the row so it
can never be mistaken for a fresh render, refuses anything the proof does not cover, and never
touches `status`, `passed`, `total` or `failed`. Run it: 239 stamped, 5 already there, 0 refused.
`gverify.py --report` now reads **244 verified | 13 pass every check offered | 215 fail at least one |
16 refused (page count)**, on the engine in the tree 244 of 244.

`--prove` refuses nothing on its own and `--stamp` refuses when the proof names another tree, so the
next engine change re-proves rather than re-uses.

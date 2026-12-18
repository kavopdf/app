# Can `-Dp2w.lineRule=auto` be scoped to a "spacer-paragraph / shape-carried" document property?

**Diagnosis only. No engine change was made, nothing was committed, nothing was pushed, no PR was
opened, no file in `/scratch/input` was touched and nothing was deleted.**

Written 18 Dec 2026 on the built 244-document `.docx` corpus of this tree
(`engine 4c4ab5349244b4f2`, `244 converted in 1.7 min (6 workers)`).

The question: can the auto construct be scoped to a property that puts `eq-matrix-05` (2 -> 1) on the
right side and `300_prescription_rx` (1 -> 2) on the wrong side?

**The answer, up front: no. A threshold on the proposed property exists arithmetically, but it is not a
scope. The tightest threshold that still fires on `eq-matrix-05` fires on 10 of the 244 documents, and
one of those 10 is `Prakashan_Print_Fidelity_Handbook` - the document the engine's own record says the
same construct takes from 13 sheets to 19. The property also runs the wrong way on its most literal
reading: `eq-matrix-05` has FEWER text-less paragraphs than `300_prescription_rx`, 2 of 25 against
3 of 16, so a "zero text runs" test cannot fire on it without firing on the document that must not be
fired on.**

---

## 0. What was measured, and what was not

Measured here, by this run:

* the structural numbers in §2, §3 and §5, read out of `word/document.xml` of every one of the 244
  built `.docx` in `/scratch/work/p2w/out` (`/scratch/work/probe/analyse2.py`,
  `/scratch/work/probe/delta.py`);
* the source sheet counts, from `benchmarks/RANKING.csv` (`pages`);
* the current Google page counts for the five focus documents, from the verdict store
  `benchmarks/gverify/*.json`, which `gverify.py --report` reports as current against the engine in
  the tree: `google 236 of 236`.

**Not measured here, and this is the one hole in the finding: no new Google page count.** The
documented route needs the platform `upload` tool to put a local `.docx` into Drive as an `s3key`, and
that tool is not in this run's toolset. `GOOGLEDRIVE_CREATE_FILE` rejects a local path
(`s3key '/scratch/work/p2w/out/eq-matrix-05.docx' belongs to another project or session`) and
`GOOGLEDRIVE_UPLOAD_FILE` / `GOOGLEDRIVE_RESUMABLE_UPLOAD` / `GOOGLEDRIVE_UPLOAD_FROM_URL` all take an
`s3key` or a URL, not a path. So every page count quoted below is one this repository already measured,
named as such, and none of the *fired sets* in §6 was rendered in Google. That is stated again in §8
and in the Open questions.

The two facts this run did not re-measure, because the brief says they are already measured: with
`-Dp2w.lineRule=auto`, `eq-matrix-05` renders 1 page and `300_prescription_rx` renders 2. Current
without the flag: `eq-matrix-05` = 2 pages (store: `page_count_refused`, `pages 2`, `want 1`, measured
2026-12-17T19:54:42), `300_prescription_rx` = 1 page (store: `status ok` on a 1-sheet source,
2026-12-16T19:21:05).

---

## 1. The premise in the brief does not survive the measurement, and the correction matters

The brief describes `eq-matrix-05` as "4 paragraphs that carry anchored shapes and 24 spacer
paragraphs whose entire flow is `w:line`/`w:before` pitch ... its text lives inside `wps:txbx` text
boxes". Measured, the document's body is:

    28 body children = 25 w:p + 2 w:tbl + 1 w:sectPr

    36 wp:anchor, all of them in 4 top-level paragraphs (paragraphs 0, 20, 22, 24 - 1, 17, 1, 17)
    35 wps:txbx, in 3 of them (paragraphs 20, 22, 24 - 17, 1, 17)
    20 of the 25 top-level paragraphs carry real FLOWED text - 321 characters, e.g.
        "Matrices and Determinants", "A general 2 x 2 matrix with its entries in a square bracket",
        "det A = | a11 a12 ; a21 a22 | = a11a22 - a12a21. (2)"
     5 top-level paragraphs carry no flowed text: 3 of those are the pure shape carriers (20, 22, 24)
        and exactly TWO are empty spacer paragraphs (21: before=1469 line=631; 23: before=590 line=254)
     2 top-level paragraphs carry no text at all - those same two spacers

(Indices here and in §5 are 0-24 over the 25 top-level `w:p` children; in `w:body` order the two tables
sit at children 22 and 25, and `w:sectPr` at 27.)

So the "24 spacer paragraphs" are not spacers: they are 20 ordinary flowed-text paragraphs plus 2
empty ones, and what is hairline about them is the **line box** (`w:line="13" lineRule="exact"`,
`w:line="11"`), not their content. Their pitch lives in `w:before` (673, 286, 159, 21, 0, 91, 122, 425,
147, 37, 63, 46 twips ...). That is the property that separates them from `300_prescription_rx`, and it
is a property of the *line rule*, not of the paragraph's emptiness or of where the text lives.

This distinction is the whole finding, because it decides which part of the document the construct
helps and which part it hurts - see §5.

---

## 2. The test, defined precisely

Read from `word/document.xml` of the built `.docx` (not from the PDF, not from the source), over the
document body:

| symbol | definition | units |
|---|---|---|
| **T** | `chars in w:t inside wps:txbx / (chars in w:t inside wps:txbx + chars in w:t outside any wps:txbx)`; whitespace-stripped, whole body incl. table cells | 0..1 |
| **Z_top** | top-level `w:p` children of `w:body` with **no flowed text** (no non-blank `w:t` outside a `wps:txbx`) / all top-level `w:p` | 0..1 |
| **Z_top_empty** | top-level `w:p` with **no text at all** (no non-blank `w:t` anywhere, in or out of a box) / all top-level `w:p` | 0..1 |
| **Z_all** | as `Z_top` but over **every** `w:p` in the body, table-cell paragraphs included | 0..1 |
| **H** | paragraphs written `w:lineRule="exact"` with `w:line <= 20` twips (a hairline line box, the pitch carried in `w:before`) / every `w:p` in the body | 0..1 |

`Z_top_empty` is the brief's "ratio of body paragraphs with zero text runs", taken literally. `T` is the
brief's "share of body text that lives inside `wps:txbx`". `Z_top` is the looser reading ("no *flowed*
text"). All five were computed so that no choice of definition is left unmade in the write-up.

---

## 3. The numbers: both documents, the other three refusals, and 14 controls

All from `/scratch/work/probe/joined.csv` (244 rows).

| document | src pages | top p | tbls | T | Z_top | Z_top_empty | Z_all | H | Google now |
|---|---|---|---|---|---|---|---|---|---|
| **eq-matrix-05** | 1 | 25 | 2 | **0.6908** | 0.2000 | **0.0800** | 0.4535 | 0.4942 | **2 (refused)** |
| **300_prescription_rx** | 1 | 16 | 2 | **0.0000** | 0.1875 | **0.1875** | 0.1071 | 0.0714 | 1 (ok) |
| 041122-Account_Opening_Form | 9 | 403 | 26 | 0.3196 | 0.1117 | 0.0868 | 0.3197 | 0.4698 | 12 (refused) |
| Account_Opening_Form_Fillable_filled | 9 | 397 | 28 | 0.3195 | 0.1209 | 0.0932 | 0.3328 | 0.4529 | 12 (refused) |
| Prakashan_Print_Fidelity_Handbook | 10 | 137 | 12 | 0.7752 | 0.2555 | 0.1606 | 0.4363 | 0.1406 | 11 (refused) |
| *controls, ordinary passing documents* | | | | | | | | | |
| eq-inline-01 | 1 | 23 | 0 | 0.5533 | 0.0435 | 0.0000 | 0.3333 | 0.6970 | 1 |
| legal-lineno-table-04 | 1 | 14 | 1 | 0.6944 | 0.2143 | 0.0714 | 0.4912 | 0.5439 | 1 |
| 19_hanging_indent_txtpos | 1 | 22 | 0 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 1 |
| 301_lab_report_panel | 1 | 15 | 1 | 0.0000 | 0.0667 | 0.0667 | 0.1059 | 0.0941 | 1 |
| 320_balance_sheet_statutory | 1 | 9 | 2 | 0.0000 | 0.2222 | 0.2222 | 0.1932 | 0.1705 | 1 |
| 363_warranty_card | 1 | 14 | 2 | 0.0000 | 0.2143 | 0.2143 | 0.1176 | 0.1176 | 1 |
| bus-timetable-station-left-times-right | 1 | 8 | 1 | 0.0000 | 0.1250 | 0.1250 | 0.0058 | 0.0000 | 1 |
| price-list-2col-dense-right-aligned | 1 | 5 | 1 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 1 |
| script-devanagari-heavy-08 | 1 | 12 | 1 | 0.0000 | 0.0833 | 0.0833 | 0.0303 | 0.9697 | 1 |
| 59_landscape_mixed_portrait | 2 | 24 | 1 | 0.0000 | 0.0833 | 0.0833 | 0.0370 | 0.0185 | 2 |
| 60_page_border | 1 | 15 | 0 | 0.2176 | 0.0667 | 0.0000 | 0.7742 | 0.0161 | 1 |
| 400_comic_page_speech_bubbles | 1 | 2 | 0 | 0.9615 | 0.5000 | 0.0000 | 0.9630 | 0.0741 | 1 |
| policy-2col-spanning-section-heading | 1 | 7 | 0 | 0.9700 | 0.1429 | 0.0000 | 0.9130 | 0.1014 | 1 |
| 331_pid_diagram | 1 | 2 | 0 | 0.9312 | 0.5000 | 0.0000 | 0.9630 | 0.0741 | 1 |

Corpus context for `T`: 219 of the 244 sources are one sheet (so `-Dp2w.autoScope=single` restricts to
219 and, as already known, keeps both of these); 52 documents have `T > 0` (47 of the 219 one-sheet
ones); 13 one-sheet documents have `T >= 0.5`. **`eq-matrix-05` is 10th of 244 on `T` (8th of the 219
one-sheet ones)** - nine documents carry a larger share of their text in text boxes than it does.

---

## 4. What the two documents do *not* differ in

Read straight off §3, these are the tests that fail before any threshold is chosen:

* **`Z_top_empty` (the literal "zero text runs" ratio) is inverted.** `eq-matrix-05` = 2/25 = 0.0800,
  `300_prescription_rx` = 3/16 = 0.1875. The document that must be fired on has *fewer* empty
  paragraphs than the document that must not be, as a share and in absolute count - so the test has to
  run backwards (`stat <= t`) to separate them at all, and the tightest such threshold fires on **125**
  of the 244 documents (177 at the loosest end of the band). It is the worst member of the family, not
  a usable one.
* **`Z_top` (no flowed text) barely separates them at all**: 5/25 = 0.2000 against 3/16 = 0.1875. The
  whole band between the two is `(0.1875, 0.2000]`, and 79 of 244 documents sit above 0.1875 - so the
  band fires on 79 documents whichever end of it is chosen. One paragraph either way moves it.
* **The shape-carrier count does not separate them either**: 4 top-level paragraphs carry all 36
  anchors in `eq-matrix-05`; 2 top-level paragraphs carry 42 of the 43 anchors in
  `300_prescription_rx` (share 0.16 vs 0.125; 0.0741 vs 0.1111 as a share of `p`+`tbl` children).

---

## 5. The one measurement that refutes the premise outright

Apply the engine's own `spacing()` arithmetic (`DocxWriter.java`, the `auto` branch) to each paragraph
of the **built, default (`exact`) `.docx`** and ask what Google would be charged before and after.
Under `exact` Google lays its own line height `h` and charges `w:before` on top: `B + h`. Under `auto`
the engine writes `B' = B + L - 1.15*size*20` (floored to 0, with `line = B+L`, when that is negative)
and `line="240" lineRule="auto"`, i.e. one line: `B' + h`. So the change is

    delta = B' - B = L - 1.15*size*20      (normal branch),   or   -B   (floored branch)

and `h` cancels. Positive = Google gets a looser page, negative = tighter. `size` is the
character-weighted mean `w:sz` of the paragraph's flowed runs. This is arithmetic on the source applied
to the built document, **not a page count** - see §7 for why it cannot be trusted as one.

`eq-matrix-05`, all 25 top-level paragraphs:

| idx | rule | before | line | size pt | delta (pt) | content |
|---|---|---|---|---|---|---|
| 0 | exact | 0 | 13 | 14.0 | 0.00 | "Matrices and Determinants" |
| 1 | exact | 673 | 13 | 10.5 | **-11.43** | "A general 2 x 2 matrix with its entries ..." |
| 2 | exact | 286 | 13 | 10.5 | **-11.43** | "[ ]" |
| 3 | exact | 159 | 13 | 10.5 | -7.95 | "a" |
| 4 | exact | 21 | 11 | 7.5 | -1.05 | "11" |
| 5-11 | exact | 0..122 | 13/11 | 10.5/7.5 | 0.00 .. -6.10 | matrix entries |
| 12 | exact | 425 | 13 | 10.5 | **-11.43** | "and its determinant is" |
| 13-19 | exact | 21..147 | 13/11 | 10.5/7.5/8.1 | -7.35 .. -1.05 | determinant |
| 20 | exact | 0 | 1 | - | 0.00 | 17 anchors + 17 txbx (carrier) |
| **21** | exact | **1469** | **631** | - | **+20.05** | **empty spacer** |
| 22 | exact | 0 | 1 | - | 0.00 | 1 anchor + 1 txbx (carrier) |
| **23** | exact | **590** | **254** | - | **+1.20** | **empty spacer** |
| 24 | exact | 0 | 1 | - | 0.00 | 17 anchors + 17 txbx (carrier) |
| | | | | | **sum -57.1 pt** | |

The 20 flowed paragraphs are the entire gain: **-1567.5 twips**. The three pure carriers are unchanged
(0.0). **The only two paragraphs the construct makes worse are exactly the two spacer paragraphs**
(+425 twips between them), so the net for the 25 top-level paragraphs is -1142.5 twips. Whole body
including table cells: `eq-matrix-05` -5186 twips (-259.3 pt) over 172 paragraphs (71 tightened, 51 loosened, 50
unchanged).

`300_prescription_rx`, all 16 top-level paragraphs: **13 are already written
`lineRule="auto"`** (12 at `w:line="240"`, one at 477) and 11 of those get looser, by +1.65 to +4.53 pt
each - their text is 6.5-9 pt, i.e. below the 10.43 pt break-even of `240/23`, so every one of them is
charged `240 - 1.15*size*20` extra. The 3 `exact` paragraphs (2 empty spacers, 1 shape carrier) tighten
by -6.75 and -6.10 pt, the carrier unchanged. Sum **+23.1 pt**; whole body +24.5 pt over 56 paragraphs
(46 loosened, 4 tightened, 6 unchanged).

So the brief's scoping intuition runs the wrong way round:

* the document the construct **fixes** is 100% `lineRule="exact"` hairline with the whole pitch in
  `w:before`, and the construct pays out on its 20 **ordinary flowed-text** paragraphs;
* the document the construct **breaks** is 81.25% `lineRule="auto"` already (13/16 top-level
  paragraphs), and the construct costs it +1.65 to +4.53 pt on each of those 11 paragraphs because
  their text is 6.5-9 pt, under the break-even;
* and inside `eq-matrix-05` the "spacer paragraphs" are the **cost** of the construct, not the
  beneficiary.

The rank correlation between the proposed property and this delta, over all 244 documents, is
`T` vs delta: **-0.159** (one-sheet: -0.182); `Z_all` vs delta: -0.142. There is no relationship to
scope on. The only statistic in the family that tracks the delta at all is `H`, the hairline share, at
**-0.490** - and that is the line rule, not the spacer ratio.

---

## 6. If a threshold exists, what it is and what it fires on

For each statistic, a threshold must fire on `eq-matrix-05` and not on `300_prescription_rx`. That
leaves a band. The count below is how many of the 244 built documents a threshold anywhere in that band
fires on - the **minimum** is a threshold set to `eq-matrix-05`'s own value (the tightest possible),
the **maximum** is a threshold set to `300_prescription_rx`'s value (the loosest possible).

| statistic | eq-matrix-05 | 300_prescription_rx | separating band | fires on (min) | fires on (max) |
|---|---|---|---|---|---|
| `T` (share of body chars inside `wps:txbx`) | 0.6908 | 0.0000 | (0.0000, 0.6908] | **10** | 52 |
| `Z_all` (share of all paragraphs with no flowed text) | 0.4535 | 0.1071 | (0.1071, 0.4535] | **26** | 76 |
| `Z_top` (share of top-level paragraphs with no flowed text) | 0.2000 | 0.1875 | (0.1875, 0.2000] | **79** | 79 |
| `H` (hairline `exact` share) | 0.4942 | 0.0714 | (0.0714, 0.4942] | **65** | 105 |
| `Z_top_empty` (share with no text at all) | 0.0800 | 0.1875 | inverted: `<= t`, [0.0800, 0.1875) | **125** | 177 |

So the honest statement is: **a separating threshold exists for all five statistics (for
`Z_top_empty` only by running the test backwards), and the tightest of them - `T > 0.690750`, i.e. a
threshold placed on `eq-matrix-05`'s own value - fires on 10 of the 244 documents.** The ten, with
source sheets:

| document | T | src pages | whole-body delta (twips) |
|---|---|---|---|
| 15_stamp_on_scanned_page | 1.0000 | 1 | +230 |
| policy-2col-spanning-section-heading | 0.9700 | 1 | -1112 |
| magazine-2col-pullquote-spanning | 0.9696 | 1 | -935 |
| 400_comic_page_speech_bubbles | 0.9615 | 1 | 0 |
| 331_pid_diagram | 0.9312 | 1 | 0 |
| 69_two_col_legal_numbered_clauses | 0.8602 | 1 | -1460 |
| **Prakashan_Print_Fidelity_Handbook** | 0.7752 | **10** | -6372 |
| academic-paper-ieee-2col-abstract | 0.7218 | **2** | -1525 |
| legal-lineno-table-04 | 0.6944 | 1 | -5542 |
| **eq-matrix-05** | 0.6908 | 1 | -5186 |

**This set is not a scope, for four separate measured reasons.**

1. **It contains the corpus's worst recorded casualty of the construct.** `Prakashan_Print_Fidelity_Handbook`
   is in the set at `T = 0.7752`, above `eq-matrix-05`, and it is a 10-sheet source that renders 11
   pages today. The engine's own note in `DocxWriter.java` records that unscoped auto took it from 13
   to 19 sheets. A property that puts `eq-matrix-05` and `Prakashan` on the same side of the line has
   not found the mechanism.
2. **`T = 0` does not mean "safe" either.** `300_prescription_rx` is at `T = 0.0000` and breaks, and
   so are `19_hanging_indent_txtpos`, `301_lab_report_panel`, `320_balance_sheet_statutory`,
   `363_warranty_card`, `bus-timetable-...`, `price-list-2col-...` and `script-devanagari-heavy-08`.
   There are 172 one-sheet documents at `T = 0` and the delta model in §5 predicts 105 of them get
   *looser* and 59 tighter: `T` says nothing about which.
3. **It does not even isolate `eq-matrix-05` from its own structural twin.** `legal-lineno-table-04` is
   at `T = 0.6944`, `Z_all = 0.4912`, `H = 0.5439` against eq's 0.6908 / 0.4535 / 0.4942 - the same
   document shape by every statistic in this finding. Any threshold that admits one admits the other.
4. **The loosest end is worse, not better**: at `T > 0` the set is 52 documents (21% of the corpus),
   and `Z_top` fires on 79 documents at both ends of its band, i.e. 32% of the corpus.

The only threshold that fires on `eq-matrix-05` and nothing else would have to be fitted to
`eq-matrix-05`'s own measured value, which is the one thing `tools/p2w-bench/OWNERSHIP.md` §5 forbids
outright ("Do not write a rule for one specific document"). And even that is not achievable here: the
nine documents listed above sit above eq's value, so the minimum is 10, not 1.

---

## 7. Why the delta numbers in §5 must not be used as a scope either

The delta model in §5 gets three of the four documents with a known direction right -
`eq-matrix-05` -259 pt (measured: 2 -> 1), `300_prescription_rx` +24 pt (measured: 1 -> 2),
`041122-Account_Opening_Form` +3214 pt (measured: 12 -> 13) - and it gets
`Prakashan_Print_Fidelity_Handbook` **wrong**: it predicts -319 pt, i.e. tighter, and the recorded
measurement is 13 -> 19 sheets on the engine the note was written on (11 pages on the engine in the
tree, still one page over). One counter-example is enough: the quantity that decides a page count is
not the sum of the per-paragraph advance changes. A table row that moves 20 pt can cross a page
boundary and cost a whole sheet, which is exactly what a ±20 pt spacer does in `eq-matrix-05`
(+20.05 pt on paragraph 21) and what the +31.75 pt spacers do in `Prakashan`.

That is the structural reason the whole exercise is hard: **no purely structural property can be
trusted to scope this construct, because the outcome is a page break, and a page break is decided by
where a table or a box lands, not by a ratio over the body.** A property can be found that separates
these two documents - the line-rule regime does, cleanly (`0 of 25` top-level paragraphs on `auto`
against `13 of 16`) - but "separates the two documents" and "is a safe scope" are different claims,
and only a Google render of the fired set can settle the second.

---

## 8. Verdict

1. **`eq-matrix-05` against the proposed test**: `T = 0.6908` (717 of 1038 body characters inside
   `wps:txbx`), `Z_top = 0.2000` (5 of 25 top-level paragraphs with no flowed text), `Z_top_empty =
   0.0800` (2 of 25 with no text at all), `Z_all = 0.4535` (78 of 172 paragraphs), `H = 0.4942`
   (85 of 172 hairline `exact`). Its body is **not** mostly spacers: 20 of its 25 top-level paragraphs
   carry real flowed text, and the three pure shape-carrier paragraphs are not where the construct
   pays - they are unchanged by it (delta 0.00 pt each).
2. **`300_prescription_rx` against the same test**: `T = 0.0000`, `Z_top = 0.1875`, `Z_top_empty =
   0.1875`, `Z_all = 0.1071`, `H = 0.0714`. It is *more* spacer-like than `eq-matrix-05` on the literal
   "zero text runs" reading (3/16 against 2/25) and on the no-flowed-text reading by one paragraph.
3. **A separating threshold exists and is not a scope.** On `T` the band is (0.0000, 0.6908]; the
   tightest threshold in it fires on **10 of 244** documents, and one of the ten is
   `Prakashan_Print_Fidelity_Handbook`. On `Z_all` the minimum is 26, on `H` 65, on `Z_top` 79, and on
   `Z_top_empty` - whose ordering is inverted, so the test must run backwards - 125.
4. **The property is the wrong one.** The construct's effect is decided by
   `w:line - 1.15*size*20` per paragraph, i.e. by the line rule and the flowed text's size relative to
   10.43 pt - not by whether paragraphs are empty or where the text lives. `eq-matrix-05` is 100%
   `exact` hairline and gets -259 pt; `300_prescription_rx` is 81% `auto` already and gets +24 pt; and
   inside `eq-matrix-05` the two spacer paragraphs are the only two the construct makes worse.
5. **Nothing was changed.** No engine edit, no flag landed, no commit, no push, no PR, no deletion.

**What would settle it**, and is not done here: render the 10-document minimum set (and, if a looser
threshold is preferred, the 52-document `T > 0` set) in Google with `-Dp2w.lineRule=auto` and compare
against the same 10/52 with the default build. That needs an upload path for local `.docx` bytes, which
this run does not have (see §0). It is one measurement, it is the only one that counts, and until it
exists the answer to "can this be scoped?" is no.

---

## 9. How to reproduce

    git clone https://github.com/kavopdf/app /scratch/work/CS
    cd /scratch/work/CS
    bash tools/p2w-bench/jdk-fetch.sh                    # JDK 17 to /scratch/work/.p2w-jdk/jdk
    bash tools/p2w-bench/corpus-fetch.sh                 # "corpus: 244 PDFs, 244 scored, 0 missing"
    bash tools/p2w-bench/build-engine.sh                 # "engine built - ConvertAll ready"
    python3 tools/p2w-bench/corpus-convert.py --ensure -j 6   # "244 converted in 1.7 min"

    python3 /scratch/work/probe/analyse2.py   # -> /scratch/work/probe/metrics2.csv
    python3 /scratch/work/probe/delta.py      # -> /scratch/work/probe/delta.csv
    python3 /scratch/work/probe/join.py       # -> /scratch/work/probe/joined.csv (adds src pages,
                                              #    top-level lineRule=auto share)

Note: `corpus-convert.py` is Python (`#!/usr/bin/env python3`), so it is run with `python3`, not
`bash` as the setup block says - under `bash` it prints `line 40: import: command not found` and then
a syntax error, and converts nothing.

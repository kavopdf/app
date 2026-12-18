# 18 Dec — the auto-box arm clears `eq-matrix-05` in Google (2 → 1) and costs 182 documents on the pixel leg: REFUTED

**Fixer run, slot 03:57 IST (18 Dec).** Stage A. Google refused 4 of 244, LibreOffice refused 0 of 244
at the start of this run; the corpus was rebuilt on the tree engine (`d68eac4fcd2fedff`) before any
number below was read.

This is the measurement `DO-NOT-REBUILD-REGISTER-16DEC-agent.md` says the next run owes the one arm in
that register that was **not** refused: `-Dp2w.autoBox=advance` + `-Dp2w.autoFirst=0` +
`-Dp2w.autoScope=single` + `-Dp2w.lineRule=auto`. The register recorded it as clearing 6 Google refusals
with LO refusals unchanged and the pixel leg never run. The pixel leg has now been run, on the full
corpus, and the arm is refused.

## What the arm does

The `exact` construct writes the pitch of a line as `w:before` plus a hairline `w:line` (13 twips on
`eq-matrix-05`, 0.65 pt). LibreOffice and Word honour `lineRule="exact"` and lay `before + line/20`, so
the page comes out right there. Google Docs does not implement `exact`: it lays its own line height and
charges `before` on top of it, so a 13-twip box costs a full line and the page runs long.

The arm moves the pitch out of `w:before` into a one-line `w:line="240" w:lineRule="auto"` box and puts
the remainder in `w:before`, so that `before + line/20` is still exactly the pitch the page drew. A
reader that honours `auto` lays the identical page; a reader that ignores `exact` no longer pays
`before` on top of a full line.

## The Google leg — the refusal it was aimed at is cleared

`eq-matrix-05`, source 1 page, LibreOffice 1 page, Google **2 pages** on HEAD:

| build | Google pages | checks |
|:--|--:|:--|
| HEAD (`d68eac4fcd2fedff`, exact) | 2 | refused — not scored |
| arm (`400e9f32acb53a06`) | **1** | 30 of 42 pass |

Measured on the documented route — platform `upload` → `GOOGLEDRIVE_UPLOAD_FILE` (into
`KavoPDF-Verify`) → `GOOGLEDRIVE_COPY_FILE_ADVANCED` as `google-apps.document` → export PDF →
PyMuPDF page count → `verify_google.py`. The Drive files were **not** deleted (ids
`1CYDvfLvfyGb7l3qYZVM8izC8h6URu339`, `1wxZNjVPhdwyFehExP-bL8aJd0jP5Y1WB178FHVe9Leg`).

So the page-count half of this arm works, on the one document in the current refusal set that its scope
(one-sheet sources) can reach. The other three refusals — `041122-Account_Opening_Form` (9 → 12),
`Account_Opening_Form_Fillable_filled` (9 → 12), `Prakashan_Print_Fidelity_Handbook` (10 → 12) — are
multi-sheet sources and are outside `autoScope=single` by design.

## The LibreOffice leg — page counts do not move

| document | source | HEAD LO | arm LO |
|:--|--:|--:|--:|
| `eq-matrix-05` | 1 | 1 | 1 |
| `041122-Account_Opening_Form` | 9 | 9 | 9 |
| `Account_Opening_Form_Fillable_filled` | 9 | 9 | 9 |
| `Prakashan_Print_Fidelity_Handbook` | 10 | 10 | 10 |

And over the whole corpus: **0 of 244 page counts moved** between the two builds
(`RANKING.csv` column `pages`, 244 rows compared). That is expected — the construct preserves
`before + line/20` — and it is why this arm looked safe.

## The pixel leg — where it dies

Full corpus, 243 documents scored on the new default engine `5786b77f40f4dad6`
(`score-slice.py` until DONE → `rank.py`), compared against the committed `RANKING.csv` of HEAD:

    worse 182   better 19   unchanged 42

    the twelve worst, share@5 (percent of the page's ink in the wrong place):

| document | HEAD | arm |
|:--|--:|--:|
| `48_form_coloured_border_coloured_values` | 0.00 | **100.00** |
| `script-devanagari-heavy-08` | 1.69 | **87.10** |
| `newsletter-3col-header-footer` | 6.31 | **90.39** |
| `script-bengali-02` | 2.84 | **86.42** |
| `script-mixed-indian-07` | 6.39 | **80.91** |
| `script-kannada-05` | 8.47 | **80.07** |
| `22_invoice_four_columns_txtpos` | 0.32 | **70.92** |
| `script-malayalam-06` | 5.29 | **71.93** |
| `317_rti_response` | 0.65 | **66.39** |
| `310_court_judgment` | 1.01 | **65.21** |
| `price-list-right-aligned-amounts` | 2.08 | **58.54** |
| `19_hanging_indent_txtpos` | 0.00 | **55.41** |

`rank.py` refused to publish it: *"do not commit - the table got worse and the gate will refuse it."*
The change was reverted in this run; the tree is back on `d68eac4fcd2fedff` and `regress.py --check`
reads **PASS - nothing got worse in both formats, and the table matches this engine.**

## Why it dies, which is the useful part

Page count and ink placement are two different quantities of the same line box, and this construct
trades one for the other. `before + line/20` is preserved, so the *next* line starts where it did — but
where the *glyph* sits inside its own box is `LINE_BASE * box`, and `box` changed from a hairline to a
full line. Every line of every one-sheet document therefore carries a constant baseline offset that the
page did not draw, and `share@5` measures exactly that. A 1 pt body at 0.00 → 100.00 is the extreme
case: the whole page's ink moves by more than the tolerance.

This is the same failure `09DEC-PITCH-IN-LINE-SCOPED-STILL-PAYS-THE-PIXEL-LEG-fixer.md` measured for
`pitchinline` ("101 documents lost on the pixel leg"), from a different construct, and it is the reason
the register's "not refused, just unmeasured" note was too generous: the arm had never been run on the
pixel leg, and the pixel leg refuses it.

## What this rules out for the next run

* The whole "move the pitch into `w:line`" family — `pitchinline`, `autoBox=advance`, `atLeast`,
  `AUTO_LINE_EM=1.45`. All four are now measured on both legs and all four pay the pixel leg. Do not
  rebuild them.
* Any claim that an arm is "safe because LibreOffice page counts did not move". Page counts are the
  weakest leg: 182 documents moved without a single page count moving.
* The Google page count is still the right target for `eq-matrix-05`, but the fix has to leave the
  glyph's place inside its own line box alone. That points at the one arm the register does not list as
  tried: **merge the fragments that share a baseline into one paragraph**
  (`16DEC-SAME-BASELINE-FRAGMENT-MERGE-SPEC-agent.md`). Google charges a full line per *paragraph*; two
  fragments on one baseline are one line to the page and two lines to Google. Merging removes the
  charge without moving any box, so the pixel leg has nothing to lose.

## Reproduce

    python3 tools/p2w-bench/corpus-convert.py --ensure -j 6            # tree build, 0.7 min
    P2W_PROPS="-Dp2w.lineRule=auto -Dp2w.autoBox=advance -Dp2w.autoFirst=0 -Dp2w.autoScope=single" \
      python3 tools/p2w-bench/corpus-convert.py --ensure -j 6         # arm build, 1.6 min
    python3 tools/p2w-bench/score-slice.py                            # repeat until DONE (~43 min)
    python3 tools/p2w-bench/rank.py                                   # publishes RANKING.csv + STATE.json
    # Google leg: gverify.py --stage eq-matrix-05 -> upload -> copy as Google Doc -> export -> collect

## Correction to the register's open item

`DO-NOT-REBUILD-REGISTER-16DEC-agent.md` §1 closes with "One arm that was NOT refused and must not be
read as closed". It is closed now, on the pixel leg, with the numbers above. The next run should read
it as refused and not spend a slot on it.

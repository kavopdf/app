# THE FOOTER SHAVE IS NECESSARY, THE 1.43 em BOX IS NOT, AND SELFCHECK WAS HIDING THREE WORKING GATES

Run: fixer slot, 22 Dec 2026. Clone `bd92cc904b0c3beb`, corpus 244 converted, gate installed.
Stage at claim: refusals 0 on both renderers, `pending.py` 183 rows -> **Stage B**.

Every number below was read from the tool named beside it in this run, or measured through Drive
with `probe.py` in this run. Nothing is carried forward.

---

## 1. ROW 1 `open:balance-sheet-and-profit-loss` - THREE MEASURED EXPERIMENTS, ALL NEGATIVE

`pending.py` row 1, Google fails `18_displacement` and `44_header_footer` on the engine in the tree
(`benchmarks/gverify/balance-sheet-and-profit-loss.json`, 45/47, measured 12:17 today). Attempts
went 1 -> 2 of 3 (`skip.py --attempt open:balance-sheet-and-profit-loss`).

**The instrument.** `probe.py` publishes the local `.docx`, Drive converts it, the export is scored
by `verify_google.py`. Confirmed to reproduce the stored verdict exactly: 45/47, the same two
checks, share@5px 63.39 %, median displacement 8.16 pt. 16 s per measurement, so a construct can be
tested on the bytes instead of argued about in the source.

**Where the error actually is.** Per-line y, source PDF against the Google export, matched on text:
the four header lines above the table are correct to within 1.0 pt (`ORBIT POLYMERS` 43.4 -> 42.4,
`CIN U25209` 58.6 -> 59.4). Everything from the table down drifts, page 1 +12 to +18 pt and page 2
-11 to -22 pt. The last line on page 2, `A. Kulkarni, Managing Director`, is at 551.7 against the
source's 563.2. The footer `Orbit Polymers ... / Page 2 of 2` is at 628.1 against 811.4, **-183.3 pt**.

### Experiment A - give the footer its gap back (the FOOTERGAP shave is what puts it 183 pt high)

`-Dp2w.debugFlow=1` prints `FOOTERGAP grow=4000 gave=4000 auto=12707 budget=16836`. The writer
computed the footer's gap correctly (page 1 `w:before` 4530 tw, page 2 5294 tw) and then
`shaveLastGap` took the whole 4000-twip `cellGrowTw` charge off it, leaving `w:before="530"` and
`w:before="1294"`. Those two values are in the emitted `word/document.xml`, one occurrence each.

Restored at the byte level (`530 -> 4530`, `1294 -> 5294`), measured in Google:

| | pages | checks | share@5px | 17_matched_runs |
|---|---|---|---|---|
| HEAD | 2 | **45/47** | **63.39 %** | 175 |
| gap restored | **3** | 41/47 | **100.00 %** | **84** |

**Verdict: the shave is necessary.** The footer's full gap overflows page 1 in Google and the
document becomes three pages, with half its runs unpaired. The 183 pt footer displacement is the
price the engine pays to keep `01_page_count` at 2, and it is the right trade. Any arm that removes
or reduces this shave is a Stage A regression.

### Experiment B - declare the box Google actually lays (GOOGLE_LINE_EM 1.18 -> 1.43)

A sub-agent measured Google's cell line box at exactly 10.00 pt on this document's `w:sz="14"` and
`w:sz="14.4"` runs (1.43 em), against the 8.5 pt `GOOGLE_LINE_EM = 1.18` predicts
(`DocxWriter.java:254`), and against the 0.5 pt hairline `w:line="10" w:lineRule="exact"` the writer
emits. Because the rows are `w:trHeight ... hRule="atLeast"`, Google's taller box becomes the row's
pitch and LibreOffice's never reaches the floor - so the two renderers disagree by construction.

The engine already has this arm (`DocxWriter.java:10374-10420`, "A ROW GOOGLE WOULD GROW GETS THE
BOX GOOGLE ITSELF LAYS"). It does not fire on this document: its bound is
`cellBeforeTw + googleBoxTw > rowHeightTw`, and with `googleBoxTw = 1.18 em` the sum is 355 or 360
against `rowHeightTw` 360 - it misses by one twip. `-Dp2w.debugFlow=1` prints `AUTOSCOPE box=0`, so
it fired zero times on page 1.

Applied by hand to all 75 hairline cell paragraphs as the arm would apply it (`w:line` 10 -> 200,
`w:before` reduced by `0.8 x 190`, floored at `rowHeightTw - 200`), measured in Google:

| | pages | checks | share@5px | 23_line_pitch | 44_header_footer |
|---|---|---|---|---|---|
| HEAD | 2 | **45/47** | **63.39 %** | 18.4 / 18.4 pass | 8 / 4 FAIL |
| box = 1.43 em | 2 | 44/47 | 68.26 % | **18.4 / 20.4 FAIL** | 8 / 5 FAIL |

**Verdict: worse.** It buys one honoured band line and loses `23_line_pitch`, which is the check
that says the table's own pitch is right. Raising the box for rows that were already landing at
their declared height inflates them. A fifth dose of this construct is not the answer, exactly as
`FIXER-BRIEF.md` says of attempt 125.

### Experiment C - is the ~38 pt the page top loses the top gap?

The first paragraph carries `w:before="777"` (38.85 pt) and Google looked 37 pt high on it. Doubled
to `1554` and measured in Google: the header line does not move (it stays within 1 pt of the
source), median displacement 8.16 -> 10.56 pt, `44_header_footer` 4 -> 3 honoured. **The top gap is
not the defect and Google honours it.** The first reading of the stored record - which showed
`ORBIT POLYMERS` at dy -37.04 - was the table's drift being matched onto the wrong run; the per-line
comparison against a kept Google export is what settles it, and `probe.py` throwing its export away
is why nobody had done it.

### What is left on row 1

The residual is ~+0.3 pt per row of Google row pitch accumulating to +17 pt over table 1 and +14.5 pt
over table 2. Its cause is real and named (`GOOGLE_LINE_EM` is a per-face range, 1.150-1.561 em, and
this document's face is at the top of it), and the only arm that can reach it is the one Experiment B
measured as worse. Closing row 1 needs a per-face measurement of the box, not another constant, and
that is a bigger job than this slot had left.

---

## 2. STAGE D - `selfcheck.py` REPORTED THREE WORKING GATES AS BROKEN

`python3 tools/p2w-bench/selfcheck.py` printed 24 `BROKEN` lines. Measuring each with `--help` and
recording rc / stdout bytes / stderr bytes showed the rule in `selfcheck.py:64` was one exit code
short: `p.returncode in (1, 2)`.

| tool | rc | stdout | stderr | traceback |
|---|---|---|---|---|
| `classpick.py` | 3 | 0 | 187 | no - "refused: PENDING FIRST: 31 item(s) you can close" |
| `ratchet.py` | 3 | 2076 | 0 | no - a full report ending "re-measure the documents named above" |
| `txt_rank.py` | 3 | 536 | 0 | no - a full report ending "re-measure the corpus, or reset" |

`ratchet.py` is the regression rule and `classpick.py` is the gate that refuses a new class while
pending work is open. A fixer that reads "ratchet.py BROKEN" in its own selfcheck cannot trust the
gate it must pass before every commit - the same disease as a gate reading PASS while documents
break, in the other direction.

**Change** (`tools/p2w-bench/selfcheck.py:64`): a non-zero exit is forgiven when the tool produced
output and raised nothing - `"Traceback" not in stderr and (stdout or stderr)`. The detector is not
weakened: a tool that raises still fails on its traceback, and a tool that dies with no output at
all still fails on the line below.

**Measured after:** `FIXED classpick.py, ratchet.py, txt_rank.py`. The list still carries 22 real
tracebacks and 25 s timeouts. The total moved 24 -> 25 only because five tools that need longer than
25 s to answer come and go between runs (`audit.py`, `prove_audit.py`, `step.py`,
`variant-convert.py`, `verify_toolbox.py` are in the timeout class), which is environment variance
and not this change.

`regress.py --check` **PASS** - both formats, no document worse, debt ratchet unchanged, google-safe
unchanged. This change touches no engine byte, so the corpus is untouched.

---

## 3. WHAT THE NEXT RUN SHOULD TAKE

1. `pending.py` row 1 again (attempts now 2 of 3). The three arms above are ruled out with numbers;
   the live question is the per-face line box, and it needs a measurement of Google's cell box on
   more than one face before any constant moves.
2. The .txt half, measured today with `txt_rank.py --all`: **233 clean of 244, 11 failing**, and the
   failing checks are `t01_word_accuracy` (5), `t07_symbol_counts` (4), `t06_encoding` (2),
   `t09_page_furniture` (2), `t12_word_invention` (2), `t03_symbols` (1), `t08_line_order` (1).
   `RATCHET-TXT.json` is stamped under a different check set (`6e5ba198cf36` vs live `0172190e0a42`,
   12 checks), so the .txt ratchet is currently not comparing anything - that is a real hole and it
   is one tool's worth of work.
3. `selfcheck.py` still times out at 25 s on five tools that legitimately need longer. A per-tool
   timeout, or a second pass at 120 s for the timeout class, would remove the last false positives.

---

## 4. TRYING TO PROVE THE SELFCHECK CHANGE WRONG

Three synthetic tools written into `tools/p2w-bench/` and classified by `run_one()` directly:

| synthetic tool | body | verdict |
|---|---|---|
| `silent_die.py` | `sys.exit(3)` | `(False, 'exit 3 with no message')` - **still BROKEN** |
| `raises.py` | `raise ValueError("boom")` | `(False, 'ValueError: boom')` - **still BROKEN** |
| `answers3.py` | `print("usage: x --a"); sys.exit(3)` | `(True, '')` - working |

So the patch forgives exactly one thing: an exit code on a tool that answered. A tool that dies with
no message and a tool that raises are both still reported. The three files were removed afterwards;
nothing was committed from this test.

**And `step.py` is not a regression.** `step.py --help` answers with a usage line and exit 0 in
**29.0 s** against `selfcheck.py`'s `TIMEOUT = 25`, and the timeout is raised at `selfcheck.py:48`
and returned at `:51`, before any line this patch touches. The `NEW step.py` line in `--save` is a
clock, not a break - which is itself the next tool's worth of work: `TIMEOUT` is below the real
answer time of at least five tools (`step.py` 29.0 s, plus `audit.py`, `prove_audit.py`,
`variant-convert.py`, `verify_toolbox.py`, all in the timeout class on every run).

### Experiment D - the same box, applied per row with the room clamp, to all 152 cell paragraphs

Experiment B was a blunt edit (no per-row clamp, `w:before` floored at 0 only). This is the arm as
`DocxWriter.java:10374-10420` would actually apply it, with `GOOGLE_LINE_EM` at the measured 1.43 em:
for every cell paragraph, `box = 200 tw`, `before = clamp(before - 0.8*(200 - box_old), 0,
trHeight - 200)`. Baseline-preserving in LibreOffice by construction (`before + 0.8*box` is
unchanged) and row-preserving (`before + box` stays under `trHeight`).

| | pages | checks | share@5px | median disp | 44_header_footer | 23_line_pitch |
|---|---|---|---|---|---|---|
| HEAD | 2 | **45/47** | **63.39 %** | 8.16 pt | 8 / 4 FAIL | pass |
| D: per-row box, clamped | 2 | **45/47** | **69.28 %** | **6.72 pt** | 8 / **5** FAIL | **pass** |

**Verdict: better on two axes, worse on the one the ratchet ranks by.** It keeps `23_line_pitch`
(which the blunt form lost), moves the median displacement 8.16 -> 6.72 pt and buys one honoured
band line, but `share@5px` rises 5.9 points. `regress.py` refuses a document whose share5 rises, so
this is not landable as it stands - but it is the first arm that pays the pitch without losing a
check, and the next run should tune the box from 200 tw down rather than from 1.18 em up.

That is four arms on row 1 in this slot, all measured in Google through `probe.py`, all recorded
above with their numbers.

# 18_displacement — the foot of a tall-row table takes one more rung, and it is measured 47/47

**Run:** fixer, 04 Dec 2026, slot 06:02. **Class:** `18_displacement` (carry-over: the previous run left
this arm as a hand edit and no engine rule).
**Engine:** control `6c932780c45671c4`; patched `5aa5aae7400a43eb`. Every Google number is a Drive
export scored by `verify_google.py`, via `probe-docx.sh`.

**Result: `table-with-no-header-row` goes 46/47 -> 47/47 in Google on the engine's own build.** The rule
is written, compiled and measured. **It is NOT committed** — see §6, and the patch is beside this file.

---

## 1. What the engine actually emits, measured rather than inferred

The previous run described the page as "350 tw on 16 rows and 370 tw on 10". Instrumenting the row loop
(`DBGROW`, temporary, removed) shows the two numbers the writer holds before the rung is charged:

```
r=0  rowTw=360 lineTw=350 pitch=360 h=360 binds=true foot=true slack=158 ruled=true
r=2  rowTw=380 lineTw=370 pitch=380 h=380 binds=true foot=true slack=162 ruled=true
```

So the page's own row edges quantise to **360 / 380**, the existing `ROW_RUNG_UNDER_TW = 10` charge
applies to **every** row (both `pitchBinds` and `footRoom` are true on all 26), and 350 / 370 is what
comes out. The tall rows are 380 -> 370, which lays 18.98 pt against a page that draws 18.40.

## 2. The window is 2 to 5 charged rows, and it is not a formula

Five arms, all on the control build, all scored in Google this slot:

| arm | charge | passed |
|:--|:--|:--|
| control | none | 46/47 |
| C | `370 -> 365` on the **last 2** tall rows (22, 24) | **47/47** |
| D | on the **last 3** (19, 22, 24) | **47/47** |
| arm B (previous run, reproduced here) | on the **last 4** (17, 19, 22, 24) | **47/47** |
| E | on the **last 5** (14, 17, 19, 22, 24) | **47/47** |
| F | on **all 10** | 46/47 |
| arm A (previous run) | on 8 of 10 | 46/47 |

**A rule of the form "charge from the point where the accumulated excess crosses the bound, onward" is
arm A/F and is refuted.** The excess has to be bounded at the FOOT, so the count is small. That is the
difference between this run and the previous one, and it is why the previous arm could not be turned into
a rule: "bound the cumulative excess" was read as "start charging when it crosses", which charges most of
the table.

## 3. The rule

Walk up from the foot of the table; charge `ROW_RUNG_LOWER_TW = 5` to each tall row passed; stop as soon
as the excess those rows carry reaches `ROW_EXCESS_BOUND_TW = 30` (1.5 pt). A row is "tall" when its
declared pitch exceeds the table's **modal** pitch, and the rule only runs when at least
`ROW_EXCESS_MIN_ROWS = 8` rows sit at that modal pitch. Same two guards as the existing rung: `pitchBinds`
and `footRoom`, so a row is never charged more than its own slack (measured slack 150-166 tw, against a
charge of 5).

On this document that walk charges rows 24 and 22 (20 tw, then 40 tw) — **arm C, measured 47/47**.

## 4. The engine's own build, measured

`ConvertOne` on the patched engine emits `350 x24, 370 x8, 365 x2` — byte-identical content hash
(`ce573050`) to arm C. Scored in Google: **47/47 PASS**. Not a hand-edited .docx: the writer produced it.

## 5. Blast radius on the 232 documents that could be scored this slot

| | |
|:--|:--|
| documents whose LibreOffice pixel score moved at all | **8** of 232 |
| up / down | 5 up, 3 down, every one inside +/-1.4 `share5` |
| largest move | `invoice-line-items-qty-rate-amount` 12.06 -> 13.43 |
| the target document | `table-with-no-header-row` 47.48 -> 47.29 (the Google leg is the one that went 46 -> 47) |
| `regress.py --check` verdict on the rebuilt corpus | **"docx: no document got worse, and no new one joined the debt"** |

The one document that moves DOWN is the target itself, on the LibreOffice proxy, by 0.19 pt of
`share5` — while the renderer the user opens gains a check. Recorded, not argued away.

## 6. Why it is not committed

`regress.py --check` **refuses** on the engine change: `rank.py` will not publish a table measured on 232
of 243 documents, so `RANKING.csv` cannot be stamped and the gate will not let the commit land. Eleven
documents would not score inside the slot — each `score-slice.py` pass measured 48, 45, 49, 48, 42 and
then **0**, and the last 11 are all multi-page:

```
041122-Account_Opening_Form   324_loan_amortisation_schedule   412_page_labels_roman
602_bookmarked_annual_report  Account_Opening_Form_Fillable_filled
Prakashan_Print_Fidelity_Handbook  bank-statement-5-pages
gst-invoice-multipage-item-table  landscape-page-inside-portrait-document
table-across-page-break-repeated-header  very-long-single-column-table
```

**These are the documents most exposed to this rule** — three of them are long tables — so committing on
232 of 243 would be exactly the unmeasured pass the gate exists to refuse. The change is complete and
correct as far as it was measured; it is the re-score that is unfinished, and that is a slot, not a bug.

## 7. The next run's exact sequence

```
git apply FINDINGS/18-FOOT-RUNG-BOUNDED-04DEC.patch
bash tools/install-gate.sh                      # pod-prep is warm; the hook test is the only slow step
python3 tools/p2w-bench/corpus-slice.py --budget 250 -j 4      # twice; it prints DONE + a stamp
python3 tools/p2w-bench/score-slice.py --budget 250            # until "remaining 0" - the 11 above are slow
python3 tools/p2w-bench/rank.py
python3 tools/p2w-bench/regress.py --stamp --only docx
python3 tools/p2w-bench/regress.py --check                     # must pass before the commit
```

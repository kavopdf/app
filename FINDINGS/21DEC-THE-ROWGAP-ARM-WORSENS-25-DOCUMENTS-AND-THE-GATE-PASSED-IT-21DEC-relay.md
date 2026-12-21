# THE ROWGAP ARM IS NOT NEUTRAL ON LIBREOFFICE AT CORPUS SCALE, AND THE GATE THAT SHOULD HAVE SAID SO PASSED IT

21 Dec 2026, relay run. Stage B. Both refusal counts read 0, so the work was the pending list; the
first thing the list's own analysis pointed at was `18_displacement` (217 of 244 documents fail it,
47 fail *only* it) and the one live lead in the tree for it — `tools/p2w-bench/rowgap.py`, committed
dormant behind `P2W_ROWGAP=1`.

Two numbers, both measured this run, both of which change what the next run should do.

---

## 1. The arm's neutrality claim does not hold at corpus scale

`rowgap.py`'s own docstring says:

> LibreOffice is neutral at trim 0 on every panel document.

That was measured on a **14-document panel**, and 4 of those 14 were reached at all. The arm is not
scoped to a panel: applied to the whole corpus it moves **61 of 244** documents' `word/document.xml`.

Measured this run — same engine (`bd92cc904b0c3beb`), same pod, same source, the ONLY difference
being `P2W_ROWGAP` unset versus `=1` — one `measure1.py` run per document per arm, 122 runs, 61
documents:

    identical   28
    BETTER       8
    WORSE       25

The worse ones are not marginal:

| document | share5 off -> on | max off -> on |
|---|---|---|
| `41_coloured_headings_white_bg` | 19.72 -> **48.33** | 6.24 -> 10.08 |
| `50_invoice_coloured_total_row` | 0.10 -> **7.68** | 3.36 -> **119.52** |
| `79_inr_indian_digit_grouping_table` | 2.12 -> **13.31** | 9.12 -> 10.08 |
| `383_api_docs_page` | 0.30 -> **5.96** | 19.68 -> 19.68 |
| `10_stamp_as_image` | 15.76 -> **23.97** | 4.80 -> 5.76 |
| `365_recipe_card` | 14.75 -> **19.58** | 6.24 -> 6.72 |
| `59_landscape_mixed_portrait` | 14.67 -> **20.95** | 4.80 -> 6.24 |
| `33_sans_nondefault_body` | 41.24 -> **45.09** | 36.00 -> 36.00 |
| `56_table_indented_from_margin` | 12.08 -> **17.73** | 6.72 -> 7.68 |
| `68_journal_wide_table_spanning` | 16.37 -> **18.47** | 11.52 -> 12.96 |
| `74_balance_sheet_indented_subitems` | 0.23 -> **3.94** | 4.80 -> 4.80 |
| `314_tender_rfp_boq` | 2.38 -> **3.77** | 4.80 -> 7.68 |
| `326_itr_computation` | 4.37 -> **5.70** | 16.80 -> 17.28 |

(25 rows in total; the rest are in `ATTEMPTS.json`, attempt 34 of `18_displacement`.)

The eight that improve are real, and the best is large — `bus-timetable-station-left-times-right`
9.00 -> 0.59, `390_wide_data_appendix` 4.84 -> 1.19, `35_four_typefaces_one_page` 9.53 -> 5.76.
That is why the arm looked good on a panel: the panel happened to hold the good half.

**Under OWNERSHIP §4d this cannot land**, and it is reverted. `rowgap.py` is back at HEAD
(`enabled()` returns `"0"`). No document's bytes are changed by this run.

**What this closes, and what it does not.** It closes the sentence "the only thing between it and a
landing is the full-corpus measurement" — that measurement now exists and the answer is no. It does
NOT close `18_displacement`: 47 documents still fail only that check and the class is now at 34
attempts. The next route has to be one that does not move a table's gap, because moving the gap
moves the 25 above.

---

## 2. `regress.py --check` returned PASS on that same tree

This is the more serious of the two findings, and it is independent of the arm.

With `enabled()` flipped to `"1"` — the change above, in the tree — the pre-commit gate printed:

```
  docx: no document got worse, and no new one joined the debt
  ...
  google-safe : no construct Google ignores has spread
  PASS - nothing got worse in both formats, and the table matches this engine.
```

and **named not one of the 25 documents** the measurement above proves got worse. Checked by grep
against the gate's own output:

    41_coloured_headings_white_bg        NOT NAMED
    50_invoice_coloured_total_row        NOT NAMED
    79_inr_indian_digit_grouping_table   NOT NAMED
    383_api_docs_page                    NOT NAMED

It emitted 8 `NO BASELINE` lines — the 8 documents whose HEAD verdict sits on engine
`52aee07e3fb0f26f` — and those are a different 8 from the 61 the change moves.

**The mechanism.** `regress.py --check` compares `benchmarks/gverify-lo/` and `benchmarks/gverify/`
(the stored verdicts) against HEAD's copy of the same stores. It does not re-measure the tree. So a
change that has not been written into the stores compares the store against itself, and the correct
answer to that question — "did the store get worse" — is no. The gate is not lying; it is answering
a narrower question than the one it prints a verdict for.

The file already records this exact failure at the Google leg (the comment beginning "A GOOGLE LEG
THAT CANNOT SEE THE CHANGE MUST SAY SO, NOT PASS", measured 30 Nov: PASS while 30 new failing
check-instances arrived). That guard was added for Google. **There is no equivalent guard for the
LibreOffice/docx leg**, and that is the hole: 25 documents worse, PASS, and the sentence "the table
matches this engine" printed over a table that had not seen the change.

**Why this matters more than the arm.** OWNERSHIP §4d makes "no document gets worse, full corpus,
never a sample" the hard rule the whole pipeline rests on, and `regress.py --check` is the check
that is supposed to enforce it. A run that flips this default, runs `--check`, sees PASS and commits
lands 25 regressions with the gate's blessing — which is precisely the shape of
`f8e22bf28` (19 Dec, seven documents joined the debt and four deepened, gate PASS).

**The narrow fix, not applied this run.** The docx leg should refuse, not pass, when a document's
current `word/document.xml` hash differs from the hash its stored verdict was taken on *and* no
verdict exists for the current bytes. It already computes both quantities — that is what produces
the `NO BASELINE` line for 8 documents — so the change is to count those lines over the documents
whose bytes actually moved and refuse when the count is non-zero, instead of exempting each one
individually as "the first true one, not a regression". I have not made that change in this run: it
touches the commit gate, it needs its own before/after on the full corpus, and a gate changed at the
end of a run that is about to commit records is how a gate stops being trusted.

---

## What a run reading this should do next

1. Do **not** rebuild the rowgap arm, and do not re-run its panel measurement. The corpus-scale
   answer is in this file and in `ATTEMPTS.json` attempt 34.
2. Do **not** flip `enabled()` and trust `regress.py --check` to refuse it. It will not.
3. Fix the docx-leg gate hole in §2 first, with its own measurement, before landing any engine
   change whose verdicts are not already in the stores. Every engine attempt this pipeline makes
   depends on that gate being able to see it.
4. `18_displacement` needs a route that does not move a table's start gap.

---

## Numbers, and where each came from

| number | tool |
|---|---|
| 61 of 244 documents moved | `rowgap.apply()` over the built cache, `word/document.xml` sha256 before/after |
| 8 better / 28 identical / 25 worse | `measure1.py`, 122 runs, flag off vs flag on, same build |
| 244 PDFs, 244 docx | `corpus-fetch.sh`, `corpus-convert.py --status` |
| engine `bd92cc904b0c3beb` | `corpus-convert.py --status` stamp |
| PASS, 8 `NO BASELINE`, 25 not named | `regress.py --check`, output grepped per document |
| Google 21 of 244, LibreOffice 70 of 244 | `gverify.py --matrix` |
| refusals 0 of 27 Google, 0 of 244 LO | `gverify.py --report` |

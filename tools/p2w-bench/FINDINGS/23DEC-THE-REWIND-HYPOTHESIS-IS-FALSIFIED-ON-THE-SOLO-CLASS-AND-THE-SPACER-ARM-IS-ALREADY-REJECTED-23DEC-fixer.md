# THE REWIND HYPOTHESIS IS FALSIFIED ON THE SOLO `18_displacement` CLASS, AND THE SPACER ARM IT LEADS TO IS ALREADY REJECTED

23 Dec 2026, fixer run. Engine `64b0ff96fafdab9b`, corpus 244/244 built on this pod.

Stage at the start of the run, read from the tools and not from any note:

    gverify.py --report   google 0 of 237 refused, libreoffice 0 of 244 refused
    pending.py            170 rows open
    classpick.py          exit 3, "PENDING FIRST"

Refusals are zero on both renderers, so this is **Stage B**: the pending list is the work.

---

## 1. Why this class, and the instruction it carried

`pending.py` lists 170 rows. Grouped by failing check, one dominates:

    18_displacement            130 of 170 rows
    23_line_pitch               47
    17_matched_runs             41
    04_chars_missing            38
    59_shape_anchor             33

40 of those rows fail `18_displacement` and **nothing else**, and `docpick.py --next` ranks it first:

    NEXT: close 18_displacement
      151 document(s) fail it, and 29 fail NOTHING ELSE - so this one check takes the clean count from 8 to 37.

`FIXER-BRIEF.md:2151` states the standing instruction for it in as many words:

> **Before writing another patch for 18_displacement, run one document with the census on and read `rewindWho`.**
> That names the writer to fix.

So that is what this run did first.

---

## 2. The census was run, and it names no writer — on any of seven documents

`-Dp2w.census=<file> -Dp2w.debugFlow=1`, engine built by `tools/p2w-bench/build-engine.sh`, run as
`java -cp out:libs/... ConvertAll <dir> <out>` from `tools/engine-verify`. Engine 64b0ff96fafdab9b.

On `report-2col-table-spanning-both-columns` and six more of the solo list
(`374_org_chart`, `402_calendar_month_grid`, `325_demat_holdings_statement`,
`marksheet-university-consolidated`, `two-tables-stacked-with-no-gap`, `313_power_of_attorney`),
**every page of every one of the seven** reports:

    rewind=0    rewindWorst=0.00    rewindWho=(empty)

and `debugFlow` reports `overTw` **negative** on every page — e.g. the proof document
`flowTw=16228 budgetTw=16836 overTw=-608`, and the six others `-4316, -1490, -1556, -856, -267, -371`.

**The flow never moves up the page and no page overruns its budget.** `rewindWho` is empty because
`cenSetY` (`DocxWriter.java:6872`) never fired. There is no writer to name, so the construct the brief
points at cannot be the mechanism of this class. That is the answer the brief asked for, and it is a
negative.

This does not say the census is useless — it says something sharper, and `DocxWriter.java:6872-6879`
is the reason: `cenSetY` and `overTw` are both computed in **the engine's own arithmetic**. A
construct whose error exists only in the reader's layout is invisible to both, by construction. The
census can exclude an engine-side upward move; it cannot see a reader-side placement error.

---

## 3. What the check actually measures (verified in code, not inferred)

`tools/p2w-bench/verify_google.py:6366`:

    def _tol(size):
        return min(max(0.35 * size, 1.5), 4.5)

    TAIL_FACTOR = 2.0                                   # :6372
    n_out = sum(1 for d, sz in ds if abs(d) > _tol(sz)) # :6401
    _budget = max(2, -(-len(ds) * 5 // 100))            # :6405
    _fails = (n_out > _budget or n_out == len(ds) or worst_here > TAIL_FACTOR)  # :6406

`ds = (g["roy"] - r["roy"], r["size"])` — the difference of the two baselines, **absolute**. There is
no registration step: the check never subtracts a page or document median before convicting. The
contrast is in the same file — checks 29 and 30 *do* subtract a per-page median, with a comment
saying so; 18 does not, deliberately.

So the class is: **more than 5 % of a page's runs off by more than clamp(0.35 x size, 1.5, 4.5) pt, or
any one run off by more than twice that.** On the proof document's stored verdict it is 46 of 47
checks passing and only this one failing — a small tail, not a moved page.

**A reporting trap worth recording:** `med_dy` in the store is an instrument only. Moving it does not
move the verdict, and a run that steers by it can "improve" 97 documents and finish with fewer clean
ones. Section 4 is exactly that happening.

---

## 4. The patch the evidence leads to was already measured on 20 Dec, and it loses

The engine carries a measured constant at `DocxWriter.java:160`:

    private static final float SPACER_SPEND_FRAC = 0.70f;

`DocxWriter.java:9200-9221` splits every pre-table gap into `w:before = 0.70 x want` (which Google
honours 1:1) and the remainder in `w:line` with `lineRule="exact"` (which Google does not honour as
asked). Raising it to `1.00` is the obvious move, and it is safe by construction — the file says so
itself at `:9213-9221`: *"`before + line` still equals spacerTw to the twip, so a reader that honours
both (Word, LibreOffice) lays the identical page and cannot regress; only what Google draws changes,
and it can only grow."*

**It has already been measured, per document, on 131 documents, and it is a net loss.**

`tools/p2w-bench/FINDINGS/SPACER-SPEND-100-PER-DOCUMENT-20DEC-fixer.csv`, read this run:

    documents measured          131
    arm better (delta > 0)        3   404_sudoku_grid, gst-invoice-multipage-item-table,
                                      payslip-label-left-amount-right   (each +1 check)
    arm worse  (delta < 0)        7   041122-Account_Opening_Form, 373_leave_application_form,
                                      390_wide_data_appendix, Account_Opening_Form_Fillable_filled,
                                      eway-bill, script-devanagari-heavy-08, script-tamil-01  (each -1)
    unchanged                   121

And the trap in the same file: **`med_dy` falls on 97 of the 131 documents** (median 15.80 -> 14.10).
The instrument improves and the product gets worse. That is the whole argument against steering this
class by `med_dy`.

**Do not rebuild this arm.** It is measured, it is a net loss, and the loss is on the documents that
matter — `script-devanagari-heavy-08` and `script-tamil-01` are already carrying `23_line_pitch`.

---

## 5. What this run changes, and what it does not

Changed and committed: `tools/p2w-bench/18disp_rank1.py` — it raised `KeyError: 'displacement'` on
every invocation because `store` was a hard subscript on a key `gverify.collect()` writes only when
the check carried a detail (`gverify.py:847`), and measured today `0 of 244` records carry it as a
top-level dict. `store` is read nowhere below; the read is now tolerant and the tool starts. It is the
only instrument that fits this class, so it could not run at all before this commit.

Not changed: **the engine.** No engine patch landed, and this run will not pretend otherwise. The one
candidate the evidence produced is already measured as a net loss (section 4), and the standing
hypothesis is falsified (section 2). A patch that cannot be committed is a finding, and this is it.

## 6. What the next run should do, in order

1. **Stop sending runs at the rewind construct for this class.** `rewindWho` is empty on 7 of 7 solo
   documents. The brief line at `:2151` should carry this measurement beside it.
2. **Get the real per-page `n_out / budget / worst_over_tolerance` for the solo documents.** The check
   already computes `page_report` (`verify_google.py:6393`) and `gverify.collect()` does not store it —
   that is the missing number that separates a near miss (`n_out 6 / budget 5`) from a moved page. It
   is a report-only addition to the store, no verdict changes.
3. **Then measure, in Google, on one solo document** — not `report-2col-table-spanning-both-columns`,
   which `pending.py` row 189 already closes as a `regression-proxy` whose `share5` rise is a
   LibreOffice artefact and whose Google verdict did not move (46/47 before and after).
4. **`docpick.py --next` should not name a `regression-proxy` row as the proof document.** It named one
   this run. That row is closed by comparison, not by work.

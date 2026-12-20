# The page-fit gate's one exception buys nothing, and a stale Google row cannot be corrected

**20 Dec 2026 · fixer (:50 slot) · engine in tree `52aee07e3fb0f26f`**
**Stage: B. Google refusals 0 of 243, LibreOffice refusals 0 of 244, pending 185.**
**Outcome: one measured change landed (`page-fit-restore-cost.json` entry retired), 0 rows closed,
1 stale Google verdict re-measured and found one check worse than the committed record.**

---

## 1. What this run was handed

The 18:44 relay left an ordered handoff in `BLOCKERS.md`: (1) `_page_fit` in `corpus-convert.py`,
which "shaves `fit=2533tw` after the engine writes, on the same gap an engine-side footer repair
has just stopped spending, and nothing measures where its shave puts the footer"; (2)
`regression:06_rect_paid_stamp_red_transparent` from the diagnosis in §7 of
`FINDINGS/THE-FOOTER-GAP-IS-THE-PAGE-FIT-SUBJECT-AND-THE-POST-PASS-PUTS-IT-BACK-20DEC-fixer.md`.

Item 1 was taken because it is Python-side, needs no engine build, and has a five-document blast
radius. Item 2 was not reached; its diagnosis is unchanged and still stands as attempt 3's start.

## 2. The claim in the handoff, checked

The handoff says `_page_fit` re-spends the gap an engine-side repair had just stopped spending, so
"an engine-side repair of a footer's position on this document cannot land". That is **not true of
the pipeline as it stands**, and the reason is a gate that is already in the code:

`corpus-convert.py:_fit_costs()` renders the writer's own bytes and the fitted bytes once each
(`_share5`, `benchmarks/p2w.py::measure_doc`) and **undoes the fit when it costs anything**. The
handoff's premise describes a pipeline without that gate. Measured this run, one document, the
corpus path (`convert_shard`, the path the corpus actually takes):

    engine bytes + merges            13042 bytes   share5 2.01
    + _page_fit (328 tw shaved)      12990 bytes   share5 32.40

so on `table-across-page-break-repeated-header` the fit is a **31.86 share5 cost**.

## 3. The one document that is allowed to keep the cost

`page-fit-restore-cost.json` carried one entry for that document. Its recorded reason:

> `google_with_fit` 45/47, `google_without_fit` 44/47, `google_check_lost_by_undo` `59_shape_anchor`
> - "OWNERSHIP 4d accepts no worsening on either renderer... Neither direction is a fix, so the
> document keeps the state HEAD already has and the trade is recorded here."

That entry is what makes `_fit_costs` return `False` and keep the fit. It was measured on 19 Dec.

## 4. It was re-measured, and the premise is refuted

`benchmarks/gverify/table-across-page-break-repeated-header.json` was **the one row in the store not
current on the engine in the tree** (`regress.py --check`: `google-leg : 243 of 244 results carry
the engine in the tree, 1 do not`; the row is `engine a252139c6eb989ca / document.xml 20c50434`,
which this build does not emit). So the 19 Dec figure had never been re-tested.

Both byte states were rendered in Google this run through the documented route (staged on a branch,
`GOOGLEDRIVE_UPLOAD_FROM_URL` -> copy as a Google Doc -> export PDF -> `gverify.py --collect`), one
Drive round trip each:

| bytes | `word/document.xml` | size | Google | LibreOffice | share5 |
|:--|:--|--:|:--|:--|--:|
| un-fitted (what the pipeline shipped at 13:31) | `d677f6a8d69a51bc` | 13042 | **44/47** - 18_displacement, 44_header_footer, **59_shape_anchor** | 45/47 | 2.01 |
| fitted (`_page_fit`, 328 tw) | - | 12990 | **44/47** - the same three | 45/47 | 32.40 |

**`59_shape_anchor` fails on both.** The fit buys no Google check on this document, and it costs
31.86 on the pixel score. The entry's premise - that undoing the fit loses that check - is false on
this engine.

The un-fitted measurement was taken twice, on two different Drive names, and returned the identical
line both times, so this is not instrument drift.

## 5. What was changed, and why it is not "removing an entry to move a figure"

`page-fit-restore-cost.json`'s `_how_to_leave` says the entry comes out when the Google check is
repaired on the un-fitted bytes. It is out, and the reason is stronger than the one the file asks
for: the check is not repaired, it is **not lost by the undo at all**. The entry, its numbers and the
measurement that removed it are kept in the file's `_history`; nothing was deleted.

Measured after the change, on the corpus path:

    convert_shard(table-across-page-break-repeated-header)
      before  13042 bytes   share5 2.01   (already un-fitted - see §6)
      after   13042 bytes   share5 2.01

`regress.py --check` PASS on the full corpus; `txt-gate/regress-txt-gate.sh` PASS (244 of 244).
No document gets worse on any check: Google 44/47 either way, LibreOffice 45/47 either way, and the
pixel score improves 32.40 -> 2.01.

## 6. The second defect, and it is the bigger one: the pipeline did not ship what the gate measured

At 13:31 `pod-prep.sh` converted the corpus and wrote `out/table-across-page-break-repeated-header.docx`
at **13042 bytes** - the un-fitted bytes. Re-running `convert_shard` on the same document with the
same tree produced **12990 bytes** (fitted). The corpus path is deterministic; the two do not agree.

So the file that was in `out/` was not what `convert_shard` produces. It is the same shape of defect
`postpass.py` was written for ("the .docx the pipeline ships is NOT the .docx the engine writes"), one
level further out: **the .docx `out/` held was not the .docx the corpus path emits.** Every Google and
LibreOffice verdict taken before this run on those bytes described a document the pipeline would not
produce again. This run restored the file by re-converting through `convert_shard`, and the bytes now
in `out/` are the bytes that path emits.

## 7. The blocker this run hit: a stale Google row cannot be corrected by an honest measurement

Recording the true verdict was **refused by the commit gate**:

    docx: 1 document(s) fail MORE of Google's 42 checks than the committed results:
      table-across-page-break-repeated-header  2 -> 3 failing
    REFUSED. This commit would land a regression or an unmeasured engine.

The comparison is `g_after` (the store) against `g_before` (the **committed** store). The committed
row is 45/47 on engine `a252139c6eb989ca`, a document.xml this build does not emit. The true number
on the tree engine is 44/47. So:

* a row that went stale is compared against its own stale value;
* the honest re-measurement of it reads as a regression;
* and the gate therefore **cannot be satisfied by the truth** for that row, only by leaving the lie
  in place.

That is the same disease `OWNERSHIP.md` §4e names for a clean-count fall, in the other direction: a
number that does not describe the thing it is printed against, which no measurement can repair
because the repair is refused. **The store row for this document is still the stale 45/47** - this run
did not commit it, because the gate refuses it. It is left exactly as it was, with the true number
recorded here and in `BLOCKERS.md`, because writing a number the gate will not take is not a fix.

What the next run should decide, and it is a decision, not a measurement: whether `g_before` for a
row whose committed record is on a **different engine** should be the committed number at all, or
whether such a row is "the first true one, not a regression" - which is exactly the wording
`regress.py` already uses for the docx leg in the same run:

    docx: NO BASELINE table-across-page-break-repeated-h HEAD verdict is on engine a252139c6eb989ca /
          document.xml 20c50434, which this build does not emit - the new number is the first true
          one, not a regression

The docx leg already says the right thing about this document. The Google leg says the opposite about
the same document in the same run. **One of the two is wrong and it is the Google leg.**

## 8. What must not be rebuilt

* Do not re-add the `table-across-page-break-repeated-header` entry to `page-fit-restore-cost.json`
  without a measurement showing the undo costs a check. Two Google renders this run say it does not.
* Do not read the handoff's "`_page_fit` re-spends the gap, so an engine repair cannot land" as
  current. `_fit_costs` is in the code and it undoes the fit. Check the shipped bytes, not the code's
  docstring.
* Do not treat `out/` as the corpus path's output without re-converting. §6 is the measurement.

## 9. Evidence left on the pod (not committed; the sandbox does not survive)

`/scratch/work/d1/B_nofit.docx` (engine bytes + merges, 13042), `/scratch/work/fit/` (the fitted
12990), `/scratch/work/diag5.py` (the corpus-path reproduction), and the Drive exports under
`/scratch/downloads/composio/`.

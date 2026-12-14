# The floored-`exact` arm adds **17 Google refusals**. It was recommended for landing on six documents; the corpus says no.

**14 Dec 2026 · relay slot (claim 15:20 IST / 09:50Z) · STAGE A · engine in tree `ee5a5b45773ee07f`, nothing landed**

## The live numbers, read from the tools at 09:50Z

| | |
|---|---:|
| Google refused (page count), `pagecount.py` | **15** of 244 |
| LibreOffice refused (page count), `pagecount.py` | **6** of 244 |
| Documents clean in Google, `gverify.py --report` | **13** of 244 |
| Documents clean in LibreOffice, `gverify.py --matrix` | **66** of 229 pairs |
| Pending rows, `pending.py` | **232** |
| Full-corpus Google page-count baseline (new, this run) | **244 of 244 measured, 0 unmeasured, 15 refused** |

Stage A, so the only row this run could take was `[page-count]`.

## What was tested, and why

`FINDINGS/14DEC-FLOORED-BOX-DECLARED-EXACT-CLOSES-4-LO-AND-1-GOOGLE-MEASURED-NOT-LANDED-relay.md`
ended with "**Land this arm**, and it needs only the measurement it does not have". It was measured on
**6 of the 15** refused documents and none of the 62 other documents the construct rewrites.

The arm: `DocxWriter.spacing()`'s auto branch floors a paragraph whose pitch is under one box, and
wrote that floor into `w:line` while declaring `w:lineRule="auto"` - where the number is read as
240ths of a line, so the floor did nothing. The arm declares the floored box `exact` (twips again)
and leaves the non-floored box `auto`. Rebuilt this run from scratch: engine **`a865d75bedf3c122`**,
244 of 244 converted in 1.6 min, **77 of 244 `word/document.xml` changed** (the same 77 the 09:43Z
run measured).

## Measured: the Google leg on all 84 documents the arm can touch

Not 6. The union of the 17 page-count rows and the 77 changed documents is 84, and all 84 were
measured through Drive against a **clean-HEAD control build of the same corpus** (release
`p2w-head-full-14dec-relay`), unique upload name per document, Drive copies deleted after export.

**19 documents get worse in Google. 17 of them were clean and become refused. One gets better.**

| document | source | HEAD | arm | |
|---|---:|---:|---:|---|
| `12_stamp_across_page_break` | 2 | 2 | **4** | clean -> refused |
| `350_question_paper` | 1 | 1 | **2** | clean -> refused |
| `353_admit_card` | 1 | 1 | **2** | clean -> refused |
| `382_architecture_diagram` | 1 | 1 | **2** | clean -> refused |
| `78_mixed_english_devanagari_line` | 1 | 1 | **2** | clean -> refused |
| `bank-statement-horizontal-rules-only` | 1 | 1 | **2** | clean -> refused |
| `eq-fraction-03` | 1 | 1 | **2** | clean -> refused |
| `eq-mixed-06` | 1 | 1 | **2** | clean -> refused |
| `gst-invoice-3line-items` | 1 | 1 | **2** | clean -> refused |
| `legal-indian-court-03` | 2 | 2 | **3** | clean -> refused |
| `legal-pleading-us-01` | 2 | 2 | **3** | clean -> refused |
| `legal-pleading-us-02` | 2 | 2 | **3** | clean -> refused |
| `newsletter-3col-header-footer` | 1 | 1 | **2** | clean -> refused |
| `payslip-label-left-amount-right` | 1 | 1 | **2** | clean -> refused |
| `script-tamil-01` | 1 | 1 | **2** | clean -> refused |
| `table-of-contents-dot-leaders` | 1 | 1 | **2** | clean -> refused |
| `text-held-twice-shadow-text` | 1 | 1 | **2** | clean -> refused |
| `041122-Account_Opening_Form` | 9 | 12 | **13** | already refused, worse |
| `Account_Opening_Form_Fillable_filled` | 9 | 12 | **13** | already refused, worse |
| `newspaper-2col-fullwidth-headline` | 1 | 2 | **1** | **CLEARED** |

Google refusals **15 -> 31** over the 84 measured (17 new). LibreOffice refusals, on the 09:43Z run's
own measurement of the decisive set, go **6 -> 2**. That is a trade in the direction the brief
forbids: it buys four LibreOffice pages with seventeen Google ones, and Google is primary.

**The two documents the previous run did not measure are exactly the two that break.** `78_mixed` and
`legal-indian-court-03` had no Google page count in the store at all (they were LibreOffice-only
refusals), so the 6-document arm looked like "1 cleared, nothing worse". With a control they read
1 -> 2 and 2 -> 3.

Nothing about the mechanism is wrong: the floor is in twips, `auto` reads 240ths, and `exact` fixes
it. The construct is right and its scope is wrong - it fires on 77 documents, and on those documents
the *page* cannot afford the box. Any variant that keeps `exact` on the 13-tw floor keeps the
regressions; the floor value is identical (13 tw) on `78_mixed`, `legal-indian-court-03` and
`script-tamil-01`, so the value is not a discriminator either. **The next arm on this class has to
know, at write time, whether the page has the room** - that is `ctx.autoPage` /
`googleLineExcessTw` territory, not a spacing constant.

The patch is preserved: `PATCHES/14DEC-FLOORED-BOX-EXACT-ADDS-17-GOOGLE-REFUSALS.patch` (67 lines,
applies clean to HEAD).

## A number that was lying: the store overstated two refusals by 2 and 6 pages

The full-corpus baseline disagreed with the store on the two largest refusals:

| document | store (12 Dec) | measured today, twice, deterministic |
|---|---:|---:|
| `041122-Account_Opening_Form` | 14 pages | **12** |
| `Prakashan_Print_Fidelity_Handbook` | 19 pages | **13** |

Both store rows carried engine `ee5a5b45773ee07f`, i.e. they claimed to be measurements of the build
in the tree. Re-measured three times each through uniquely-named uploads: 12, 12, 12 and 13, 13, 13.
The 12 Dec numbers are therefore not this build - the exact defect `gpage.py`'s own header describes,
where a reused upload name exports the *first* file that carried it and the engine stamp comes from
the tree, not from the artifact.

All three multi-page rows were wrong and all three are re-written by the tool that owns them
(`gverify.collect`, `benchmarks/gverify/`): `041122` **14 -> 12**, `Prakashan` **19 -> 13**,
`Account_Opening_Form_Fillable_filled` **14 -> 12** (12 measured again on its own, twice, and by the
244-document baseline). The refusal stands -
12 against 9 and 13 against 10 - but the surplus is 3 pages on each, not 5 and 9. Two documents that
read as unfixable multi-page overruns are 3 pages over.

`HANDOFF.json` / `HANDOFF.md` carried a hand-written "Google refused 16, LibreOffice refused 7"; the
tool that owns both numbers says **15** and **6**, and the 244-document baseline independently says
15. Corrected in the handoff this run.

## The instrument: the whole-corpus Google leg is 11 minutes, not 3.4 hours

The reason six runs ended "measured, not landed" is that the Google leg was quoted at ~50 s a
document. Measured this run, per step, on three refused documents: upload-from-URL 5.5-5.8 s,
copy-to-Doc 3.5-4.1 s, export PDF 3.3-3.8 s, two deletes 2.2-3.6 s - **16.6 s wall for three
documents at concurrency 3**. The 50 s figure was the old caller, not the Drive path.

`tools/p2w-bench/gpage-all.py` is new in this run: the same four calls, a unique upload name per
document, a JSONL written and flushed as each document lands (a call cut off at 200 of 244 loses
nothing), and a wall-clock budget checked between documents instead of being killed mid-flight.

Measured on the whole corpus, 244 documents, concurrency 12:

    103 documents in 300 s (the call ceiling killed it; every one of the 103 was kept)
    101 in 255 s      40 in 92 s      = 244 of 244, 0 unmeasured, ~11 minutes

and 67 changed documents in a single 169 s call. The baseline it produced is committed as
`benchmarks/GOOGLE-PAGES.json` - **a Google page count for every one of the 244**, which the store
never held for a clean document. That is the table an engine change must be compared against, and
now it costs eleven minutes to refresh.

## State

* The engine is HEAD. `app/` is unmodified, the corpus is rebuilt on `ee5a5b45773ee07f`, nothing of
  the arm is in the tree. The LibreOffice rows taken on the arm engine are gone with the stash.
* Google refused **15**, LibreOffice refused **6**. Both still above zero: STAGE A, `[page-count]`
  rows only, no new class.
* Landed this run: the instrument, the baseline table, the two corrected store rows, this finding,
  and the correction to the handoff's refusal counts.
* Not landed: the arm, on measurement, with the reason above.

## What the next run should do

1. Take the `[page-count]` row `300_prescription_rx` or `041122-Account_Opening_Form`. `041122` is now
   known to be 12 against 9 with a 3-page surplus, and `pagecount.py` prints what each surplus page
   carries (p10 143 words, p11 125 words + 142 drawings + 665 images, p12 0 words + 1 drawing).
2. Compare any arm against `benchmarks/GOOGLE-PAGES.json` (244 rows, engine-stamped), not against the
   store's refused rows - the store has no page count for a clean document, which is how a
   seventeen-document regression stayed invisible.
3. Refresh the baseline with `gpage-all.py` after every engine build: 11 minutes, resumable.
4. Do not re-derive the floored-box mechanism; it is measured and correct. Its scope is the defect.

# P2W Fixer - Run Report

**14 Dec 2026 · slot 15:20 → running IST · 43 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **32** documents - one class fix finishes each outright |
| 2 checks from clean | 42 documents |
| 3 or more | 142 documents |

## Progress

| Check-instances passing | **9157** of 9974 (91.8%) on 229 documents |
| Check-instances still failing | **817** |
| Kept attempts vs documents clean | **13** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **4 disagreement(s)** - restamped rows: 241 rows carry restamp_at vs those verdicts are inherited, not measured on the engine in the tree; oldest Google stamp: 2026-12-12T05:53:45 (53 h ago) vs the oldest verdict in the store is a day or more old; gate snapshot: taken 2026-12-07 17:06 (167 h ago) vs the gate is answering with a snapshot older than two days |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-113.25%** — mean 6.71 → 14.32 |
| Regressions | **136** (a rise over 0.05 on share5) — legal-indian-court-03, newspaper-2col-fullwidth-headline, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **229** re-measured on this engine - **0** of the 229 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **15** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `00_page_count` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 16:02 | **reverted** | 0/15 | floored box declared exact: 244 converted, 77/244 document.xml changed, all 84 affected measured in Google against a clean-HEAD control - 19 worse, 17 of those refused that were not, 1 cleared; LO 6->2 from the 09:4 |

## Stage

**Stage A**, and both counts are still above zero, so `[page-count]` was the only row this run could
take. Read live at 09:50Z, from the tools:

| | |
|---|---:|
| **Google refused** (page count, `pagecount.py`) | **15** of 244 |
| **LibreOffice refused** (page count, `pagecount.py`) | **6** of 244 |
| **Google clean** — pass every check offered (`gverify.py --report`) | **13** of 244 |
| **LibreOffice clean** — pass every check offered (`gverify.py --matrix`) | **66** documents, from the 229 that carry a Google pair |
| Pending rows (`pending.py`) | **232** |

Google is the primary number. 13 clean in Google against 66 in LibreOffice is the same split the
corpus has shown all week: the secondary renderer hides what the phone shows.

## Patches in hand, and which landed

**One arm built, measured on both renderers, and NOT landed — refuted by measurement.** The 09:43Z
run ended with "**Land this arm**" for the floored-box-declared-`exact` patch, on six documents.
This run rebuilt it from scratch (engine `a865d75bedf3c122`, 244 of 244 converted in 1.6 min, **77 of
244 `word/document.xml` changed**) and measured **all 84 documents the construct can touch** — the
union of the 17 page-count rows and the 77 changed — in Google, against a **clean-HEAD control build
of the same corpus**.

**19 documents get worse in Google. 17 of them were clean and become refused.**

| document | source | HEAD | arm |
|---|---:|---:|---:|
| `12_stamp_across_page_break` | 2 | 2 | **4** |
| `78_mixed_english_devanagari_line` | 1 | 1 | **2** |
| `legal-indian-court-03` | 2 | 2 | **3** |
| `script-tamil-01` | 1 | 1 | **2** |
| `350_question_paper`, `353_admit_card`, `382_architecture_diagram`, `eq-fraction-03`, `eq-mixed-06`, `gst-invoice-3line-items`, `newsletter-3col-header-footer`, `payslip-label-left-amount-right`, `table-of-contents-dot-leaders`, `text-held-twice-shadow-text`, `bank-statement-horizontal-rules-only` | 1 | 1 | **2** |
| `legal-pleading-us-01`, `legal-pleading-us-02` | 2 | 2 | **3** |
| `041122-Account_Opening_Form`, `Account_Opening_Form_Fillable_filled` | 9 | 12 | **13** |
| `newspaper-2col-fullwidth-headline` | 1 | 2 | **1** — the only one cleared |

It buys **four LibreOffice refusals** (6 → 2 on the decisive set, the 09:43Z run's measurement) with
**seventeen Google ones**, and Google is primary. That is the trade the brief forbids in both
directions, so the patch is kept and not landed:
`PATCHES/14DEC-FLOORED-BOX-EXACT-ADDS-17-GOOGLE-REFUSALS.patch`.

The two documents that break are exactly the two the recommendation never measured: `78_mixed` and
`legal-indian-court-03` had **no Google page count in the store at all**, so on six documents the arm
looked like "1 cleared, nothing worse".

**Landed instead (4 things):**

1. **`tools/p2w-bench/gpage-all.py`** — the whole-corpus Google page-count leg. Unique upload name per
   document, the Drive copy deleted after export, a JSONL flushed as each document lands, and a
   wall-clock budget checked *between* documents instead of being killed mid-flight.
2. **`benchmarks/GOOGLE-PAGES.json`** — a Google page count for **all 244** documents, engine-stamped
   `ee5a5b45773ee07f`, 0 unmeasured. The store records a page count only for a *refused* document, so
   before this table there was no baseline for the 229 clean ones — which is how a seventeen-document
   regression stayed invisible.
3. **Two store rows corrected**, by the tool that owns them (`gverify.collect`): `041122` **14 → 12**
   pages, `Prakashan` **19 → 13**. Both claimed engine `ee5a5b45773ee07f` and both were wrong;
   re-measured three times each, deterministic. The refusals stand, but each surplus is 3 pages, not
   5 and 9.
4. **The handoff's refusal counts** — a hand-written "Google refused 16, LibreOffice refused 7" that
   no tool produces; the tool says **15** and **6**, and the 244-document baseline independently says
   15.

## The measurement wall is gone

Six runs in a row ended "measured, not landed" because the Google leg was quoted at ~50 s a document
— 3.4 hours for the corpus, longer than any slot. Measured this run, per step: upload-from-URL 5.5 s,
copy-to-Doc 3.8 s, export PDF 3.6 s, two deletes 2.7 s — **16.6 s wall for three documents**.

On the whole corpus, at concurrency 12:

    103 documents in 300 s (the call ceiling killed the call; all 103 were kept)
    101 in 255 s        40 in 92 s        = 244 of 244, 0 unmeasured, ~11 minutes

and 67 changed documents in one 169 s call. Any engine change can now have its full-corpus Google
leg inside one slot, which is what `OWNERSHIP.md` 4b has demanded and no run could afford.

## Rows closed

**0 documents became clean this run.** Google stays at 15 refused / 13 clean, LibreOffice at 6
refused; the LibreOffice leg reads 66 documents clean from the 229 that carry a Google pair. The arm would have closed 1 in Google and 4 in LibreOffice and
opened 17, so nothing was landed.

**1 attempt recorded**: `00_page_count`, attempt 52, outcome **reverted**, 0 of 15 moved — the
measurement above, with its patch and its reason. The ledger had the class skipped ("its attempts are
spent"); the attempt is recorded with `--force` because a measurement is not a re-opening of the class.

## What remains

Google 15 refused, LibreOffice 6 refused — Stage A, `[page-count]` only, 232 pending rows behind it.
The next arm on this class cannot be another spacing constant: the floor value is **13 tw** on
`78_mixed`, `legal-indian-court-03` and `script-tamil-01` alike, so the value does not discriminate,
and the construct is mechanically correct — what it lacks is knowledge of whether the *page* has the
room, which is `ctx.autoPage` / `googleLineExcessTw` territory.

Two documents are now known to be 3 pages over, not 5 and 9 (`041122` 12 against 9, `Prakashan` 13
against 10), and `pagecount.py` prints what each surplus page carries.

## The gate

`regress.py --check`: **PASS** — no document worse in both formats, google-safe clean, the debt
ratchet's two movements justified. The `.txt` gate **fails**, and it is not this run's: the same three
documents (`601_fillable_admission_form`, `Account_Opening_Form_Fillable_filled`,
`checkbox-acroform-08`), the same cells, and the same `pass → pass` verdicts the 2026-12-11 21:14
blocker row proved were caused by no diff. `git diff HEAD -- app/` is empty, so the engine in the tree
is HEAD and nothing this run committed is an input to that gate. Cause: its baseline is 07 Dec's while
the engine moved five times since. Not re-recorded — re-baselining without a byte proof that the
`.txt` is unchanged since the baseline's own build is the move the pipeline exists to forbid. Recorded
in `BLOCKERS.md`, not silenced.

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>
>
>
>
> # Why nothing moved
>
> Nothing landed that changed a document, so nothing moved, and the honest reason is that the arm this
> run was handed did not survive the second gate.
>
> The 12 Dec finding left the next run a named arm: take the auto line box, scope it to single-sheet
> sources, keep it to flow lines only, and it clears the Google page-count refusals at no cost to
> LibreOffice. It had been measured on 23 documents. This run built it exactly as specified, converted
> 244 of 244, scored 243 of 243 and compared against the committed clean-HEAD table: **41 documents
> worse, 56 better, 146 unchanged**, with `script-devanagari-heavy-08` going from 1.69 to 93.31.
>
> That is not a near miss that a better guard would recover. I tried to prove my own refutation wrong
> twice. An isolated agent built five variants and showed the construct, not the guard or the floor
> arithmetic, carries the whole effect. Then I swept the one constant that could plausibly hold it -
> `-Dp2w.autoEm` - across five values on the worst document: 93.31, 67.05, 24.60, 63.88, 95.27. It
> bottoms out near 1.45 and rises again, and even the best value leaves the document fifteen times
> worse than HEAD. A Devanagari line box is not one scalar, so a per-face ratio table is not the next
> arm either.
>
> What did land is the reason this run could even be measured: `round.py --heartbeat` could not push
> its beacon. Both the plain push (`fetch first`) and `--force-with-lease` (`stale info`) were rejected
> on every beat, because the other slot's beacon commit is always on the remote ref and never in this
> clone. The beacon now fetches before it forces, verified in this run. That is the mechanism behind
> the 43 percent of claims the ledger calls abandoned - a run that is working, cannot prove it, and
> gets reaped - and it is fixed rather than diagnosed.
>
> The 15 Google refusals stand, and the class now needs a construct whose line box follows the face,
> not a constant. That is a smaller question than it was this morning, because two of the three
> candidate routes are now closed by measurement rather than by opinion.
>
>
>
>
> # Why nothing moved
>
> Nothing landed, so nothing moved, and the honest reason is that I found the win and could not finish
> paying for it - not that the win was not there.
>
> The run produced a measured result that is bigger than anything in this class for weeks:
> **`-Dp2w.lineRule=auto` clears 7 of the 15 Google refusals and regresses none of the 13 documents that
> pass every check**, measured through Drive on all 28 deciding documents, one upload at a time under
> names nobody else has used. `363_warranty_card`, `59_landscape_mixed_portrait`,
> `bus-timetable-station-left-times-right`, `eq-matrix-05`, `price-list-2col-dense-right-aligned`,
> `price-list-right-aligned-amounts` and `script-devanagari-heavy-08` all go to their source page count.
> The three documents that get worse are the three multi-sheet ones, 11 pages to 12 - exactly the three
> the 11 Dec run found a month ago, which is what makes the boundary trustworthy rather than lucky.
>
> It is not landed because landing it honestly needs two things this slot had one of. The engine change
> is small - a single-sheet scope on a construct the engine already carries - but the flag as it stands
> is global and rewrites `word/document.xml` on **181 of 244** documents. I measured the 28 that decide
> the page-count question. I did not measure the ~150 that are failing some other check, and a change
> that rewrites those documents' line boxes cannot be called safe without it. An engine commit also
> moves the fingerprint, which makes every one of the 244 verdicts stale (`OWNERSHIP.md` 4b), so
> landing without that measurement would not be "a win waiting for a re-measure" - it would be a tree
> on which no number is true.
>
> The other half of the run is why that win was findable at all, and it is worth more than the patch I
> wrote:
>
> * The 11:56 run's shape-free control was **not a document**. Its `word/document.xml` had an unclosed
> `txbxContent` from a naive `<w:drawing>` strip, Google answered 400, and the run read that as
> `GOOGLEDRIVE_UPLOAD_FROM_URL` failing twice and stopped. Rebuilt properly it renders 1 page against
> HEAD's 2, so the shapes question is answered for the first time - and `gpage.py` now names a
> malformed arm instead of blaming Drive, which is the tool fix this run did land.
> * Ten arms on `401` then showed the surplus sheet is not any single anchor, not the page-relative
> base, not the object's size, and not its population: a clean document took 30 extra anchors and did
> not move. What it is, measured on the exported renders, is **0.5 pt of slack** - page 1 ends at
> 595.5 of 596.0 pt and Google charges a line for the objects it flows inline.
> * And `-Dp2w.debugFlow` gave the mechanical reason five attempts on that row could never fire: the
> engine believes `401`'s page 1 is **4932 of 11904 twips - 41 % full**. Every shave arm gates on
> that number. It is not that the arms were wrong; it is that on this document they were blind.
>
> So: no document became clean this run, and that is the truth. The next run does not have to rediscover
> any of it, and one scoped change plus one full-corpus measurement is what stands between it and seven
> refusals gone.
>
>
>
>
>
>
>
>
>
>
>
>
> # Why nothing moved
>
> Nothing landed, so nothing moved. The honest reason is one measurement, not a shortage of ideas.
>
> The page-count class is Stage A's only work and it has 51 recorded attempts. This run took the one
> arm in it that is already kept (`autoSlack`, `c3cb849af`) and found that its **scope clause is
> arithmetically impossible**, which is why it has closed exactly one document ever:
>
> if (autoRewrote && googleExtraTwSeen > pageBudgetTw
>
> `ctx.googleExtraTw` is reset at the head of every page (`:1473`, `:2017`, `:2234`, `:2387`, `:2594`),
> so this asks for a page where Google's *extra* height exceeds a whole sheet. Over all 15 Google
> refusals the largest per-page excess is 12863 twips against a 16836-twip sheet, and none of the 15
> satisfies it.
>
> Fixing the clause to the honest test its own comment describes — and to the test its sibling arms at
> `:2217` and `:2495` already use — **works**: measured through Drive today, `300_prescription_rx` goes
> 2→1 and `59_landscape_mixed_portrait` 3→2, both exactly `want`. That is 2 of the 15 refusals cleared.
>
> It did not land because the same build rewrites `word/document.xml` on 36 documents and only 4 of
> them are refused. A shave moves text by up to 129 pt, so the price is 32 healthy documents paying a
> displacement nobody asked for. I measured both candidate scopes that could have narrowed it and
> neither separates the two groups:
>
> * pre-shave slack — refused 158-649, healthy 17-2587, complete overlap;
> * source ink-bottom gap — refused 10.0-39.4 pt, healthy 0.0-106.3 pt with 19 healthy below 40 pt.
>
> So the blocker is not a missing idea and not a missing decision. It is that **the docx does not carry
> the information that says which pages Google spills** — `googleExtraTw` over-estimates for healthy
> pages, which is the same conclusion the 13 Dec predictor finding reached from the other side. Landing
> this win needs the 32 healthy documents rendered through `gverify` (the 42 checks), because `gpage`
> returns only a page count and cannot see the displacement it would cause.
>
> A run that wants these two documents should apply
> `PATCHES/14DEC-AUTOSLACK-HONEST-SCOPE-CLEARS-2-REFUSALS-32-COLLATERAL.patch` and pay that measurement.
> It is a 2-document win with a known, bounded, honest price — not a refutation.
>
>
> # Why nothing moved
>
> Nothing landed, so nothing moved. The honest reason is one measurement, not a shortage of ideas.
>
> The page-count class is Stage A's only work and it has 51 recorded attempts. This run took the one
> arm in it that is already kept (`autoSlack`, `c3cb849af`) and found that its **scope clause is
> arithmetically impossible**, which is why it has closed exactly one document ever:
>
> if (autoRewrote && googleExtraTwSeen > pageBudgetTw
>
> `ctx.googleExtraTw` is reset at the head of every page (`:1473`, `:2017`, `:2234`, `:2387`, `:2594`),
> so this asks for a page where Google's *extra* height exceeds a whole sheet. Over all 15 Google
> refusals the largest per-page excess is 12863 twips against a 16836-twip sheet, and none of the 15
> satisfies it.
>
> Fixing the clause to the honest test its own comment describes — and to the test its sibling arms at
> `:2217` and `:2495` already use — **works**: measured through Drive today, `300_prescription_rx` goes
> 2→1 and `59_landscape_mixed_portrait` 3→2, both exactly `want`. That is 2 of the 15 refusals cleared.
>
> It did not land because the same build rewrites `word/document.xml` on 36 documents and only 4 of
> them are refused. A shave moves text by up to 129 pt, so the price is 32 healthy documents paying a
> displacement nobody asked for. I measured both candidate scopes that could have narrowed it and
> neither separates the two groups:
>
> * pre-shave slack — refused 158-649, healthy 17-2587, complete overlap;
> * source ink-bottom gap — refused 10.0-39.4 pt, healthy 0.0-106.3 pt with 19 healthy below 40 pt.
>
> So the blocker is not a missing idea and not a missing decision. It is that **the docx does not carry
> the information that says which pages Google spills** — `googleExtraTw` over-estimates for healthy
> pages, which is the same conclusion the 13 Dec predictor finding reached from the other side. Landing
> this win needs the 32 healthy documents rendered through `gverify` (the 42 checks), because `gpage`
> returns only a page count and cannot see the displacement it would cause.
>
> A run that wants these two documents should apply
> `PATCHES/14DEC-AUTOSLACK-HONEST-SCOPE-CLEARS-2-REFUSALS-32-COLLATERAL.patch` and pay that measurement.
> It is a 2-document win with a known, bounded, honest price — not a refutation.
>
>
> # Why nothing moved
>
> Nothing landed, so nothing moved. The honest reason is one measurement, not a shortage of ideas.
>
> The page-count class is Stage A's only work and it has 51 recorded attempts. This run took the one
> arm in it that is already kept (`autoSlack`, `c3cb849af`) and found that its **scope clause is
> arithmetically impossible**, which is why it has closed exactly one document ever:
>
> if (autoRewrote && googleExtraTwSeen > pageBudgetTw
>
> `ctx.googleExtraTw` is reset at the head of every page (`:1473`, `:2017`, `:2234`, `:2387`, `:2594`),
> so this asks for a page where Google's *extra* height exceeds a whole sheet. Over all 15 Google
> refusals the largest per-page excess is 12863 twips against a 16836-twip sheet, and none of the 15
> satisfies it.
>
> Fixing the clause to the honest test its own comment describes — and to the test its sibling arms at
> `:2217` and `:2495` already use — **works**: measured through Drive today, `300_prescription_rx` goes
> 2→1 and `59_landscape_mixed_portrait` 3→2, both exactly `want`. That is 2 of the 15 refusals cleared.
>
> It did not land because the same build rewrites `word/document.xml` on 36 documents and only 4 of
> them are refused. A shave moves text by up to 129 pt, so the price is 32 healthy documents paying a
> displacement nobody asked for. I measured both candidate scopes that could have narrowed it and
> neither separates the two groups:
>
> * pre-shave slack — refused 158-649, healthy 17-2587, complete overlap;
> * source ink-bottom gap — refused 10.0-39.4 pt, healthy 0.0-106.3 pt with 19 healthy below 40 pt.
>
> So the blocker is not a missing idea and not a missing decision. It is that **the docx does not carry
> the information that says which pages Google spills** — `googleExtraTw` over-estimates for healthy
> pages, which is the same conclusion the 13 Dec predictor finding reached from the other side. Landing
> this win needs the 32 healthy documents rendered through `gverify` (the 42 checks), because `gpage`
> returns only a page count and cannot see the displacement it would cause.
>
> A run that wants these two documents should apply
> `PATCHES/14DEC-AUTOSLACK-HONEST-SCOPE-CLEARS-2-REFUSALS-32-COLLATERAL.patch` and pay that measurement.
> It is a 2-document win with a known, bounded, honest price — not a refutation.
>
>
>
> Accounts share 3% of their significant words - a different account (the cut is 50%).
>
> Accounts share 94% of their significant words - **the same blocker, named twice** (the cut is 50%).
>
> Accounts share 92% of their significant words - **the same blocker, named twice** (the cut is 50%).
>
> Accounts share 21% of their significant words - a different account (the cut is 50%).
>
> Accounts share 16% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **5.5 h ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

*No subagent was recorded this run.* If one worked, it was not recorded with handoff.py --agent-add, so the next run cannot see it and this row cannot count it.

## Timing

| | |
|:--|:--|
| Slot window | 15:20 → running · 43 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 26 |
| Longest silence | **37.7 min** — from 15:22:20, after `relay: stage A, rebuilding the floored-box-exact arm per the 14 Dec ro` |
| Silences over 2 min | 2 |
| Time with no tool call | **39 min of 42 = 95%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `#` |
| fix - diagnose and change the engine | **2 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **37 min** | `###################` |
| record - attempt, handoff, class rows | **1 min** | `#` |
## Next run

STAGE A is still the only work: **Google refused 15, LibreOffice refused 6** (`pagecount.py`), so
`[page-count]` rows only and no new class. Take `page-count:041122-Account_Opening_Form` or
`300_prescription_rx`: `041122` is now known to be **12 pages against 9**, not 14, and `pagecount.py`
prints what each surplus page carries (p10 143 words, p11 125 words + 142 drawings + 665 images, p12
0 words + 1 drawing).

COMPARE EVERY ARM AGAINST `benchmarks/GOOGLE-PAGES.json`, not against the store's refused rows: the
store holds no page count for a clean document, and that is exactly how a 17-document Google
regression stayed invisible on the last two runs. Refresh it with `gpage-all.py` after every engine
build - **244 documents in about 11 minutes**, resumable, 2.5-2.9 s a document at concurrency 12.

DO NOT RE-DERIVE THE FLOORED-BOX MECHANISM. It is measured and correct (twips vs 240ths of a line);
its scope is the defect. The floor value is 13 tw on the winners and the losers alike, so no constant
discriminates - what the arm lacks is knowledge of whether the *page* has the room, which is
`ctx.autoPage` / `googleLineExcessTw` territory. Read
`FINDINGS/14DEC-THE-FLOORED-EXACT-ARM-ADDS-17-GOOGLE-REFUSALS-MEASURED-ON-ALL-84-RELATED-relay.md`
and the patch is at `PATCHES/14DEC-FLOORED-BOX-EXACT-ADDS-17-GOOGLE-REFUSALS.patch`.

THE `.txt` GATE FAILS ON AN UNCHANGED ENGINE and it is not any run's diff: same three documents, same
cells, same `pass -> pass` verdicts the 2026-12-11 21:14 blocker row proved. Its baseline is 07 Dec's.
Do not re-record it without a `.txt` byte proof against that baseline's own build.

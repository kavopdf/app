# Fixer run 31 Dec 2026 — slot 05:22 → running IST

## Stage

**Stage C** — new document fixing, gate open. The two refusal counts that decide it, read this run:

    gverify.py --report : google 0 of 244 refused (page count) · libreoffice 0 of 244 refused
    snapshot.py         : 68 frozen, 0 still open, CLEAR   (Stage B owes nothing)
    classpick.py        : open, suggest 18_displacement

## Clean count, both renderers

| | Google (primary) | LibreOffice (secondary) |
|---|---:|---:|
| clean, every check offered | **43 of 244** | **77 of 244** |
| refused (page count) | 0 | 0 |

The run started at 42 clean in Google on engine f3653aef41a937d4. While this run was working,
another run landed attempt 89 (the fractional auto floor line) and main moved to 43 clean on engine
6ba4baa7553355bf — the numbers above are read from report.py on the current tree. 48 documents are
one check from clean, all on 18_displacement.

## Attempts — 1 this run, on 18_displacement, reverted

**Attempt 90 — the table spacer's exact line is charged 1.49x by Google, not the 21.6 % the
emitter's own comment claims.**

New instrument: a real Google export of the document 303_discharge_summary, read line by line
against the source. The displacement is two mechanisms, not one: a gradient of +0.47 pt a line
through the flow (+1.13 -> +8.10 over 20 lines) and a flat +6.91 pt jump at the table top. Three
byte arms, one Drive render each, isolated the jump to the spacer paragraph (w:before=158
w:line=69 exact): before is charged 1:1 (7.90 pt for 158 tw), w:line is charged 5.15 pt for a
3.45 pt declaration = 1.49x. Additive, 13.05 pt for a 11.35 pt gap.

The change folded the whole gap into w:before (line = 1 tw hairline; before+line unchanged, so
LibreOffice moves 0.05 pt). Built (engine 89235b35e6857555), corpus converted, 131 of 244
word/document.xml moved, all 131 measured in Google and LibreOffice (release
p2w-att90-spacerfold-31dec).

| | |
|---|---|
| Google clean | 42 -> 43 — 29_dot_leaders_txtpos became CLEAN |
| gained | 07_stamp_over_table +59_shape_anchor (6 -> 5 failing) |
| lost | 306_clinical_protocol_synopsis -59_shape_anchor (1 -> 2 failing) |
| page-count refusals | 0 on both renderers |
| regress.py --check | REFUSED on 306 -> reverted |

Engine and store restored, regress.py --check PASS. Finding:
FINDINGS/31DEC-18_DISPLACEMENT-ATT90-SPACER-EXACT-LINE-IS-1.49X-31DEC-fixer.md

**Patches in hand: one (the spacer fold). Landed: none.** It is real — 1.70 pt per spacer on 131
documents, one document cleared — and its blocker is one check on one document.

## Sub-agents — 2 deployed, both answered

1. **303 uniform-shift mechanism** — proposed Google applies the Heading1/2/3 style spacing on top
   of the paragraph's direct w:spacing (Heading2 = 240+60 tw = 15.00 pt, exactly 303's med_dy).
   Refuted by my own census of the 49: eway-bill has no heading-styled paragraph at all and med_dy
   27.1. The real answer came from the Google export (gradient + table jump).
2. **Can the spacer fold be scoped by a .docx-byte property?** No. 306 and 07 are structurally
   indistinguishable; 59_shape_anchor is sensitive at the 1.7 pt the fold moves and the sign of the
   residual decides it.

## Stage D — pipeline itself

selfcheck.py: 221 tools, 0 broken, every one parses clean. Nothing to fix there.

## What remains

* 18_displacement: 48 documents one check from clean, none cleared this run.
* The spacer fold needs a discriminator for 59_shape_anchor (306 vs 07), or a compensating term.
* The flow gradient ((r_google - 1.15)*size, DejaVuSans 1.215 / DejaVuSerif 1.2002) and the table
  cell's exact line (also charged 1.49x: 14.61 pt against a 10.91 pt model) are the other two terms
  on that document; a hand-built variant with both applied measured +7.36 on the table block, still
  out of tolerance. It needs all three.

---

# Fixer report - 2026-12-31 05:22

```
# P2W Fixer - Run Report

**31 Dec 2026 · slot 05:22 → running IST · 1h 40m**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **43** |
| **Clean - every check offered, derived by truthnow.py** | **43** of 244 |
| Engine the count describes | 6ba4baa7553355bf |
| Age of that measurement | 62 min |
| Clean across **all** engines | **43** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **77** on the engine in the tree, **77** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **48** documents - one class fix finishes each outright |
| 2 checks from clean | 51 documents |
| 3 or more | 102 documents |

## Progress

| Check-instances passing | **9919** of 10639 (93.2%) on 244 documents |
| Check-instances still failing | **720** |
| Kept attempts vs documents clean | **57** classes with a kept attempt, **43** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **43** of those 43 were scored on the check code in the tree (sha1:7f52ee3e2); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Restamp proof | 20 restamped row(s): 20 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (86 h ago) |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-118.50%** — mean 6.71 → 14.67 |
| Regressions | **148** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **43** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 06:16 | **kept** | None/None | attempt 89 (31 Dec, this run): THE FRACTIONAL AUTO-FLOOR LINE - w:line in the floor branch is a fraction of the READER's line height, not a twip measure of the pitch. Google lays a w:lineRule=auto line at (w:line/240) x r_face x size (measured 31 Dec on a real Google render, release p2w-probe-line20 |
| 07:02 | **reverted** | None/None | attempt 90 (31 Dec, this run): THE TABLE SPACER'S EXACT LINE IS CHARGED 1.49x BY GOOGLE, NOT 21.6%. Measured directly in Google on 303_discharge_summary (release p2w-att90-probe-31dec, suffix att90sp): before=158 line=1 rises the block under the spacer 7.90 pt (before 1:1), before=0 line=69 rises it |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>
>
>
>
>
>
>
>
>

## The txt

| | |
|:--|:--|
| Measured | **2026-12-31 04:33** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **243** (99.6%) |
| Failing at least one check | **1** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 1 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dA-13` | what line box does Google advance for a w:line=200 a | 06:32 | - | - |
| `18_dB-05` | audit the attempt 89 landing against the committed s | 06:32 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 05:22 → running · 1h 40m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 79 |
| Longest silence | **36.3 min** — from 05:40:27, after `pending.py: reading the pending gate` |
| Silences over 2 min | 8 |
| Time with no tool call | **90 min of 100 = 90%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **14 min** | `###` |
| fix - diagnose and change the engine | **6 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **1h 09m** | `#################` |
| record - attempt, handoff, class rows | **1 min** | `#` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.01 | -89.03 | **CLEAN** 42/42 - not a regression |
| `checkbox-acroform-08` | 59.75 | 0.00 | -59.75 | **CLEAN** 42/42 - not a regression |
| `601_fillable_admission_form` | 52.39 | 0.61 | -51.78 | **CLEAN** 42/42 - not a regression |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: C - new document fixing.** Google refused 0, LibreOffice refused 0 of 244, snapshot CLEAR, pending 108 (deferred, not blocking). Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 108 item(s) you can close - run pending.py and take them in its order before the class below. Stage C. 47_margins: three of the four lead-tab guards (!ctx.inColumn, p.align==0, i==0 floor) are now MEASURED to exclude 0 of 244 docxml (FINDINGS/30DEC-47_MARGINS-THREE-OF-THE-FOUR-GUARDS-EXCLUDE-NOTHING-MEASURED-30DEC-fixer.md) - do not re-run them; the only unprobed guard is tickStopTw<0 (needs the tick stop and the lead tab merged into one w:tabs). 18_displacement: the insideH three-term arm (26 solo documents, FINDINGS/30DEC-18_DISPLACEMENT-ONE-CHECK-AWAY-CENSUS-51-DOCS-30DEC-agent.md). Do not retry trHeight tuning, footer parts, or the wrap-charge family.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.

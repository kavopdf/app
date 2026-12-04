# Next run — do these in this order, nothing else first

**03 Dec 2026, agent pass.** Ten reasons were found for why fixing is slow and why classes resist.
They are not equal. Three are root cause; the rest are cheap only AFTER those three.

**The rule this file encodes: make the loop fast and truthful before making the fix good.**
A dyno that takes 50 minutes and reads the wrong number cannot tune an engine.

---

## TIER 1 — ROOT CAUSE. Do these first, in this order.

### 1.1 Land the carrier-merge cache-key patch (cheapest real win on the board)

Patch ready: `FINDINGS/carrier-merge-key.patch` (four edits, not landed).

`engine_sources()` (`corpus-convert.py:137`) hashes only
`app/src/main/java/com/kavopdf/app/engine/*.java`. `merge-anchor-carriers.py` is NOT in that
directory, so landing the merge, wiring it, or fixing it leaves every per-document key
byte-identical - `doc_fresh()` says "converted on this engine" and the merge is never offered an
already-converted document.

**The merge itself works. Measured on the current tree, direct call:**
`65_two_col_full_width_figure_caption` carriers **25 -> 1** (folded 24);
`69_two_col_legal_numbered_clauses` carriers **36 -> 1** (folded 35).

The patch adds `_merge_fingerprint()`, writes it into the key, refuses a key whose `merge` field is
missing or stale, merges inside `adopt_legacy()` before keying, and merges whatever a shard left on
disk however the JVM call ended.

**Why it is not landed:** it invalidates all 244 keys, so it owes a full corpus conversion plus
`regress.py --check`. Two open documents' page counts depend on it.

**"IT DOES NOT FIT A SLOT" IS NOT A REASON - BOTH SLICE TOOLS ACCUMULATE.** A run on 04 Dec
declined this item because *"a full-corpus re-measure is corpus-slice.py (~8 min) plus
score-slice.py to DONE (~43 min) - ~51 minutes of a 90-minute slot before a single commit can
land"*. That arithmetic is right and the conclusion is wrong. Read the tools:

* `corpus-slice.py`: *"Nothing is deleted. A document already converted is never re-converted."*
* `score-slice.py`: *"run it repeatedly until it says DONE; it deletes nothing, and it never
  re-measures a document that already has a result."*

So the 51 minutes is **spreadable across runs**, not a wall. Convert one slice this run, score a
slice, commit; the next run picks up where this one stopped. The one thing that resets it is
changing `P2W_ENGINE_SRC` between calls, which does `rm -rf DOCX DIST PRE`. Land the patch first,
then let the measurement accumulate behind it - do not let a fourth run decline this item.

---

### 1.2 Take corpus measurement OUT of the slot

`FINDING-measurement-does-not-fit-a-slot.md` already says this, and it is still not followed.

Measured: conversion **4.5-5.0 s/doc** (~17 min for 213), measure + prerender **4.6 s/doc**
(~16 min). **33-40 minutes of wall clock against a 300-second command ceiling - an eight-call
problem, not a two-call one.** The slot is 90 minutes. Measurement is half of it.

That finding's own conclusion: *"A run that wants a before/after number for an engine change should
not try to measure the corpus. It should measure the one document the change touches, with `p2w.py`
on that document, and use `regress.py --check` for the no-worse guarantee. Corpus measurement is a
background task that accumulates across several runs, not a step inside one."*

**What to do:** for an engine attempt, convert and score **only the documents the change touches**.
Leave the full-corpus pass to the baseline/gverify crons that exist for it. Two hazards, both real:
`P2W_ENGINE_SRC` must be identical in every call (it does `rm -rf DOCX DIST PRE` when the engine
stamp moves), and `gate.py --budget 250` must not be passed after the pre-fill.

**Expected effect:** an attempt drops from ~50 min to ~10 min. Four to five attempts per run instead
of one.

---

### 1.3 Stop targeting the LibreOffice proxy's out-run count

Measured this week, same three documents, both renderers:

| document | LibreOffice out-runs | Google out-runs |
|---|---:|---:|
| `marksheet-university-consolidated` | **95** | **16** |
| `eway-bill` | **86** | **67** |
| `72_bank_statement_no_rules_right_amounts` | **5** | **7** |

The proxy over-reports six-fold on marksheet and gets `72_bank`'s median sign wrong.
*"Every attempt this class has had (205-214) was tuned on the LibreOffice proxy's out-run count,
which is not the number the user sees."*

**What to do:** when working `18_displacement`, the number to move is **Google's** out-run count.
The proxy is a no-worse gate, not a target. This is why 200+ attempts landed nothing.

---

## TIER 2 — MULTIPLIERS. After Tier 1, these make every later run land more.

### 2.1 Pick classes by measured return, not by leverage

Last 20 runs, from `ATTEMPTS.json`:

| class | runs | kept | docs moved | docs/run |
|---|---:|---:|---:|---:|
| `18_displacement` | **11 (55%)** | **0** | 3 | **0.27** |
| `60_text_column_right_edge` | 7 | 0 | 7 | 1.0 |
| `t12_word_invention` | 3 | 1 | 5 | 1.67 |
| `00_page_count` | 3 | 0 | 0 | **0** |
| `45_char_accuracy` | 2 | **2** | **8** | **4.0** |

`classpick.py` values `18_displacement` at 51.8 CLEAN documents of leverage and puts it top. Its real
reachable population is **14** (see 2.2). Meanwhile `45_char_accuracy` returns 4 documents per run.

**What to do:** rank by `docs_moved / attempts` from `ATTEMPTS.json`, not by leverage. `18_displacement`
gets at most one run in five until its return moves off 0.27.

### 2.2 Report both clean numbers, always

```
clean in Google, against each document's own check set : 60
clean against the full current 47-check set            :  7
```

The gverify report already prints this honestly ("a document is clean only against its own set").
Every other report prints 60 alone, which reads as sixty finished documents.

**What to do:** print both, side by side. The gap is the real distance to done.

### 2.3 Stop quoting 51.8 leverage for `18_displacement`

122 documents fail it; **21** fail it alone; of those **7 are DejaVu-set** and Google does not carry
those faces, so the offset there is the substitute face's metrics, not the engine's pitch.
**Reachable population: 14.** The 7 to leave alone: `303_discharge_summary`,
`306_clinical_protocol_synopsis`, `320_balance_sheet_statutory`, `325_demat_holdings_statement`,
`341_shipping_manifest`, `342_packing_list`, `403_crossword_puzzle`.

---

## TIER 3 — ENGINE. Only after Tier 1, because it needs the fast truthful loop.

Google does not honour what the engine writes, and the difference is measured:

| construct | engine declares | Google charges |
|---|---|---|
| exact line box | `w:line` | **23/24 of it** (0.9583 at 14.4 / 72 / 144 pt) |
| `w:trHeight` | the declaration | **`15 * round(v/15)`** - snaps to a 0.75 pt grid |
| anchor host paragraph | 0.05 pt | **0.78 pt minimum line box** |
| page bottom at `w:pgMar=0` | 0 | **~2 pt inset** (page 841.89, flow bottom ~840.0) |

Every construct tried against this has been refuted: cell-box half-row, `hRule="exact"`, the trHeight
snap fix (0 land, 4 worse), `w:before -> w:after` (0 clean, 7 LibreOffice regressions), whole-point
quantisation, the 75-twip first-row deficit. **36 refuted findings files exist.** Read them before
proposing.

---

## TIER 4 — LEAVE ALONE

* **`350_question_paper`** - no fidelity-preserving fix exists; every 1-page variant moves the last
  line 3.75-9.25 pt.
* **`18_displacement` pitch constructs** - the trHeight snap law is proved and the fix built from it
  is refuted. The residual on the 13 is a rigid -3.8...+4.4 pt step at a table's top edge, in both
  renderers - a flow-to-table gap defect, not a pitch defect.
* **The 7 DejaVu documents** - Google does not carry those faces. Not an engine bug.
* **`FIXER-BRIEF.md` trimming** - it is 165 KB / 2,826 lines and that is real cost, but it does not
  clean a document. Do it only after Tier 1.

---

## What this agent already fixed (do not re-fix)

Nine measurement/reporting bugs, all committed: `report.py` and `classify_google.py` counting 8
page-count-refused documents as clean (68 vs 60); `corpus-convert.py` swallowing every merge
exception silently; 9 git conflict markers committed into `LAST-MESSAGE.md`; `PROGRESS.md`'s row
stale at 54 against a data 60 (twice); `gate.py` expecting 212 documents on a 244 corpus; the
refuted cell-raise finding carrying no warning; the 04 ink-collapse patch written and locally
verified; and this file.

**If you see any of those again, it is a regression, not an open task.**

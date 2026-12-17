# P2W Fixer — Run Report

**17 Dec 2026 · slot 09:00 → 09:41 IST · 41 min**

## Stage

**STAGE A — refusals zero on both renderers. Nothing else may run.**

| the two numbers that decide it | value |
|---|---:|
| Google refused (page count) | **7 of 244** |
| LibreOffice refused (page count) | **0 of 244** |

`python3 tools/p2w-bench/gverify.py --report | head -4`

    244 verified | 13 pass every check offered | 224 fail at least one | 7 refused (page count)
    current against the engine in the tree (cc26032089ec6e51): google 244 of 244, libreoffice 244 of 244
    refused (page count), both gates: google 7 of 244, libreoffice 0 of 244

## Clean count, both renderers

| | |
|---|---:|
| **Google — 13 of 244** pass every check offered | primary |
| **LibreOffice — 68** pass every check offered | secondary |
| LibreOffice refused (page count) | 0 of 244 |

The LO clean figure is what `gverify.py --matrix` prints, across the 237 rows that table covers, and the
same output stamps it `measured on 7cef7b3b4a2da27c` against a tree of `cc26032089ec6e51` — **it is stale,
and it is the only LO clean number the tools print.** The LO refusal count above is current. Google is the
number that matters and it is current.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-17 06:19** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Patches in hand

| patch | what it does | landed? |
|:--|:--|:--|
| `PATCHES/17DEC-merge-page-rules-REFUTED-ON-GOOGLE.patch` | folds a page's text-less stroke-only shapes into one anchor | **no — refuted on Google** |
| `PATCHES/17DEC-auto-scoped-plus-gated-footpart-NET-ZERO.patch` | attempt 105's two defaults plus the named `footPart` gate | **no — net zero on Google** |

Nothing landed in the engine. The tree is `cc26032089ec6e51`, the corpus is reconverted to it, and
`regress.py --check` prints **PASS**.

## Rows closed

**0 closed, 0 abandoned.** Two attempts, both built, both measured on both renderers, both reverted.

## Attempts

**112 and 113 on `00_page_count`** — `skip.py --attempt` printed `attempt 112/5`, held open because a
page-count row is the only work while a refusal stands.

1. **112 — merge page rules.** The arm `FINDINGS/16DEC-THE-IMAGES-ONLY-SHEET-SPEC-agent.md` specified and
   nobody had built. Built as written, behind `-Dp2w.mergeRules` (default off, and off is byte-identical to
   HEAD on all 244). On 041122 `wp:anchor` goes 2653 → 1393, every `<a:moveTo>` and `<a:close/>` preserved,
   49 documents change bytes and **0 of the 49 move a page in LibreOffice**. Google, through Drive, HEAD vs
   arm: **041122 12 → 12, Fillable 12 → 12, 330 2 → 2.** Page 12 still holds 15 images at identical rects,
   and the xref dump says 0 of them are shared with page 11's 665 — so the surplus is the page's lowest band
   and the merge never reaches it, because page 11 still carries all 665 and the merge fired on pages 1–5.
   The spilling shapes are **filled**, which the spec excluded by design. Refuted by the spec's own tests 1
   and 5.

2. **113 — attempt 105 finished.** Its two unlanded defaults plus the `footPart` gate the last finding
   named, engine `238d6238e4dad3f1`. Google, measured this run: `eq-matrix-05` 2 → **1**,
   `script-devanagari-heavy-08` 2 → **1**, `330` 2 → 2, `itr` 2 → 2 — and **`300_prescription_rx` 1 → 2 and
   `bank-statement-horizontal-rules-only` 1 → 2: two documents that were clean become refused.** 7 refused
   → 5 of the seven plus 2 new = **7. Net zero.** Isolated: the same two documents converted with the
   `footPart` gate removed produce byte-identical `word/document.xml` (`0170703e78e7`, `467b69f59f2a`), so
   the regression is `lineRule=auto` itself and not the gate.

**Attempt 105's "2 of 7 cleared" was a half-measurement** — it was measured on the seven refusals only,
never on a document that was already clean.

## The pipeline defect this run found

`regress.py --check` **passes** a change that creates two new Google refusals. Its docx leg scores pixels,
and a document that gains a page keeps its `share@5px`; the refusal is visible only in a Google export, and
that leg is stale (`google-leg : 80 of 244 results carry the engine in the tree`). Until the Google
page-count leg can be re-measured at corpus scale — 244 platform `upload` calls per engine commit — every
engine change to this class lands blind. That is bigger than either arm and it is tool work.

## What remains

- **7 Google refusals**, LibreOffice 0. Two of the seven are cleared by a construct that breaks two other
  documents; the property that separates them has not been looked for and it is the cheapest open question
  in the class.
- `041122` / `Fillable` / `Prakashan`: the surplus is a **filled** shape bundle on the page's lowest band,
  plus 143 and 125 real words of flow on pages 10–11. Not one sliver, not one dose.
- `pending.py` reads **152**, of which 0 are closeable by a patch.
- Stage B and Stage C are untouched, because Stage A is not zero.

## Timing

| | |
|:--|:--|
| Slot window | 09:00 → 09:41 · 41 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 1 |
| Silences over 2 min | 0 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |

Two sub-agents in the first ten minutes, three engine builds, four full-corpus conversions (244/244 each),
eleven Google renders through Drive, one commit pushed (`d53a4d338`).

`RUN.json` carried the previous run's window (08:15 → 08:45, 29 min, 4 attempts) because `round.py`
stamps the start once and this run's claim did not replace the dead record. It is re-stamped here to this
run's own window, which is the defect
`FINDINGS/RUN-WINDOW-RESETS-AND-THE-RUN-LOOKS-SHORT-11DEC-agent.md` named.

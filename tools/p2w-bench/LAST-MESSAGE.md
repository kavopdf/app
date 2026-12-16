slot 00:17 → running IST

**STAGE A. Google refused 9 of 244, LibreOffice refused 0 of 244 — and both numbers are now measured on the engine in the tree for the first time.**

That is what this run changed. The nine Google refusals were stamped `7cef7b3b4a2da27c` from 15 Dec 16:01–16:22, and two engine commits landed after that (`aa50d6120`, `88337c44c`). A `page_count_refused` record carries no `checks` and no docxml hash, so `gverify --report`'s "current" test had nothing to compare and reported them as current. Every stage-A decision was resting on a number from a dead engine.

I rebuilt the corpus at the tree engine (244 of 244, `19282927258e6ed6`), uploaded each of the nine once, had Drive render it, and fed each export back through `gverify.py --collect` so the refusal is recorded by the tool that owns the number — with the engine stamp, the docxml hash and the extra-page census.

**All nine still refuse, at the same page counts.** The count did not move. What moved is that it is now a fact about this tree rather than about the last one.

| | Google | LibreOffice |
|---|---:|---:|
| pass every check offered | **13 of 244** | **68 of 244** |
| refused (page count) | **9 of 244** | **0 of 244** |

**Patches in hand: 0. Landed: 0. Engine attempts: 0. Rows closed: 0.** One measurement commit landed — `35b3183d2` — plus `FINDINGS/THE-NINE-REFUSALS-RE-MEASURED-ON-THE-TREE-ENGINE-17DEC-relay.md` and `PAGE-COUNT-REFUSALS.json`. `regress.py --check` PASS on the full corpus, `google-safe` PASS, 243 of 243 scored.

**Why no engine change.** I checked each arm the notes call open against the notes before writing anything, and three of the four closed on evidence I gathered in this run rather than on reasoning:

- **Body-level anchored box as a run (C1)** — dead on a census. The built corpus has **0 anchor-only paragraphs in all nine** (041122: 1263 paragraphs, 2653 drawings, 0 anchor-only). `corpus-convert.py:457 _merge_carriers` already folded them.
- **`p2w.pitchinline` (A5)** — it sets `w:before="0"` and moves the whole pitch into `w:line`. Where `w:before` *is* the pitch — a hairline line box under a large gap — Google then lays one natural line where the page drew 34 pt. Corpus census: **72 documents** carry a hairline box under a `before` above 200 tw, 900 such paragraphs in `416_many_tiny_pages` alone. Unscoped that is a collapse, not a tightening.
- **The empty-surplus-sheet arm** — closed for 330 and itr, and not the arm for the forms, for a reason I got wrong first and a second agent corrected: their twelfth sheet holds 0 text-layer words because its words sit inside rasterised `wps:txbx` text boxes, and its "15 images" are rasterised vector shapes (`gverify.py:456` counts image XObjects; Google exports an anchored shape as one). Of 2653 anchors in 041122 only **one** is a real picture. A page's shapes are welded into one paragraph (`pageBody()`, `DocxWriter.java:3474-3476`), 646 of them in the largest, so p12 is the tail of source page 9's 680-anchor bundle that would not fit on p11 — and Google p3's "99 words" is the same counting artefact (97 flow words + 720 words inside 124 text boxes = 817, against LibreOffice's 819). 041122 and Fillable are not one line from 9: p10 is flow overflow, p11-p12 are one indivisible bundle.
- **Reader-side fragment merge** — live target confirmed (eq-matrix-05's 38 `w:line="13" exact` boxes, script-devanagari-heavy-08's 32), but the fragment carries its own `w:ind` (eq-matrix's bracket pair sits at `w:ind w:left="5671"`), so a plain paragraph merge moves it. Its own spec leaves the blast radius open. Not a one-build change.

**The measured next arm for 300_prescription_rx**, which is now line-by-line evidence rather than a hypothesis: the `Rx` → medicine-table gap is **90.1 pt in Google against the source's 43.2 pt — +46.9 pt, one gap, 59 % of the 79.1 pt that pushes the footer onto page 2.** It is present in LibreOffice too (~+37 pt), so it is a defect both renderers share and cannot be traded LO for Google. The engine's own `-Dp2w.debugFlow=1` on this page reads `flowTw=16071 budgetTw=16836`, `AUTOPAGE exact=16002 google=18753 extra=2751`, `FOOTERGAP grow=1535 gave=0` — the per-page rewrite already fires, the abandon test keeps it, and the page still spills by 79 pt. The small-mark half of the old defect 2 is already in the tree (`<w:rPr><w:sz w:val="2"/></w:rPr>` on both empty gap paragraphs) and 300 still refuses, so the remaining Google-only height is not the paragraph mark.

**What remains:** 9 Google page-count refusals, 0 LibreOffice ones, and 158 pending rows behind them. Stage A is the only legal work until both read 0.

Run took **16 minutes**.

## The txt

| | |
|:--|:--|
| Measured | **1.3 h ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `pageExplore-01` | read FIXER-BRIEF and the 16DEC arm findings and retu | 00:34 | - | - |
| `pageExplore-02` | explain 041122's 665-image sheet and the early break | 00:37 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 00:17 → running · 20 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 36 |
| Longest silence | **12.7 min** — from 00:20:33, after `corpus-slice: 228 of 228 converted` |
| Silences over 2 min | 2 |
| Time with no tool call | **16 min of 20 = 81%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **5 min** | `#################` |
| build - compiling the engine | **1 min** | `#####` |

### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **5 min** | `#################` |
| build - compiling the engine | **1 min** | `#####` |

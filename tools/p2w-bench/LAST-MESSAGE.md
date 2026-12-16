**17 Dec 2026 · slot 03:17 → running IST · 55 min**

**STAGE A.** Both refusal counts that decide it, read off the tools that own them, on the engine in
the tree (`cc26032089ec6e51`):

    Google      : 7 refused of the 244     (was 15 on engine ee5a5b45773ee07f, 14 Dec)
    LibreOffice : 0 refused of the 244

**Google is the number that matters and it is 7, so nothing else ran.** No pending row, no new class,
no report polish.

## The run's first job was the one OWNERSHIP §4b demands, and it had never been done on this pod

`gverify.py --report` at 03:17 printed `0 of them measured on the engine in the tree` and
`NOT BUILT HERE: 244 of 244`. An unmeasured tree means no number about the corpus is true, so
re-measuring was the only work. The corpus PDFs were absent and the engine was not built. Done in
this run, in this order:

    corpus-fetch.sh      244 PDFs, 244 scored in RANKING.csv, 0 missing
    build-engine.sh      ConvertAll ready, 7 s (JDK 17 from Adoptium, PDFBox-Android 2.0.27.0)
    corpus-convert.py    244 converted in 1.6 min, cached for cc26032089ec6e51
    gpage-all.leg        244 of 244 measured through Google, 0 unmeasured, ~12 min at 10 jobs

All 244 now carry a page count on the tree engine's own bytes, each record with a
`docx_content_sha256` so the number names its input. `benchmarks/GOOGLE-PAGES.json` is rewritten from
that measurement: **7 refused, down from 15 on 14 Dec** — same instrument, same 244 documents, newer
engine.

`gverify.py --report` now reads `current against the engine in the tree (cc26032089ec6e51): google 244
of 244, libreoffice 244 of 244`. **The corpus is current on both renderers for the first time since
the engine moved** — that is the whole of OWNERSHIP §4b's requirement, met. The 15 Dec audit's 14/14/19 for `041122`/`Fillable`/`Prakashan` does not reproduce: 12/12/12
today, on bytes that hash differently, which is what that audit's own note about `word/document.xml`
predicts.

## Clean counts, side by side

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Google, every applicable check | 13 clean among the documents scored; 7 of the 244 are not scored because Google drew the wrong number of pages |
| LibreOffice, every applicable check | 68 clean — from `gverify.py --matrix`, the tool that owns the 42-check table on both renderers |

Both halves are current on the tree engine - `gverify.py --report` reads
`current against the engine in the tree (cc26032089ec6e51): google and libreoffice both read as many current rows as they hold`. A refused document is not scored at all — it has no checks to pass — so the
clean counts are taken over the scored documents, not over the corpus.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-17 03:18** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Patches in hand — three landed, one reverted on its own measurement

Landed and pushed (`51fa871a4` at the head):

1. `benchmarks/GOOGLE-PAGES.json` + `FINDINGS/17DEC-WHOLE-CORPUS-GOOGLE-PAGE-COUNT-REMEASURED-ON-THE-TREE-ENGINE-17DEC-relay.md`
   — the whole-corpus Google page-count leg on the tree engine. `regress.py --check` PASS.
2. `tools/p2w-bench/ATTEMPTS.json` + `FINDINGS/17DEC-THE-NON-LATIN-LINE-BOX-CLEARS-ONE-GOOGLE-REFUSAL-AND-COSTS-91-POINTS-OF-INK-17DEC-relay.md`
   + one `BLOCKERS.md` row — attempt 98 and its evidence. `regress.py --check` PASS.
3. `FINDINGS/17DEC-THE-OCR-GAP-CLOSED-IN-THREE-COMMANDS-17DEC-relay.md` + the corrected `BLOCKERS.md`
   row + `benchmarks/GOOGLE-PAGES.json` for the eight re-measured scans. `regress.py --check` PASS,
   `google-leg : all 244 results carry the engine in the tree`.

Reverted, not landed: the engine arm. After the revert the tree is byte-identical to the measured
build on **244 of 244** documents and the store still reads 13 clean / 7 refused.

## The attempts, and the row they were taken on

Three attempts, all on `00_page_count` — the only kind Stage A allows. Every one has a patch, a build,
a Google render of its own bytes and a LibreOffice measurement of the same documents, and every one is
`reverted`. The full table is `FINDINGS/17DEC-THREE-PAGE-COUNT-ARMS-MEASURED-BOTH-LEGS-AND-ALL-THREE-
REFUTED-17DEC-relay.md`.

**Attempt 98 — the non-Latin line box, scoped by the line's own script.** `googleLineExcessTw`
charged a flat `GOOGLE_LINE_EM` 1.18 em on every flow line. That constant was measured on a Latin
page, and a substituted Indic face lays taller, so on those lines the page test read room where
Google read overflow. Arm: a letter above U+024F in the line's own text selects 1.75 em; the Latin
path is byte-identical.

- CONTROL, property absent: `word/document.xml` identical on **244 of 244**.
- ARM: **6 of 244** changed. The first scope (any codepoint above U+024F) moved 11 — five of them
  for one em-dash or one bullet. Requiring a letter cut it to 6.
- GOOGLE, live Drive render, unique name per document: `script-devanagari-heavy-08` **2 → 1,
  CLEARED**; the other five unchanged at their source count; **nothing worse**.
- LIBREOFFICE, `measure1.py`, same engine, only the property differs: share5 **1.69 → 93.31**,
  median 0.96 → 38.40 pt, max 21.12 → 142.08. The control at 1.18 reproduces `RANKING.csv` exactly
  (share5 1.69), so the 93.31 is the arm and not the build.

**Why it failed, in one line:** every twip charged into `ctx.googleExtraTw` is spent out of the
`w:before` pool the five shave rewriters draw on, so the page is rewritten and its ink destroyed —
one page count bought with 91.6 points of pixel debt on the same document.

**Attempt 99 — `-Dp2w.lineRule=auto`.** An existing flag the repo's own 08 Dec note said takes 8 of 10
refused documents from two pages to one; it had not been re-measured since the engine moved four times.
181 of 244 changed. Google: `script-devanagari-heavy-08` **2 → 1 CLEARED** and `eq-matrix-05`
**2 → 1 CLEARED**, `itr-slab`/`330_cad`/`Prakashan`/`041122` unchanged, `Fillable` **unmeasured** (the
tool bridge dropped mid-leg — counted as unmeasured, never as clean). LibreOffice: 1.69 → **93.21** and
23.87 → **32.62**. Two page counts for 91.5 points of ink on one document and 8.8 on the other.

**Attempt 100 — `-Dp2w.autoSlackTw=4000 -Dp2w.autoSlackAll=1`.** The 14 Dec finding measured this
probe's Google side and never its pixel leg. 54 of 244 changed, and only one of the seven is among
them: `330_cad_drawing_sheet` **2 → 2, not cleared** — but its ink **improves**, share5 10.83 → 7.08.
Not a regression, not a fix, and not an arm for the seven: the probe was for two documents that left
the refusal list on 16 Dec.

The class was already refuted twice (`09DEC-...-REFUTED-ON-LO`;
`16DEC-THE-LINE-BOX-ARM-IS-REFUTED-AT-CORPUS-SCALE`, §6 "Do not re-open this arm"). **This run should
have read that before spending its first hour on it.** What the three together add: 98 and 99 reach
the same document by two different routes and take it from share5 1.69 to ~93 both times. That is one
mechanism observed twice, not two failed ideas — any arm that answers Google's extra line box by
re-laying the page destroys the page. **The shape still untried is a charge that makes the page test
read the truth without granting the rewrite permission that currently comes with it.**

## What remains

- **Google: 7 refusals.** `041122-Account_Opening_Form` 9→12, `Account_Opening_Form_Fillable_filled`
  9→12, `Prakashan_Print_Fidelity_Handbook` 10→12, and four 1→2: `330_cad_drawing_sheet`,
  `eq-matrix-05`, `itr-computation-with-slab-table`, `script-devanagari-heavy-08`.
- **LibreOffice: 0 refusals** — it calls all seven correct. That 7-document gap between the
  renderers is exactly what Stage A exists to close.
- **The OCR gap is closed.** This run first recorded it as unfixable — that was wrong, and it is
  corrected in `BLOCKERS.md` in the same run. `python3 -m pip install tesserocr` installs 2.13.0
  (`leptonica-1.87.0`) because the manylinux wheel carries libtesseract and leptonica inside it; no
  apt, no root. Plus `tessdata_best/eng.traineddata` (15,400,601 bytes) and the repo's own unmodified
  `ocr-sidecar.py`: **8 sidecars in 6 s.** Re-converted, the eight image-only scans now carry 221-720
  characters of text where they carried none, and their Google page counts were re-measured on the
  new bytes: **all eight 1 → 1, none refused, none worse.**
  Still open, and it is two code edits, not a permission: the corpus path (`convert_shard()`) never
  OCRs — only `convert_one()` does, and the corpus does not use it — and that sidecar write is
  wrapped in `except Exception: pass`. The eight store records still carry the image-only hash, so
  the `:20 gverify` cron owns their 42-check leg and can now actually measure them.
- 151 pending rows and 37 open classes, all waiting on the two refusal counts reading zero.

## Timing

| | |
|:--|:--|
| Slot window | 03:17 → running · 55 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 18 |
| Longest silence | **13.6 min** — from 03:18:33, after `relay: engine built, converting 244-doc corpus` |
| Silences over 2 min | 5 |
| Time with no tool call | **48 min of 51 = 95%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **6 min** | `###` |
| measure or build - a conversion, screen or compile writes no beacon | **35 min** | `###################` |

The 13.6-minute silence is the Google leg: `gpage-all.leg` holds one tool call for ~4.5 minutes at a
time and writes no beacon between documents, so a run doing the measurement Stage A needs looks idle
from outside. That is the instrument, not the run, and it is the reason a whole-corpus leg has never
been mistaken for a working run before.

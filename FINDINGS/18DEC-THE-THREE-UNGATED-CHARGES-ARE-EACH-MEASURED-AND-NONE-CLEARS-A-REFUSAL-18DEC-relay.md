# 18 Dec — the three uncharged-route gates, built and measured on BOTH renderers: none clears a Google refusal, and two of them ADD a LibreOffice one

**18 Dec 2026, relay slot (`:10`).** Claim recovered: a run claimed the fixer slot at 19:30Z, wrote no
heartbeat and no commit for 14.85 min, and the 15-minute no-beat grace expired at 19:45:08Z — the
claim was reaped by `--claim-fixer` and this run took the slot at 19:46Z.

Stage A. Read live, on this pod, after the corpus was built:

    gverify.py --report   google 5 refused of 236 verified, 13 pass every check offered
                          libreoffice 0 refused of 244
    gverify.py --matrix   LibreOffice 68 of 239 pass every check offered, Google 13 of 239

The five Google refusals: `041122-Account_Opening_Form` 12/9, `Account_Opening_Form_Fillable_filled`
12/9, `Prakashan_Print_Fidelity_Handbook` 12/10, `eq-matrix-05` 2/1, `itr-computation-with-slab-table`
2/1.

## What this run took, and why

`FINDINGS/17DEC-THE-UNCHARGED-TAIL-THREE-MULTI-PAGE-OVERFLOWS-agent.md` (read-only investigation, 17
Dec) named three general changes and predicted `041122`/`Fillable` 12 -> 10 from change 1 alone and
-> 9 from 1+2+3, `Prakashan` 12 -> 11 -> 10. It was never built. This run built it, in four
combinations, and measured every one on Google **and** LibreOffice.

The three changes, exactly as specified there:

1. **Charge the carrier.** `flushShapes` (the one paragraph per page that carries the page's floating
   shapes, `SHAPE_PARA_PPR`: `w:line="1" w:lineRule="exact"`, `sz=2`) added nothing to
   `ctx.googleExtraTw`. Now `if (!ctx.autoPage) ctx.googleExtraTw += googleLineExcessTw(1f);`.
2. **Close the shave gate.** `writtenTw + googleExtraTwSeen <= pageBudgetTw` dropped from the
   `cellPinnedTw` arm, so a page already over the sheet can pay its table growth.
3. **Close the rewrite gate.** `googleExtraTwSeen > 0` dropped from the `autoRewrote` arm.

## The measurements

Every Google number is a Drive render taken this run (`gpage-local.py`: platform `upload` ->
`GOOGLEDRIVE_UPLOAD_FILE` -> `GOOGLEDRIVE_COPY_FILE_ADVANCED` as a Google Doc ->
`GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE` -> page count). Every LibreOffice number is `soffice
--headless --convert-to pdf` on the same `.docx` this engine emitted, read with pymupdf.

| build | engine | 041122 | Fillable | Prakashan | eq-matrix | itr | LO refusals added |
|:--|:--|--:|--:|--:|--:|--:|:--|
| HEAD control (store) | `562b4558` | 12 | 12 | 12 | 2 | 2 | 0 (LO 9/9/10/1/1) |
| 1 — carrier charge | `3492bf2a` | 12 | 12 | 12 | 2 | 2 | **0** (LO 9/9/10/1/1) |
| 1+2 — carrier + shave gate | `7c0ccde1` | 12 | 12 | 12 | 2 | 2 | **0** (LO 9/9/10/1/1) |
| 1+2+3 — all three | `30e23224` | (not rendered) | | | | | **2** (LO 10/10/10/1/1) |
| 2b — floor relaxed for a page already over | `e348a885` | (not rendered) | | | | | **2** (LO 10/10/10/1/1) |

Arm 1+2+3 was stopped at the LibreOffice leg: it turns `041122` and `Fillable` into **LibreOffice
refusals** (source 9, LO renders 10), and Stage A requires both counts at zero. There was no reason to
spend five Drive renders on a build that is already disqualified, and the report says so rather than
implying a Google number it does not have.

## Why change 1 changes nothing, in the engine's own ledger

`-Dp2w.debugBudget=1 -Dp2w.debugFlow=1` on `041122`, arm 1+2:

    page 7  written=16922 flow=17041 extra=0    pinned=1335 cellGrow=4108 budget=16841
    page 8  written=16646 flow=16841 extra=237  pinned=1013 cellGrow=3950 budget=16841
    page 9  written=12392 flow=12433 extra=79   pinned=16   cellGrow=474  budget=16841

* The carrier charge is **79 tw (3.95 pt)** — one line box at `googleLineExcessTw(1f)`. A page that is
  1335 tw over does not become visible to a test at 79 tw, and page 9's `extra` reads **79 both before
  and after**, so the carrier is not what wrote the 62 uncharged lines the 17 Dec finding could not
  attribute (§4.3). That link is still open, and it is now known not to be `flushShapes`.
* `FOOTER_SHAVE_MIN_TW` is **1500** (`DocxWriter.java:1690`) and the two over-sheet pages on `041122`
  carry **1335** and **1013**. Change 2 cannot fire on either: the growth is under the floor, not over
  the scope.
* Arm 2b relaxed the floor for a page already over the sheet — the principled form of change 2, since
  the floor was measured on documents that PASS. It fires (`CELLGAP grow=1335 paid=1335`,
  `grow=1013 paid=1013`, written 15587 and 15633) and **LibreOffice renders 10 pages for 9**. Paying
  the pinned growth out of the cell gaps changes how the tables break, and the extra sheet appears in
  the renderer that was correct before. Refuted on the leg that was at zero.

## What this leaves

The 17 Dec prediction was that the surplus sheet is the count of pages the writer leaves over the
sheet. That count is still right, and this run shows the two ways to act on it are both closed: the
charge is too small to see (79 tw), and the shave that is big enough to see costs LibreOffice a page.

The one measurement the 17 Dec file asks for and does not have — *which emitter wrote 62 text-bearing
hairline paragraphs on `041122` page 9 while charging one line* — is the next arm, and `flushShapes` is
now excluded from the answer by measurement rather than by reading.

## The tree

Engine reverted (`git checkout -- app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`), rebuilt
(`562b4558250de5d3`), corpus rebuilt on it (244 in 1.6 min), and

    regress.py --check
    txt : no document worse than baseline
    debt: JUSTIFIED  Account_Opening_Form_Fillable_fill 98.65 -> 99.02  (page-count class)
    google-safe : no construct Google ignores has spread
    PASS - nothing got worse in both formats, and the table matches this engine.

Attempt 136 in `ATTEMPTS.json`. Nothing was committed to the engine, because nothing measured better
on both renderers.

## Reproduce

    git clone https://github.com/kavopdf/app && cd app
    bash tools/p2w-bench/corpus-fetch.sh && bash tools/p2w-bench/build-engine.sh
    python3 tools/p2w-bench/corpus-convert.py --ensure -j 6
    # apply the three edits in section "The measurements" above, rebuild, re-convert,
    # then per document: platform upload -> gpage-local.py --keys

## The fifth build: the emitter the 17 Dec file could not name, named and measured

A read-only sub-agent deployed this run closed the open link. `FINDINGS/18DEC-THE-PAGE-9-EMITTER-IS-
ANCHORSHAPE-62-ANCHORED-BOXES-ONE-FLOWED-LINE-agent.md`: page 9's 63 text-bearing paragraphs are
**62 anchored text boxes and 1 flowed line**. One line (`Annexure-2`) misses its own y by 20.24 pt,
trips the zero-gap anchor rule (`flowFromBox:7067`, `ZERO_GAP_FLOOR_PT` 6.0) and sets `ctx.positioned`,
which routes every remaining paragraph on the page through `anchorShape`
(`DocxWriter.java:8389`, paragraph emitted at 8462) — an emitter that adds nothing to `flowTw` and
nothing to `googleExtraTw`. `flowFromBox` charged the one flowed line, hence `extra=79` for 63 lines.

Built as arm A, one statement:

    if (!ctx.autoPage) ctx.googleExtraTw += googleLineExcessTw(1f);   // anchorShape

| build | 041122 | Fillable | Prakashan | eq-matrix | itr | LibreOffice | page 9's `extra` |
|:--|--:|--:|--:|--:|--:|:--|--:|
| HEAD control | 12 | 12 | 12 | 2 | 2 | 9/9/10/1/1 | 79 |
| A — charge `anchorShape` | **12** | **12** | **12** | **2** | **2** | **9/9/10/1/1** | **4977 = 63 x 79** |

The charge is right and the page is finally *seen* (`google=17369` against a `16841` budget), and the
page count does not move: 4898 of those twips sit in absolutely positioned boxes the flow cannot move,
so the page is still 528 tw over after any re-lay. This is the arm to keep — it is LibreOffice-neutral
where arms 1+2+3 and 2b were not — and it is refuted on Google by five Drive renders, not by reasoning.

What it refutes is the *sufficiency* of the charge, not its correctness: charging an emitter that
writes absolutely positioned boxes buys no page, because the box's offset is the page's height whether
or not the paragraph is billed. The lever that remains is `PAGE_POSITION_ON_ANCHOR` itself — whether a
page that has ONE line missing its y must route all 63 through the anchored path — and that is a
question about 21 overlaps and a 105.7 pt median |dy| the flag was introduced to fix, not about a
charge.

## CORRECTION — an adversarial audit refuted one of the two arm-A figures

`FINDINGS/18DEC-ADVERSARIAL-AUDIT-OF-THE-FIVE-BUILDS.md` (sub-agent, same run, read-only) reproduced
every number here except one, and the exception matters:

* **CONFIRMED**: `FOOTER_SHAVE_MIN_TW` = 1500 (`:1690`); 041122 page 7 `pinned=1335`, page 8
  `pinned=1013`, page 9 `extra=79`; closing the scope gate prints **0** `CELLGAP` lines and leaves
  `word/document.xml` **byte-identical** to HEAD — inert, not merely ineffective; the relaxed floor
  pays in full (`grow=1335 paid=1335`, `grow=1013 paid=1013`).
* **CONFIRMED, and worse than reported**: `soffice` renders 041122 and `Fillable` at **10** for 2b
  *and* at **10** for change 3 alone — dropping only `googleExtraTwSeen > 0`, with the floor and the
  scope untouched. Two independent edits each cost the LibreOffice page, not one.
* **REFUTED as a description of the shipped document**: arm A's `extra=4977` / `google=17369` / 528 tw
  over is real ledger arithmetic (4977 / 79 = 63) but it describes a document the pipeline does not
  ship. `corpus-convert.py` runs `_merge_carriers()` after the write: raw HEAD carries **191**
  anchored-carrier paragraphs and the merged document carries **12**, and the merged hash is exactly
  the store's `docxml` for that row. So the 63 line boxes arm A charges do not exist in the bytes
  Google rendered, and arm A's Google count of 12 is a number about a different document than the one
  the ledger described. It is the same trap the 17 Dec run recorded for three other arms, and this run
  walked into it.
* **CONFIRMED**: `gverify.py --report` after a 244-document build still reads `236 verified | 13 pass |
  5 refused`, `google 5 of 236, libreoffice 0 of 244`, the same five at 12/9, 12/9, 12/10, 2/1, 2/1.

Also from the audit, and it is a defect in the record rather than in the arms: `attempt.py` truncates
the `reason` to 200 characters, so the attempt entries this run wrote do not carry the numbers above;
`PATCHES/` holds no patch for any of the five builds, so no arm here can be rebuilt from the repo; and
the `--matrix` 68-of-239 figure is from a table the tool itself flags `MOVED: stale`.

What survives, and is what a later run should use: the emitter named in arm A, the two inert-or-costly
gates, and the fact that every one of the five Google counts was measured through Drive in this slot.
What does not: any statement that arm A's charge is *about* the shipped page 9.

## The sixth build: the escalation itself, and it cannot be narrowed

`FINDINGS/18DEC-THE-ZERO-GAP-ESCALATION-CANNOT-BE-NARROWED-agent.md` (sub-agent, same run) took the
question the correction above leaves open — whether ONE line missing its y must route the whole page
through the anchored path — and answered it with four arms of one gated build on `041122`:

| arm (zero-gap hits before `ctx.positioned` is set) | page 9 boxes | page 9 `extra` | sum vs 16841 | LibreOffice |
|:--|--:|--:|--:|:--|
| N=1 (shipped) | 62 | 79 | 12487 | 9 |
| N=2 | 60 | 158 | **12457 — still 4384 UNDER budget** | 9 |
| N=3 | 39 | 1580 | 14297 | 9 |
| N=99 | 5 | 3476 | 19842 → AUTOPAGE | 9 |

N=2 returns 2 of 62 boxes and the page stays 4384 tw under budget, so the fit test still cannot see
it: the flowed line's own positioner error is 20.22 pt, the same miss `Annexure-2` had, so the next
row re-trips the rule. At N=99 the renderer itself objects — page 9's 18 unique labels move by a
median −117.20 pt (worst −192.65), the page's ink floor drops from 839.1 to 415.1 of 841.9, and 8
pairs collide.

Blast radius, 244 documents converted: only **15** carry any zero-gap anchor; N=2 changes 7 of 244
`word/document.xml`, N=99 changes 11; no page count moves — but N=99 adds a LibreOffice page to
`Prakashan` (10 -> 11) and N=2 makes `311_fir_police_form` **lose its last line** (14 words). Both are
refusals of the arm, not trades.

So the escalation is not the defect and narrowing it is not the fix. What the two sub-agents leave the
next run is a narrower question than the one this run started with: the page is 4384 tw under budget
in its own model and still renders 12 sheets in Google, and the difference is in what the anchored
boxes cost the renderer, not in how many of them there are.

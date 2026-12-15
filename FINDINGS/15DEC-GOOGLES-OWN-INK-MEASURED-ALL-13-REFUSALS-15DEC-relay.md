# GOOGLE'S OWN INK, MEASURED — all 13 refusals, on the tree engine, twice for three of them

**15 Dec 2026 · relay fixer slot (claim 03:47Z) · STAGE A · `[page-count]` rows · engine in tree
`877bcc93804498a0` · nothing landed on the engine · one measurement made, one instrument added**

The 16 Dec per-page audit says, in its own words, that "**Google's own ink is not measurable from
this pod**", and every page-count finding since 10 Dec has reasoned from the LibreOffice render for
that reason. **That sentence is false and it has been shaping arms for five days.** `gpage.py`
exports the Google-rendered PDF and leaves it at `/scratch/work/gpage-<suffix>-<stem>.pdf`. That
file is Google's layout: its page count, its per-page ink, its line positions. This run measured it
for all 13 refusals.

## The numbers, read from the tools in this clone

```
round.py --phase                     : fix          round.py --status: round 1 of 3, 243 of 244 scored
gverify.py --report                  : 244 verified | 13 pass every check offered | 218 fail at least one
                                                     | 13 refused (page count)
                                       on the engine in the tree (877bcc93804498a0):
                                       google 244 of 244, libreoffice 244 of 244
                                       refused (page count), both gates: google 13 of 244, libreoffice 5 of 244
gverify.py --matrix                  : LibreOffice 68 of 231 | Google Docs 13 of 231
pending.py                           : PENDING (246) - 222 closeable, 9 blocked on a Google measurement
classpick.py                         : refused, PENDING FIRST
```

Both refusal counts are above zero, so STAGE A is the only work and `[page-count]` the only row.
The slot was held by a claim 79.8 minutes old with a 61.5-minute-old heartbeat against
`CLAIM_STALE_MIN["fixer"] = 45`: dead, recovered by `round.py --claim-fixer` (archived to
`RUN-HISTORY.json`, "ran 18 min").

## What was run

* `corpus-fetch.sh`: 244 PDFs, 244 scored in RANKING.csv, 0 missing.
* `build-engine.sh`: forced rebuild (a fresh clone's `out/` is committed and `find -newer` calls it
  current, so the engine was recompiled from source — 8 s).
* 13 refusals converted with `ConvertOne`; `-Dp2w.debugBudget=1 -Dp2w.debugFlow=1` for the model's
  own numbers.
* Release `p2w-head-15dec-relay-a`, 13 `.docx` assets, rendered through Drive by `gpage.py` under
  suffix `arma` (13 of 13 measured, provenance hash per document), and again under `armb` for the
  three whose store count looked wrong.

## THE TABLE — Google's own render against the engine's judged height

`gink.py --suffix arma --model-dir <ConvertOne logs>` prints this. Ink is the lowest mark on the
page in points from its top, over text, drawings and images (a drawing covering > 90 % of the page
is excluded — the Account forms paint a full-page background).

| document | source | Google | model (pt) | room (pt) | Google ink per page (pt) |
|---|---:|---:|---:|---:|---|
| 041122-Account_Opening_Form | 9 | **14** | – | – | 817.3 817.9 826.9 583.5 839.8 819.5 826.2 745.4 789.0 800.7 800.5 122.0 794.5 839.8 |
| Account_Opening_Form_Fillable_filled | 9 | **14** | – | – | identical to the line above |
| Prakashan_Print_Fidelity_Handbook | 10 | **19** | – | – | 636.6 759.4 799.6 756.0 827.8 478.4 827.8 827.8 833.2 827.8 799.6 827.8 835.7 773.5 821.2 134.6 716.3 582.0 827.8 |
| 59_landscape_mixed_portrait | 2 | 3 | – | – | 810.9 547.3 13.4 |
| 300_prescription_rx | 1 | 2 | 820.0 | +22.0 | 836.4 / 692.1 |
| 330_cad_drawing_sheet | 1 | 2 | 567.5 | +28.4 | 588.3 / 582.6 |
| 363_warranty_card | 1 | 2 | 778.0 | +64.0 | **439.8** / 442.2 |
| bus-timetable-station-left-times-right | 1 | 2 | 658.8 | +183.2 | 820.9 / 114.3 |
| eq-matrix-05 | 1 | 2 | 339.9 | +502.1 | **484.0** / 497.2 |
| itr-computation-with-slab-table | 1 | 2 | 802.5 | +39.5 | 831.1 / 107.6 |
| price-list-2col-dense-right-aligned | 1 | 2 | 726.7 | +115.3 | 828.2 / 135.9 |
| price-list-right-aligned-amounts | 1 | 2 | 760.0 | +82.0 | 831.6 / 199.0 |
| script-devanagari-heavy-08 | 1 | 2 | 573.0 | +268.9 | 813.0 / 83.6 |

`model` is the engine's judged height for the page (`AUTOPAGE-FINAL spacing=` / 20); `room` is
`page height − model`, the slack the model believes it has. **Every one of the 13 renders past the
paper while the model claims room on the sheet.**

## TWO MECHANISMS, AND THEY ARE NOT THE SAME DEFECT

**M1 — the page is genuinely over-full and the last chunk spills (7 documents).** Google's ink on
page 1 sits 3–28 pt from the paper edge and the remainder goes over: `300` 836.4 of 842,
`itr` 831.1, `price-list-right` 831.6, `price-list-2col` 828.2, `bus-timetable` 820.9,
`script-devanagari` 813.0, `330` 588.3 of 596. For these the question is arithmetic — how many
points must come out of the page — and the answer is small: `300` needs 23 pt (its page 2 carries
two footer lines and the signature image that travelled with their anchor), `itr` needs ~14 pt.

**M2 — the page breaks at half height and Google lays the same content about twice as tall
(2 documents).** `363_warranty_card`: page 1 ink **439.8** while the source draws that page to
785.5, and page 2 ends at 442.2. `eq-matrix-05`: page 1 ink **484.0**, page 2 ends at 497.2, and
the source draws the whole page to 496.8 — 88 of the document's 173 words are on page 2. Every row
of both documents carries `w:cantSplit`, so a row that does not fit the remaining space moves
whole: that is the half-empty page. But **removing `cantSplit` would not close either refusal** —
the content does not fit the sheet in Google at any break position (363's 161 words spend 882 pt in
Google against 785.5 in the source), so it would still be 2 pages with the break in a different
place. Both need Google's layout to be *shorter*, not rearranged.

**M3 — the multi-page forms (3 documents).** `041122` and `Fillable` are the same body: 9 source
sheets → **14** in Google, with sheets 4 and 5 carrying 0 and 0 words (one ink mark each), sheet 12
ending at 122.0 and sheet 14 at 839.8. `Prakashan` 10 → **19**, five of its sheets carrying no
words at all. These are empty and near-empty sheets, not overflow: the geometry is being emitted
across more sheets than the source has, which is the multi-sheet class the brief warns not to
apply single-sheet constructs to.

## THE STORE IS WRONG ABOUT THREE OF THEM, AND THIS SETTLES IT

`benchmarks/gverify/*.json` records `041122` = **12**, `Fillable` = **12**, `Prakashan` = **13**,
all stamped `engine: 877bcc93804498a0` via `restamp_proof: "every zip entry of this document's
.docx is identical between 1f222952ba07cfbe and 877bcc93804498a0"`.
`FINDINGS/16DEC-PAGE-COUNT-ARMS-...` flagged the contradiction ("12/12/13 vs 14/14/19 — two 14 Dec
runs — **UNVERIFIED**") and could not settle it.

Measured today, twice, on the tree's own bytes:

```
arma  041122 14   Prakashan 19   Fillable 14        (provenance: docx_content_sha256 per document)
armb  041122 14   Prakashan 19   Fillable 14        (same tag, different suffix, fresh upload+export)
```

and the build is the tree's build: the 8 of the 13 that are already in the corpus cache compare
**byte-identical by content hash** (`300`, `330`, `363`, `Prakashan`, `bus-timetable`, `itr`,
`price-list-2col`, `script-devanagari`), the rest were converted in this run by the same binary.

So Google answers 14/14/19 for these bytes, reproducibly, and the store holds 12/12/13. The
likely origin is named in the brief itself: `refresh-google.py` resolves a stem with
`fs[0]` in a staging folder that is never emptied, and the 13 Dec finding records three builds
reporting the same counts because all three round trips exported the FIRST upload. `gpage.py`
exists to stop exactly that. **The store's three numbers are the known-bad measurement, not a
second opinion**, and the effect on Stage A is bounded: all three are refused either way, so the
refusal *count* is unaffected — only how far over they are (3, 3 and 6 sheets more than the store
claims). Nothing in the store was edited by this run: a verdict is replaced by a measurement made
through the tool that owns it, not by hand.

## The instrument this run added

`tools/p2w-bench/gink.py` — takes the exports `gpage.py` leaves behind plus the `ConvertOne` debug
logs, and prints Google's page count, Google's per-page ink and the engine's judged height side by
side. It prints no "total height" column and the reason is in the code: the first two forms of that
column were both wrong on real documents (charging every page but the last its full paper read
1534 pt for an 842 pt sheet; summing per-page ink double-counted `300`'s anchored signature image,
which sits at its own absolute y on page 2). A page's ink bottom is a fact; "how much height this
document spends" is an interpretation that needs the mechanism of that document.

    python3 tools/p2w-bench/gpage.py --tag <tag> --suffix arm1 --stems a,b,c
    python3 tools/p2w-bench/gink.py --suffix arm1 --model-dir <dir of ConvertOne logs>

## WHAT THE NEXT ARM SHOULD BE, WITH THE NUMBERS THAT DECIDE IT

For M1 the missing height is small and it is *above* the last mark, so a shave can reach it — and
the reason the existing shaves have been inert is now measurable: **the model's judged height is
below the paper, so the over-budget trigger never fires.** `300`: model 820.0 pt on an 842 pt sheet
with 22 pt of room, Google 836.4 and spilling; its largest gap is `w:before="7754"` (387.7 pt)
above the signature block, which can pay 23 pt without touching a single line of ink. The shave
does not fire because the model says the page fits.

The charge that is missing, measured on Google's own export of `300` (`arma`): the four medicine
rows lay at **21.5 pt** pitch where `w:trHeight` declares 340 tw = **17 pt**, and the cell's first
paragraph carries `w:before="221"` (11.05 pt) — so the row is laid at `before + natural line box`
(≈ 221 + 209 tw), not at its `w:trHeight`, and `flowTwOf` charges the cell's line at its DECLARED
`w:line="11"` (0.55 pt) instead of the box Google lays. Four rows × 4.5 pt is 18 pt of the 23 pt
`300` needs. `laidTw()` already exists for the `w:trHeight` path (`18-LAID-HEIGHT-IS-THE-
DECLARATION-ROUNDED-TO-PIXELS`); the cell's own line box has no such model.

**That is the arm to build next, and it must be measured with `gink.py` on both sides** — Google's
page count before and after, and the model's judged height against Google's measured ink on the
same page. Nothing in this run changed a byte of the engine, so `regress.py --check` has nothing
new to judge: the tree is HEAD.

## What would overturn this

A `gpage.py` render of the tree's own `041122.docx` returning 12 pages (the store's number) would
make Google non-deterministic on this document and the store right; two renders under two suffixes
today both returned 14. Or a Google export in which `300`'s medicine rows lay at 17 pt pitch rather
than 21.5 — that would refute the cell-line-box charge above and leave M1 with no located cause.

## Not verified here

* Which element spends the missing height on `363`, `eq-matrix-05`, `script-devanagari-heavy-08`
  and the two multi-sheet forms. The per-element trace is available (`censusOut()`), the line
  positions from these exports are the other half, and joining them is the next run's first job on
  M2/M3.
* Whether the store's 12/12/13 came from `refresh-google.py`'s `fs[0]` or from a build this tree no
  longer contains. The bytes were not kept.

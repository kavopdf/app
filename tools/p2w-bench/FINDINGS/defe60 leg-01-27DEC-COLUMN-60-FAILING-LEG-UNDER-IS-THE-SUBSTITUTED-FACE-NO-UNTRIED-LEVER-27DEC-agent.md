# Check 60 on the 7 documents that fail exactly `18_displacement` + `60_text_column_right_edge`

**Answer in one line:** 5 of the 7 fire the **under** leg (301, 302, 365, 381, boq) and 2 fire the **over** leg
(balance-sheet-two-columns-of-figures, question-paper-marks-right-margin); all seven are page 1 and a single
column each. There is **no untried engine lever** that clears check 60 on any of them without risk to other
documents — the one lever that is *sufficient* (indent-placement of centred lines) is already measured and
refused, and the under-leg shortfalls are Google's own face substitution, which no `.docx` construct changes.

---

## 1. How this was measured (not inferred)

* Sources: the corpus zips (`corpus-v1` release of kavopdf/app); the committed engine output
  `tools/engine-verify/--help/<name>.docx` (its `word/document.xml` sha256 equals the `docxml` of the stored
  verdict for 6 of the 7 — see the 365 caveat in §5).
* Render: the 7 `.docx` uploaded to Drive, converted to a Google Doc, exported as PDF
  (release tag `p2w-col60probe-27dec`, suffix `col60p27`, Drive folder of `gcheck.py`; the 7 exports kept in
  the working tree, not in the repo).
* Verdict: `python3 tools/p2w-bench/verify_google.py <source.pdf> <export.pdf> --docx <name>.docx`, plus a
  read-only instrumented copy of that file that prints the page, the column index, the leg and the guard's
  refusal point. No file in the repo was edited; nothing was committed or pushed.
* The stored verdicts reproduce: 6 of 7 give the identical failed set `['18_displacement',
  '60_text_column_right_edge']`.

The check stores the tuple `(over, under, ok)` — `verify_google.py:3254` — and `main()` prints it as
`source=<over> render=<under>` (`verify_google.py:7106`). The over branch is `verify_google.py:3237`
(`if rg > rs + RIGHT_OVERRUN + slack`), the under branch `verify_google.py:3240-3242`
(`if rg < rs - RIGHT_UNDERRUN - slack: if not _subst_explains(...)`). Thresholds at
`verify_google.py:2834-2835`: `RIGHT_OVERRUN = 6.0`, `RIGHT_UNDERRUN = 8.0`.

## 2. The legs, page, column and numbers

| document | leg that fires | page | column | col left edge | source edge rs | render edge rg | slack | margin |
|---|---|---|---|---|---|---|---|---|
| 301_lab_report_panel | **under** | 1 | col 0 (the body column) | 28.00 | 478.29 | 415.82 | 30.29 | 62.47 pt short (fires at 440.00, i.e. 24.18 pt past the threshold) |
| 302_radiology_report | **under** | 1 | col 0 (the body column) | 28.00 | 543.74 | 475.60 | 32.68 | 68.13 pt short (threshold 503.06, 27.46 past) |
| 365_recipe_card | **under** | 1 | col 1 (the method-step text) | 54.00 | 351.54 | 310.48 | 17.62 | 41.06 pt short (threshold 325.92, 15.44 past) |
| 381_incident_report_timeline | **under** | 1 | col 0 (the body column) | 28.00 | 561.60 | 492.49 | 21.61 | 69.11 pt short (threshold 531.99, 39.50 past) |
| boq-tender-bill-of-quantities | **under** | 1 | col 0 (the header text column) | 39.69 | 472.29 | 450.33 | 7.78 | 21.95 pt short (threshold 456.51, 6.18 past) |
| balance-sheet-two-columns-of-figures | **over** | 1 | col 3 (the left figures column, "1,677.68" …) | 257.28 | 287.63 | 345.96 | 23.85 | 28.48 pt over (threshold 317.48) |
| question-paper-marks-right-margin | **over** | 1 | col 0 (the instruction block) | 56.69 | 376.50 | 503.58 | 6.75 | 114.33 pt over (threshold 389.25) |

In every case the over/under came from the per-column branch, not the page-level `far` net
(`verify_google.py:3248-3252`), and the stored record's `(over, under)` is `(1,0)` for the two over documents
and `(0,1)` for the five under documents.

## 3. The five UNDER documents — why the substituted-face guard refuses

The shortfall is a face substitution: the render's widest line is the same words in a narrower face. Measured
render/source width ratios of the widest line: **0.8567** (301, DejaVuSerif → ArialMT), **0.8668** (302,
DejaVuSerif → ArialMT), **0.8710** (381, DejaVuSerif → ArialMT), **0.862** (365, DejaVuSerif → ArialMT),
**0.9491** (boq, LiberationSerif-Bold → TimesNewRomanPS-BoldMT). All are far below `SUBST_RATIO = 0.995`
(`verify_google.py:2840`), so the ratio test itself would pass. The guard refuses on its **pairing /
group-size** conditions instead (`verify_google.py:3138`, `3164-3167`, `3169-3170`) — and those conditions are
unreachable for the ArialMT-drawn lines here as well. Per-face pair counts measured in the same run:
301 → Verdana-Bold n=3, Verdana n=4, ArialMT/Verdana n=1; 302 → Verdana-Bold n=3, Verdana n=3, **no ArialMT
group at all**; 381 → Verdana-Bold n=4, Verdana n=3, ArialMT n=2; boq → Arial-BoldMT/ArialMT n=1, ArialMT n=2,
TimesNewRomanPS-BoldMT n=1; 365 → ArialMT n=5 (the one group large enough). The guard needs **n ≥ 3** in the
widest line's own face group. So:

* **301** — the widest source line is `Microcytic hypochromic anaemia with a mildly raised ESR. Findings are
  consistent with iron deficiency;` (DejaVuSerif, src y = 351.5). Its exact render counterpart is drawn at
  y = 374.8, **dy = 23.27 pt**, outside the guard's ±10 pt pairing window (`verify_google.py:3138`), so
  `widest` has no pair (`verify_google.py:3164-3167`) → `return False` → convicts.
* **302** — same shape: widest line `cerebellum and brainstem are unremarkable. …`, same text in the render
  at **dy = 21.57 pt** > 10 → no pair.
* **381** — same shape: widest line `The upstream feed re-sent a consignment already loaded in an earlier
  batch. …`, **dy = 11.44 pt** > 10 → no pair (misses the window by 1.44 pt).
* **365** — no exact text pair at all: the source draws `Add the koftas, crush the kasuri methi over the top
  and simmer for 2` (col 1), the render draws `5. Add the koftas, …` — the list number is merged into the
  line, so `_key(text)` differs and the widest line is unpaired.
* **boq** — the widest line *does* pair (TimesNewRomanPS-BoldMT, dy = −1.80, inside the window), but its
  face group holds **n = 1 < 3** lines, and `verify_google.py:3169-3170` refuses a group under three.

So all five convict on the guard's arithmetic, and the underlying shortfall is the renderer's substituted
advance width.

## 4. The two OVER documents — what actually crosses the column edge

**balance-sheet-two-columns-of-figures, page 1, col 3 (left 257.28).**
The source column is the left figures column (`1,677.68`, `771.05`, `268.40`, `176.50`, `209.34`, right-aligned
at 287.63). The render line that supplies rg = 345.96 is not a figure at all: it is the centred header line
`(  in crore unless otherwise stated)` at left 249.32 → right 345.96. It is filed into the figures column by
`render_columns`' nearest-left-edge fallback (`verify_google.py:3148-3158`): its source twin is
`(␀ in crore unless otherwise stated)`, whose text carries a NUL glyph, so the text match fails and the line
falls back to the nearest source column line within 10 pt — the figures column at 257.28 (7.96 pt away).
The `.docx` is not at fault here: it declares `w:jc w:val="center"` with `w:ind left=0` for that line, and
the render centres it on 297.64 — the same centre the source has (249.44/345.82 → 297.63). The line is only
**2.66–3.49 pt** inward (source 96.38 pt wide → render 91.08), the half-point `w:sz` quantisation already
recorded in `FINDINGS/60_cB-01-THE-HALF-POINT-FONT-SIZE-QUANTISATION-21DEC-agent.md` (source draws 6.8 pt,
the docx declares `w:sz=13` = 6.5 pt), and that 3.49 pt shift is what moves the line's left edge across the
check's 10 pt clustering boundary.

**question-paper-marks-right-margin, page 1, col 0 (left 56.69).**
The source's col 0 is the instruction block, edge 376.50 (`Instructions to candidates: …`). The render line
supplying rg = 503.58 is a question: `9. Explain the concept of group technology. How does a cellular layout
differ from a process layout, and what are the`, drawn at left **57.00** where the source draws its text at
**70.69** (13.69 pt further right; the source also draws the number `9.` as a separate line object at 56.69).
The engine emits the numbered paragraph as `w:ind left=1134` with a tab stop at 1414 (and a right tab at
10472) — DocxWriter's tab-stop emission at `DocxWriter.java:7464-7472` — and Google's export turns that tab
into U+200B, so the first line of each numbered question starts at the paragraph indent. The line is then
filed into the instruction column (no source line has the merged text `9. Explain …`), and its right edge is
compared with 376.50. The render line is also ~8 % wider than the source's (446.58 vs 413.66 pt; the docx run
for Q9 is entirely `<w:b/>`).

## 5. Caveat on 365_recipe_card

The stored verdict `benchmarks/gverify/365_recipe_card.json` (26 Dec 11:42, engine 658d89848a3cca19) names
`docxml d090ff48…b70645`, but the committed `tools/engine-verify/--help/365_recipe_card.docx` hashes
`6d84b4f2…7d51c2`. Re-measured with the committed `.docx` it scores 39/42 and also fails `47_margins`
(not 40/42 with only 18+60). The 60 leg is **under** either way in what I could measure, but the stored
record and the repo's docx are not the same bytes. The other six docx hashes equal their records exactly.

The store's `engine` fields (86cd59adce42ed88 / 658d89848a3cca19) also differ from the fingerprint this clone
computes (`regress.engine_fingerprint("docx")` = a2bf1e37da63c69e), so the store was stamped by a build that
is not this HEAD.

## 6. Decision question: is there ONE untried engine lever? — **No**

**For the five UNDER documents there is none, and there cannot be one in the .docx.**
The shortfall is Google's substituted advance width (0.857–0.949 of the source, measured above). The only
engine-side ways to compensate are already measured dead:

* **`w:w` character scaling / `w:spacing`** — Google ignores both, measured (`ATTEMPTS.json`, the note
  "w:w both measured ignored; w:position ignored; w:vanish removes the advance too"; the finding file
  `FINDINGS/GOOGLE-IGNORES-CHARACTER-WIDTH-2424.md` is cited there). This kills the one arm the 21 Dec
  half-point finding pointed at ("w:w character scaling on a representable w:sz").
* **Declaring the face Google actually draws** (e.g. `Arial`/`Verdana` in `w:rFonts`) changes no width — the
  render already draws that face — and it *breaks the guard*: `verify_google.py:3130` requires that at least
  80 % of the column's lines are drawn in a face the `.docx` does **not** declare, so the same documents
  convict with the guard switched off.
* **Bumping `w:sz` up to the next half-point** (`DocxWriter.halfPointsDown`, `DocxWriter.java:11276`, used at
  `6494`, `7724`, `7916`, `10946`, `11213`) would widen every non-half-point run corpus-wide (7.8→8.0,
  6.8→7.0) and reflow 244 documents; it is not a check-60 lever and cannot be shown safe without a
  corpus-wide Google measurement. On 301/302/365/381 it would do nothing at all: every glyph size in those
  four sources is already an exact half-point (8.0/8.5/6.5/7.0/7.5), measured here.
* The guard's *refusal* causes are not the engine's: a dy > 10 pt (301/302/381) is the `18_displacement`
  defect (43 attempts in `ATTEMPTS.json["18_displacement"]`, none landed), a merged list number (365) and a
  one-line face group (boq) are pairing conditions in the check. And correcting the dy alone would not clear
  301 or 381: their widest line's own face group holds 1 and 2 pairs against the 3 the guard requires
  (`verify_google.py:3169-3170`). No DocxWriter/PdfToWord change can alter the substituted width or the
  pairing without moving text — i.e. without being an 18_displacement change.

**For the two OVER documents the only sufficient lever is already tried and refused.**
On balance-sheet, pinning the two centred header lines at their source left edges is exactly what
`DocxWriter.flowFromBox`'s indent-placement does: `DocxWriter.java:7158-7160`
(`} else if (faceSubstituted(b)) { … placeByIndent = true; }`) with the predicate
`DocxWriter.faceSubstituted` at `DocxWriter.java:7773`, whose DejaVu-only test is
`if (f.startsWith("dejavu")) return true;` at `DocxWriter.java:7797`. The header line's face is
LiberationSerif/LiberationSans, so the branch does not take it. I verified the lever is sufficient: shifting
those two render lines back by −3.49 and −2.66 pt (their exact source left edges) makes check 60 pass —
41/42, only `18_displacement` left. But the lever is not untried:

* widening `faceSubstituted` beyond DejaVu was measured and refused — the code records the cost at
  `DocxWriter.java:7786-7796`: "with the predicate accepting every unowned face, eq-matrix-05
  (CMR10/CMMI10/CMSY10) moved 25.79 -> 25.80 share@5 and regress.py refused the commit";
* attempt 10 on 26 Dec put `placeByIndent` into the off-centre branch and lost `61_blank_not_filled` on
  332_bom_on_drawing (`ATTEMPTS.json`, "margin attempt 10", reverted).

On question-paper the over is a genuine engine defect but it is a horizontal-placement defect, not a
check-60 lever: the numbered paragraphs' tab stop at 1414 is dropped by Google to U+200B, so the first line
starts at 57.00 instead of 70.69, and the line is also drawn entirely bold. Fixing it means changing how
`DocxWriter.flowFromBox` emits the hanging indent / tab for numbered paragraphs — a corpus-wide change to
every tabbed paragraph, and the tab axis was already measured on 26 Dec (attempt 7, 365_recipe_card: Google
gained `47_margins` but `60_text_column_right_edge` stayed failing). It is not a single untried lever.

**What I could not do:** build the engine (no JDK in this sandbox: `java: command not found`; `jdk-fetch.sh`
exists but the build plus a 244-document Google re-measurement was out of reach in this run), so no lever is
proven safe end-to-end here. Nothing above depends on such a build: the legs, pages, columns and numbers are
all measured on the stored `.docx` bytes and a fresh Google export.

## 7. Reproduce

```
python3 tools/p2w-bench/verify_google.py <source.pdf> <export.pdf> --docx tools/engine-verify/--help/<name>.docx
P2W_DBG60=1 python3 tools/p2w-bench/verify_google.py <source.pdf> <export.pdf> --docx <name>.docx
```
The first prints the 60 line as `source=<over> render=<under>`; the second prints
`DBG60 rs=… rg=… slack=… gcol=… declared=…` and one `DBG60 face=… n=… med=…` per rendered face.

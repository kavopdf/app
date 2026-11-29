# Two attempts, both Google-measured: `18_displacement` ruled-per-row border WORKS (2 CLEAN), `60` right-tab pin REFUTED

**29 Nov 2026 · relay slot 17:20 IST · engine built from `main` @ `53ce03f5`.** Every Google number
below is a live round trip: local `.docx` → `probe.py` (public probe branch → Drive
`application/vnd.google-apps.document` → export PDF → `verify_google.py`). No LibreOffice number is
used as evidence for any verdict here. Nothing was deleted. No engine change was committed — see
"Landing" below for why.

---

## Attempt 1 — `60_text_column_right_edge`: the right-tab pin is REFUTED in Google

The 27 Nov finding `RIGHT-TAB-POSITION-60-EDGE-27NOV-fixer.md` §5 proposed pinning a left body line's
right edge with a right tab stop at the source edge, and §6 left one open question: *does Google honour
`w:tab w:val="right"`?* The left flavour was measured exact; the right flavour had never been rendered.
This slot ran it on the document §6 names.

**Patch:** `flowFromBox` (`DocxWriter.java`) — emit `<w:tabs><w:tab w:val="right" w:pos="<b.right*20>"/></w:tabs>`
in `w:pPr` (before `w:snapToGrid`), split the line's last run before its final space, and place the last
word behind a `<w:tab/>`. The generated `word/document.xml` is correct: tabs in schema position, head run
+ bare tab run + tail run, all `DejaVuSerif` `w:sz=17`. Two builds were tested (v1: space+tab in one
default-size run; v2: space kept in the head run, bare tab run). Both gave the identical verdict.

**Document `302_radiology_report`** (1 page, sole-`60`, DejaVuSans/DejaVuSerif, source body right edge
**543.7 pt**):

| | checks | `60` | `17_matched_runs` | `26_text_overlap` | body-col max right |
|:--|:--|:--|:--|:--|--:|
| baseline (engine `main`) | **41/42** | fail `(0,1,False)` | 33 | 0 | **478.1 pt** |
| right-tab pin v1 | **39/42** | fail `(0,1,False)` | **18** | **24** | 440.5 pt |
| right-tab pin v2 | **39/42** | fail `(0,1,False)` | **18** | **24** | **440.4 pt** |

**The edge moved the wrong way and two checks regressed.** The exported PDF shows why: Google renders the
right tab as a **zero-width space (`U+200B`)** in the text layer — **17 ZWSP spans**, one per pinned line —
and does **not** advance the last word to the stop. The last word instead **wraps to the next line**
(`…mucosal` ends at 411.1 pt, `thickening` is gone from the line), so the line shortens. The `U+200B`
artefact is what charges `17_matched_runs` (33→18) and `26_text_overlap` (0→24).

**Settled:** `w:tab w:val="right"` is **not honoured as a position by Google** — it becomes a zero-width
space and the trailing word wraps. The tab-stop family is dead for `60` on the right flavour, exactly the
outcome §6 called the refutation ("the whole tab-stop family … is dead"). Do not rebuild this. The patch
was reverted; it is not in the tree.

---

## Attempt 2 — `18_displacement`: the ruled-per-row border patch WORKS, 2 documents CLEAN

**Patch:** `FINDINGS/18-DISPLACEMENT-RULED-PERROW-BORDER-29NOV.patch` (applies clean to HEAD `53ce03f5`
with `git apply`). It declares `w:trHeight` net of the row's own rule on Google's 0.75 pt grid
(`ROW_RUNG_TW = 15`) and fills the cell back to the row bottom in `w:after`.

Measured on the two documents the patch's own prediction named:

| document | before | after | share@5px (worst) | median |
|:--|:--|:--|:--|:--|
| `303_discharge_summary` | **46/47** fail `18` | **47/47 PASS** | 1.86 % → 1.33 % | 1.44 → 0.96 pt |
| `342_packing_list` | **46/47** fail `18` | **47/47 PASS** | 0.68 % → 0.46 % | 1.44 → 0.96 pt |

**Both predictions confirmed exactly** (the patch file predicted `303` 46/47→47/47 and `342` 46/47→47/47;
`marksheet-university-consolidated` had already been falsified and was not re-run). Both were **solo-`18`**,
so both become **CLEAN** — the patch's stated prize of 2 documents, now Google-proven rather than predicted.

---

## Landing — why the working patch is NOT committed this slot

The commit gate (`regress.py --check`) refuses any commit until `benchmarks/RANKING.csv` is the full-corpus
measurement of the engine in the tree. That requires a LibreOffice re-measure of all 213 scored documents
on the patched engine (`p2w.py --budget` + `rank.py`). It did not finish in the slot:

- `corpus-slice.py --force` rebuilt **all 214** `.docx` on the patched engine in 5 slices (~19 min) — that
  part completed, stamp `b0d10b0e8cbb719e`.
- `p2w.py --budget` (LibreOffice render + score) reached only **72 of 213** in two ~4-min passes; **soffice
  gave no render** for many documents on this pod (`352`, `353`, `414`, `415`, `41`…`44` all failed the
  batch and needed single retries). At ~12 documents per 4 min the remaining 141 would need ~45 min more
  than the slot had.

So the patch was **reverted** (`git checkout -- app/`) to leave a clean tree, and this finding records the
Google proof instead. The patch file is unchanged in the repo. **Next run: apply
`18-DISPLACEMENT-RULED-PERROW-BORDER-29NOV.patch`, re-measure the corpus with `p2w.py --budget` until
`rank.py` publishes, then `regress.py --stamp --only docx` and commit.** Expect **2 CLEAN** (303, 342).
Check soffice throughput first — on a pod where it renders, this lands in one slot.

## What this settles

- `18_displacement` ruled-per-row border: **works in Google**, 2 CLEAN, prediction exact. Land it.
- `60` right-tab (`w:val="right"`): **refuted** — zero-width space + word wrap, edge shortens, 2 checks
  regress. Do not retry.

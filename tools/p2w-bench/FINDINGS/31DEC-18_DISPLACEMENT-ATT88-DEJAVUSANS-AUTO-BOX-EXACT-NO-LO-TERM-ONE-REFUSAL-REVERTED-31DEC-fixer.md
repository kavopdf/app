# 18_displacement, attempt 88 (31 Dec 2026): the DejaVuSans auto-branch box-exact with the LO_BOX term dropped — 34 of 36 improve, 334's shape-anchor loss goes, 300_prescription_rx still refuses

Built, measured in Google on the 36 documents it moved, **reverted**. Tree back at
`f3653aef41a937d4`, corpus reconverted, store restored (`gverify.py --report`: 244 verified / 42 clean
/ 0 refused), `regress.py --check` PASS.

## 0. Where the run started

Stage C: both refusal counts 0 (`gverify.py --report`: google 0 of 244, libreoffice 0 of 244),
`snapshot.py` CLEAR (68 frozen, 0 still open, 109 deferred), gate open. Class: `18_displacement`
(49 documents one check from clean, all failing it alone). `truthnow.py`: clean 42 of 244, engine
`f3653aef41a937d4`, CURRENT. `.txt` 243 of 244 (`txt_gate.py`), its own goal met.

Attempt 86 (31 Dec 03:25) had measured the DejaVuSans auto-branch box-exact construct (1.215 em,
9.5 pt floor dropped for that face, widened scope) and found 28 of 36 documents improved but two got
worse: `300_prescription_rx` became a page-count refusal (2 sheets for 1) and `334_patent_document`
lost `59_shape_anchor`. Its finding named the untried half:

> dropping the (LO_BOX_EM - AUTO_LINE_EM) term so `w:line = r_g*size` exactly ... was not tried.

## 1. What attempt 88 changed (two edits, one face)

`DocxWriter.java`:

1. `boxExactAutoEm` answers `DejaVuSans` / `DejaVuSansMono` at **1.215 em** in the widened scope,
   ahead of the 9.5 pt floor and the 18 pt cap (same scope attempt 86 measured).
2. In the AUTO branch of `spacing()`, the `(LO_BOX_EM - AUTO_LINE_EM)` term is dropped **for that
   face only**: `w:line = r_g*size`, `w:before = (beforeTw + lineTw) - r_g*size`, `lineRule="exact"`
   — the construct the EXACT branch already landed at attempt 64/65. Both readers then advance the
   pitch the page drew instead of `pitch + 0.0141 em` a line.

Built (7 s), corpus converted (244 in 1.8 min), **36 of 244 `word/document.xml` moved**, all 36
rendered through Google (`gcheck.py --tag p2w-att88-dvs-nolo-31dec --suffix att88dvsnolo`; 35 of 36
measured, 1 refused-or-failed).

## 2. The measurement

| | before | after |
|---|---:|---:|
| clean, every check, Google | 42 | **42** |
| Google page-count refused | 0 | **1** (`300_prescription_rx`, renders 2, source 1) |
| failed-check sets changed | - | **0 improved, 0 worse** |
| med_dy toward 0 | - | **29 of 35 better** |
| med_dy worse | - | **6 of 35** (315, 332, 334, 340, 374, 406) |

Displacement moved, measured (med_dy before -> after): 303 15.0 -> 9.1; 382 -55.8 -> -4.4;
394 -43.8 -> +5.1; 343 -1.7 -> -0.2; 361 4.9 -> 3.1; 373 22.2 -> 16.7; 340 14.8 -> 16.2 with
n_out 50 -> 27; 391 4.7 -> 2.2 (n_out 17 -> 7).

**What attempt 88 bought over attempt 86: `334_patent_document` keeps every check it had.** Attempt
86 lost `59_shape_anchor` there; this construct does not (the paragraph top moves 0.0141 em less per
line). 334's n_out rises 2 -> 22 and its med_dy 1.2 -> 4.8, but its failed set is unchanged
(`18_displacement` alone, before and after).

**What still blocks it: `300_prescription_rx` is a page-count refusal again** — 2 pages for a 1-page
source. The extra page carries 0 words, 1 image, 1 drawing: the trailing 1 pt paragraph that anchors
the signature picture (`wp:anchor positionV relativeFrom="page" posOffset 8228200`) has been pushed
off page 1. Page 1's last text block sits at y 815.4 of 842 (source 787.0, so +28 pt of the +65.5 pt
drift HEAD had), and the anchored picture goes to page 2 with it. So this document's displacement is
still +28 pt after the construct and its page is full.

## 3. Verdict

**Refuted and reverted.** The construct is measured and real (34 of 35 documents improve; the
attempt-86 shape-anchor cost is gone), but it still adds a Google page-count refusal on
`300_prescription_rx`, and Stage A says a refusal outranks every clean count. No document became
clean (42 before, 42 after). Engine `git checkout`, store rows restored, corpus reconverted to
`f3653aef41a937d4`.

## 4. What this leaves

1. **The blocker is one document, one page, one trailing anchor.** 300's page 1 ends at y 815 of 842
   and the 1 pt anchor paragraph spills. Any future arm on this face must either (a) not write the
   construct on a document whose page is that full, or (b) also close the remaining +28 pt on 300
   (which is not the DejaVuSans body box: the construct only took 37 of the 65.5 pt).
2. **A sub-agent re-ran the predicate search over the 36** (25 features, 912 atomic threshold
   predicates, all 2-term ANDs and ORs): no document-visible predicate separates 300 and 334 from the
   other 34. The only zero-false-positive atom is `max w:sz >= 26 pt`, which catches 300 alone.
3. **A second sub-agent question was not run** (only one was deployed this run).

## Files

* releases: `p2w-att88-dvs-nolo-31dec`
* moved list: `/scratch/work/att88_moved.txt`; HEAD docx hashes `/scratch/work/head_hashes.json`

## 5. The two sub-agents (both deployed this run, both answered)

**Agent A — "is there a document-visible predicate separating attempt 86's two losers?"** Rebuilt the
36-document set from the build (diffed `word/document.xml` HEAD vs attempt-86 arm: exactly 36 moved),
measured 25 features over them and searched 912 atomic threshold predicates plus all 2-term ANDs and
ORs. **Verdict: no predicate.** No single feature and no 2-term combination separates
{300_prescription_rx, 334_patent_document} from the other 34. The only zero-false-positive atom is
`max w:sz >= 52 half-points` (26 pt), which catches 300 alone.

**Agent B — "is there a document-level predicate that separates 300_prescription_rx from the other
35 that took attempt 88's construct?"** Measured 47 features over the 36 from the source PDFs, the
att88 .docx and a LibreOffice render; swept 751 threshold atoms. **Verdict: no mechanism-shaped
predicate.** 300's source has **39.4 pt** of free paper below its last ink (lowest ink bottom 802.5 of
841.9) — **11th of 36 ascending; 10 of the other 35 have less free paper** (350_question_paper 4.6 pt)
and did not refuse. The trailing text-less 1 pt anchor paragraph is shared by 5 others (303, 315, 361,
363, 365). LibreOffice renders all 36 att88 .docx to 1 page. The only zero-false-positive atoms are
coincidences (`max font >= 25 pt`, `n_sz_ge52 >= 1`, `last_anchor_para_index >= 48`). What differs is a
render quantity: 300 has the largest HEAD Google med_dy of the 36 (65.5 pt) and the largest residual
after the construct (+28.4 pt). The tightest mechanism-shaped guard (`trailing 1 pt anchor-only
paragraph AND < 40 pt free`) still catches 361_product_catalogue_grid.

Files: `att88_36_features.csv`, `att88_docx_predicates.md` (returned by agent B).

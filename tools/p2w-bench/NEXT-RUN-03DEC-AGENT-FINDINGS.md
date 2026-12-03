# 03 Dec agent pass - four proved findings, and exactly what to do with each

## 0. LAND THIS FIRST - the carrier merge is not lost, the cache key cannot see it

Read `FINDINGS/CARRIER-MERGE-KEY-CANNOT-SEE-THE-POST-PROCESSOR-03DEC-agent.md`.
Patch ready: `FINDINGS/carrier-merge-key.patch` (four edits, not landed).

**Verified by the agent, and re-verified here:** `engine_sources()`
(`corpus-convert.py:137`) hashes only `app/src/main/java/com/kavopdf/app/engine/*.java`.
`merge-anchor-carriers.py` is NOT in that directory, so landing the merge, wiring it, or fixing it
leaves every per-document key byte-identical - `doc_fresh()` says "converted on this engine" and the
merge is never offered an already-converted document.

**The merge itself works. Measured here on the current tree, direct call:**
`65_two_col_full_width_figure_caption` carriers **25 -> 1** (folded 24);
`69_two_col_legal_numbered_clauses` carriers **36 -> 1** (folded 35).

The patch adds `_merge_fingerprint()` (a hash of `merge-anchor-carriers.py`), writes it into the key,
refuses a key whose `merge` field is missing or stale, merges inside `adopt_legacy()` before keying,
and merges whatever a shard left on disk however the JVM call ended.

**Why it is not landed here:** it invalidates all 244 keys, so it owes a full corpus conversion plus
`regress.py --check`. That did not fit this pass. It is the cheapest real win on the board - two open
documents' page counts depend on it - so land it before anything else.


Five subagents were deployed on the hardest classes. Four returned proved work. This file is what the
next fixer run should act on, in order, with the verification each one still needs. Nothing in the
engine was changed by this pass; every claim below was measured by the agent that produced it.

---

## 1. `04_chars_missing` - 67 of 67 are INSTRUMENT faults. Genuine character loss is ZERO.

Read `FINDINGS/04chars-FINDINGS-03DEC-agent.md`.

The split, with proof:
- **Genuine loss: 0 documents.** Only 9 characters in 4 documents are absent from the `.docx`, and each
  is a *second copy* of a glyph the page draws twice, or a form-widget appearance glyph. Not content.
- **Bucket A - shape text: 45 documents, 12,228 characters inside `<w:txbxContent>`.** A perfect
  separator at HEAD: 45 of 45 documents carrying shape text fail `04`; 0 of the 169 that pass carry any.
  Google imports the shape as a picture.
- **Bucket B - the source text layer over-reports: 5 documents, 181 glyph instances.** A `.docx` holding
  ONE `U+0CBE` re-exports through LibreOffice to a PDF whose text layer reports TWO at the same origin.
  `04` counts glyph instances, not characters.
- **Bucket C - substitution: 3 documents, 14 chars.** The engine wrote `∫ ∑ √` where `CMEX10`'s
  `ToUnicode` lies (`Z`/`X`/`p`). A multiset test cannot tell substitution from loss.

**The change (minimal, additive, no verdict changes):** add `04a_writer_chars_missing` next to `04` in
`tools/p2w-bench/verify_google.py:5037-5040`:
- `04a` = `norm_text(source) - norm_text(docx)` - the writer's loss. This is what "nothing may be lost"
  actually means and it is the number the fixer should steer by.
- `04` = `norm_text(docx) - norm_text(render)` - the construct's loss. Still fails buckets A and E.
- Both sides counted by ink: collapse glyphs to one per `(page, codepoint, round(x,1), round(y,1))`.

`04a` is STRICTER in the direction that matters: it fires on the 9 characters today's `04` cannot
separate from the 12,000. No threshold is touched and nothing is silenced.

**Verification it still needs:** a full 244 before/after. Do NOT land it on a sample.

---

## 2. Page-count refusals - the carrier merge DOES work on Google. Two documents are fixed.

Read `FINDINGS/pagecount-A-FINDINGS-03DEC-agent.md`.

Measured in Google (Drive import -> PDF export), not LibreOffice:
- **`60_page_border`: 2 -> 1 page** with the already-wired `merge-anchor-carriers.py` (46 carriers folded),
  62/70 images and 103/168 words at *identical* positions.
- **`05_round_company_seal_curved_text`: 2 -> 1 page**, 62 carriers folded.
- **`401_trifold_brochure`: 2 -> 1 page** when its 5 cell-hosted anchors move into the body carrier
  paragraph with unchanged offsets. It is the only one of the eight refused docs with anchors inside
  table cells, and the move also recovers the contact block Google was silently dropping.
- **`350_question_paper`: NOT fixable.** Its deficit is ~3.5 pt; every reliable 1-page variant moves the
  last line up 3.75-9.25 pt, so no fidelity-preserving fix exists.

**The earlier "carrier merge refuted on Google" claim is OVERTURNED.** It was measured on an UNMERGED
file. The merge runs on the real path now (commit `1003ddf`).

**Mechanism:** Google bills the paragraph that HOSTS each page-anchored shape a minimum line box of
**0.78 pt** where the engine declares **0.05 pt**, and it keeps a **~2 pt bottom inset** even at
`w:pgMar=0` (page box 841.89 pt, measured flow bottom ~840.0). The images are collateral: every anchor
is `relativeFrom="page"` + `wrapNone`, so when its host paragraph is pushed over the edge the image
keeps its page-1 coordinates and reappears on page 2 as "0 words, N images".

**What to do:** RE-CONVERT `60_page_border` and `05_round_company_seal_curved_text` through the merged
path and re-measure in Google before assuming the store's refusal is current - the gverify records are
stamped `e2e92d44fae74de4` and do not state whether that conversion ran through the merged path.
For `401_trifold`, the engine-side form is routing `DocxWriter.java:5457` through `ctx.shapeCarrier`;
that needs a build plus full-corpus `regress.py --check`.


---

## 2b. The two 9->11 forms - a REAL engine bug, and both are fixable

Read `FINDINGS/pagecount-B-FINDINGS-03DEC-agent.md`. Measured by rendering the actual `.docx` in
**Google Docs** (Drive upload -> convert -> PDF export -> PyMuPDF census), not LibreOffice.

**The 680 images and the "579 words" are both red herrings.**

- The `.docx` carries **8 explicit `w:br w:type="page"` breaks** -> nine fixed page segments, one per
  source page. It is not auto-paginated.
- **The drawing layer is NOT the cause.** All **2653 anchored shapes were deleted** and it was re-rendered
  in Google: still **11 pages**, with *identical* word counts per page
  (662/19/595/99/577/1812/1635/482/524/579/125). The carrier merge, the anchors and the 680 images are
  all symptoms.
- The 680 images are Google rasterising freeform shapes: 680 placements but only **62 distinct XObjects**,
  **605 of them the same 18x18 px PNG** at 13.5 pt - one bitmap per form character-box.
- **The extra pages are #2 and #9, not #10 and #11.** Segment 1 spills onto p2 and segment 7 spills onto
  p9; pages 10 and 11 are just source pages 8 and 9, renumbered. That is why p10 "carries 579 words" - it
  *is* source page 8, whole.

**Mechanism 1 - segment 7 (+~300 pt), and it is a real engine bug.**
`FORM NO.60`'s heading row is declared **84.6 pt** and renders **280 pt**. Its hidden text-layer cell holds
the row's 90 words as **one paragraph whose run has no `w:sz`**, so it inherits **11 pt** from `styles.xml`
docDefaults inside a 10 pt line box in a narrow cell; Google wraps it ~27 lines, the engine's model sees one
line. Exact construct: **`DocxWriter.java:4796` - `if (half > 0) { emit w:sz }`** - a run under half a point
gets no size at all.

**CORRECTED 03 Dec (agent) - THAT CAUSE IS WRONG. Do not apply a fix for it.**

I read `halfPointsDown` (`DocxWriter.java:7440-7443`):

    private static int halfPointsDown(float sizePt) {
        if (!(sizePt > 0f)) return 20;          // unset -> 10 pt
        return Math.max(2, (int) Math.floor(sizePt * 2f));   // floor 1 pt
    }

It **never returns 0**. For `sizePt` of 0, 0.1, 0.4, -1 it returns 20, 2, 2, 20 - so `if (half > 0)` at
`:4796` and `:3861` is **always true and the guard never blocks**. A run under half a point gets
`w:sz="2"` (1 pt), not "no size at all".

There ARE 199 of 3885 runs in `041122` carrying text with no `w:sz`, but the first one is
`<w:t xml:space="preserve"> </w:t><w:tab/>` - a whitespace/tab run, which is legitimately size-less and
comes from a different emitter. So the `w:sz` absence is real but its stated cause is not, and a patch to
that guard would change nothing.

**The 280 pt row is still unexplained.** Treat mechanism 1 as unproven; mechanism 2 (the seven single-row
tables against 4.9 pt of slack) stands on its own measurements. Do not land the `w:sz` arm.

**Mechanism 2 - segment 1 (+28.9 pt).** Seven single-row tables against a page budget of **837 pt on an
842 pt sheet (4.9 pt slack)**. Every row renders **~1.1 pt taller than declared** (22.9->24.0, 16.9->18.0,
40.8->42.0), and the first table alone shifts the next paragraph **+12.3 pt** vs the model.

`Account_Opening_Form_Fillable_filled` is the same file except segment 1 carries 9 filled-form-value
paragraphs from `flowParagraph` (`DocxWriter.java:3420`) with **no `w:pPr/w:spacing`**, inheriting 11 pt line
+ 6 pt after = **17 pt each, 153 pt**.

**Fix, measured in Google:** `w:sz` on un-sized runs -> 11 pages; `+trHeight -22 tw/row` -> 10; `+-15 tw on
each table's first row` -> **9, `01_page_count {source: 9, render: 9, ok: true}`**. The Fillable twin needs
the extra `flowParagraph` fix plus `-25/-18` -> also **9, ok: true**.

**RISK, stated by the agent that built it:** the row constants are calibrated, not derived (no single
constant fit both); the `flowParagraph` fix as written makes those values invisible; and
**`42_justification_edges` newly fails**. **No corpus sweep was run.** Do not land this without the full
`regress.py --check`.

---

## 3. `18_displacement` - the trHeight snap law is proved; the fix it suggested is REFUTED.

Read `FINDINGS/18disp-A-FINDINGS-03DEC-agent.md` (writer angle) and
`FINDINGS/18disp-B-FINDINGS-03DEC-agent.md` (measurement angle).

**Law (18disp-A, proved with a 19-point declaration sweep in one probe document through Google):**
Google lays a table row at `max(cell content height, 15 * round(w:trHeight / 15))` - the declared
`w:trHeight` is snapped to Google's own **0.75 pt device-pixel grid** (round to nearest), while only the
cell content is continuous. Word and LibreOffice honour the declaration to the twip.

This also explains a recorded failure from the prior 189 attempts: "declare the row 2 tw short" is
**inert by construction** (326 and 328 both snap to 330).

**The fix built from it is REFUTED - do not land it.** Declaring `w:trHeight` one rung under the content
measured: bus-timetable 155->33 runs out, price-list 218->174 - but table-with-no-header-row 28->132,
marksheet 16->159, gst-invoice LOSES `46_text_crossing_rule`. **0 documents land, 4 get worse.**
`regress.py --check` would refuse it, and should. The patch is kept as
`18disp-A-fix-REFUTED.patch` for the record only.

**The one arm that survived (18disp-B):** Google ignores `lineRule="exact"` and charges
`max((w:line/240) * r * size, 0.069 * size)`, with `r` measured at 1.1499 for Times/Arial, 1.2602
Helvetica, 1.2207 Calibri. The clamp at `DocxWriter.java:4130` (0.6485 pt) then costs
`0.069*size - 0.6485` pt **per line**, one sign, accumulating. Changing that constant **0.6485 -> 0.72**
cleans **1 of 14** (`legal-pleading-us-01`, 41/42 -> 42/42 on Google) with **0 verdict regressions** on
the 14, **0 change in LibreOffice** (14/14 identical), and **12/12 clean controls still 42/42**.

**Verification it still needs:** full-corpus `regress.py --check`. It was NOT run - it needs a
236-document Google pass; only 26 documents were measured.

**Why the class is stuck, in numbers:** 670 out-runs, **468 (70%) are <= 8 pt type** where the tolerance
floors at 2.24-2.80 pt while the displacement is a rigid 2-4 pt. On 8 of the 14 documents *every*
out-run is small type. The residual 13 are dominated by a rigid **-3.8...+4.4 pt step at a table's top
edge**, present in BOTH renderers - the writer's angle.

---

## 4. `.txt` - the "12 of 16 instrument-side" claim is HALF WRONG.

Read `FINDINGS/TXT-12-INSTRUMENT-SIDE-CLAIM-PARTLY-WRONG-03DEC-agent.md`.

The 03 Dec report said the seven `script-*` documents' `.txt` character count equals poppler's exactly.
Measured on the current engine: **`script-tamil-01` poppler 789, engine 787.**
Multiset difference: **MISSING `{ம: 1, க: 1}`, EXTRA `{}`.** Two Tamil consonants are genuinely absent.
`eq-inline-01` is mixed: two Symbol-face control codes dropped is CORRECT (and `√` emitted is correct),
but one `p` is a real loss.

`dedupe()` (`PdfToWord.java:3287`) is NOT the cause - it drops only when `p.text.equals(g.text)`, and
`ம != ு`.

**So the cheap win - "fix `verify_txt.py`, 12 documents go clean" - is NOT available.** At least one
script document loses real characters and the verifier is right to charge it. Touching that verifier now
would hide a genuine engine defect, which is the one move this pipeline forbids. The real work is the
engine's Indic glyph handling, and it must be measured on all 244 before it lands.

---

## Order to work in

1. **`04a` addition** - additive, no verdict changes, the largest single unlock (it gives the fixer a
   number that means "the writer lost this"). Needs a full 244 before/after.
2. **Re-convert and re-measure `60_page_border` + `05_round`** - possibly 2 documents clean for a
   conversion that is already wired. Cheapest real win on the board.
3. **`401_trifold` anchor move** - 1 more document, needs an engine build and full regression.
4. **`0.6485 -> 0.72`** - 1 document, needs the full-corpus gate that 18disp-B could not run.
5. **Leave `18_displacement` pitch alone** - the law is proved, the fix is refuted, and the residual is a
   flow->table step, not a pitch defect.
6. **Leave `350_question_paper`** - no fidelity-preserving fix exists.

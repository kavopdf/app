# THE `w:before` CLAMP CLEARS `script-devanagari-heavy-08` AT 205 TW — NOT AT THE 241 TW THE 16 DEC DIAGNOSIS PROPOSED — AND THE WRITER CANNOT COMPUTE THE ROOM IT NEEDS

**17 Dec 2026, relay slot (:10). STAGE A. Engine in the tree `cc26032089ec6e51` (`.progress.json`
and `gverify._stamp_vs_tree()` both read `cc26032089ec6e51`/`cc26032089ec6e51`, corpus 244 converted
on it, 244 `.docx` in `out/`). Google refused **7**, LibreOffice refused **0**, Google clean **13**,
LibreOffice clean **76** — all four read live off `gverify.py --report` at the start of the run.**

Nothing under `app/` was modified. Four `.docx` arms were built by editing `word/document.xml` of the
converted documents directly and were rendered by **Google Docs itself** through
`gpage-local.py` (platform `upload` → `GOOGLEDRIVE_UPLOAD_FILE` → `COPY_FILE_ADVANCED` to
`application/vnd.google-apps.document` → `EXPORT_GOOGLE_WORKSPACE_FILE` → delete). Every page count
below is a Google render taken in this session, with the HEAD control rendered in the same session.

---

## 0. What this does NOT license: the dose table already refuted a `w:before` shave on the pixel leg

`report.py`'s Next-run paragraph carries the 15 Dec dose table: **a `w:before` shave clears
`script-devanagari-heavy-08` at 20 pt, and it was REFUTED on the pixel leg — `share5` 1.69 → 47.36**
(`FINDINGS/15DEC-W-BEFORE-SHAVE-CLEARS-6-OF-9-GOOGLE-REFUSALS-WITH-THE-DOSE-TABLE-fixer.md`,
`SPILL-DOSE.json`). So "205 tw clears the page count" below is **not** permission to shave a gap: the
dose is already known to clear this document and is already known to wreck it on the renderer the
metric scores. The clamp in §1 is a *different* construct — it moves only the block the gap precedes,
so nothing is drawn below the move — but its pixel leg has never been measured on the full corpus
either, and this run did not measure it. **Treat §1 as a corrected number for a construct that is
still unproven on the pixel leg, not as a fix ready to land.**

## 1. What the 16 Dec diagnosis asked for, and the answer

`FINDINGS/THE-SIX-SINGLE-SHEET-OVERFLOWS-ARE-SIX-MECHANISMS-AND-THE-BEFORE-CLAMP-IS-PROVEN-ON-THREE-16DEC-relay.md`
§3 ends:

> **What would overturn this rule:** a Google render of the clamped `300` / `price-list` / `script`
> `.docx` that still reports 2 pages. That single measurement — three uploads, one `gpage.py` run —
> is the one thing this diagnosis could not do, and it is the first thing the next run should do.

Two of those three (`300_prescription_rx`, `price-list-right-aligned-amounts`) are **no longer
refused** as of this engine, so only `script-devanagari-heavy-08` remains testable. It was tested.

| arm on `script-devanagari-heavy-08` | `w:before` of body child 12 | Google pages | last ink bottom (pt of 841.89) |
|---|---:|---:|---:|
| HEAD control (rendered this session) | 358 | **2** | 83.6 on sheet 2 |
| clamp to the diagnosis's own number | 241 | **2** | 83.6 on sheet 2 |
| clamp further | 205 | **1** | **840.9** |
| gap removed entirely | 0 | **1** | 830.7 |

So the rule is **real and it clears the document** — but the number the diagnosis printed for it
(`≤ 241 tw`) is **too generous and does not clear it**. The boundary lies between 205 and 241 tw.
At 205 tw the last line ends at 840.9 of 841.89 pt: **1 pt of margin**, so a clamp written to the
diagnosis's arithmetic is not merely insufficient, it is insufficient by less than the render's own
noise.

The 205-tw arm was rendered **twice**, from two separate uploads of the same bytes, and read
`1 page, ink bottom 840.9 pt` both times — so the number is the bytes and not the render. The 1 pt of
margin is still a margin, not a guarantee: the arm that lands this should clamp to leave real room,
not to the last twip that happens to fit.

## 2. Why the diagnosis's arithmetic was 26 tw short, and why that is the interesting part

The diagnosis measured `room = paper height − bottom margin − the last flow mark on Google's page 1`
and got 29.18 pt of room for this document, then clamped to `room − the element's own line box`
= 241 tw. The measured answer needs ≈205 tw, i.e. the room it computed is ~1.8 pt too large.

That is the same defect one level down: **the engine's own model of the page is optimistic, and any
rule that reads "room" out of it inherits the optimism.** Which brings the rule to a stop:

## 3. The writer cannot compute the room this rule needs — and that is why ten runs have failed

For `script-devanagari-heavy-08` the engine's own model says the sheet holds **639.5 pt of a 775.4 pt
text area** — 135.9 pt of room (`AUTOPAGE`/`FLOW` lines, re-measured this run's predecessor and
consistent with `gverify`). Google's page 1 has **29.18 pt** of room. A clamp written against the
model's room **never fires on this document at all**: the model believes the page is a fifth empty
while Google is 5.84 pt over.

So the clamp is not implementable as an engine rule until the model charges what Google actually
lays. And that model change is not new work — it is attempt **119**
(`FINDINGS/17DEC-THE-LINE-CHARGE-CLEARS-TWO-REFUSALS-AND-COSTS-THREE-DOCUMENTS-ONE-CHECK-fixer.md`),
which charges the Google line excess on every body line: **it clears 2 refusals and costs 3
documents one check each**, and the gate refuses it.

**The chain, stated once:** every page-count arm in this file needs a truthful model of Google's
height; the truthful model exists (119) and the gate refuses it because it displaces three
documents by one check each; so every arm that could clear a refusal is written as a compensation
against a model that is wrong, and a compensation against a wrong model lands on the wrong page
(attempts 120, 121 and the line-box family below all did exactly that). That is the wall, and it is
a gate question, not a construct question.

## 4. The two constructs tried and refuted this run, with numbers

### 4.1 `lineRule="atLeast"` — clears the page count, mislays the page

`before=0`, `line=before+line`, `lineRule="atLeast"`, written only where the pitch is at least one
`1.18 em` line. 12 of 13 paragraphs rewritten. Google: **2 → 1 page**. But the block tops drift from
the source by **+8.7 pt at the first paragraph to +142 pt at the table**, monotonically. The document
fits because the page was re-laid, not because it was laid correctly. Refuted.

### 4.2 The line-box re-parameterisation with a *measured* per-face em

The 16 Dec arm used `GOOGLE_LINE_EM = 1.18` and was blocked on a full-corpus pixel pass. The
follow-up the 17 Dec fixer prescribed was a per-face table. The face's real em was measured first:

**`NotoSerifDevanagari` at 20 pt lays 31.10 pt in Google Docs** (two adjacent `w:line="240"
w:lineRule="auto"`, `w:before="0"`, `w:sz=40` paragraphs, baseline pitch read off the export:
85.10 → 116.20 pt). **em = 1.555**, against the writer's flat 1.18 and against `loFaceEm`'s 1.3036
for the same face on the LibreOffice side.

Applied at em 1.50 / 1.555 / 1.68 (`before' = before − (nat − line)`, `line' = nat`, `lineRule`
left `exact`, so `before + line` is unchanged to the twip and LibreOffice lays the identical page):

| em | rewritten | Google pages | drift at the 10th paragraph | drift at the last table row |
|---:|---:|---:|---:|---:|
| 1.18 (HEAD) | — | 2 | +158.4 | +199 (store) |
| 1.50 | 10 | 1 | +48.8 | +59.8 |
| 1.555 (measured) | 10 | 1 | +49.7 | +61.5 |
| 1.68 | 10 | 1 | +51.6 | +65.2 |

The drift **does not go to zero at the measured em, and does not fall further as the em rises past
1.50** — so Google's charge on these lines is not `before + max(line, em × size)` and the
re-parameterisation cannot make it exact. It removes ~70 % of the error and clears the page count by
spending the remaining 60 pt of room the document had. **Not layout-neutral; refuted as a fix**, and
this is the measurement the 16 Dec §5 corpus pass would have produced, obtained for one upload
instead of 43 minutes.

### 4.3 The carrier merge — refuted on `330_cad_drawing_sheet`

The page's anchored shapes were moved out of their own trailing carrier paragraph and into the last
cell paragraph of the table before it (33 of the shapes' runs preserved, `word/document.xml`
re-serialised with `lxml`). Google: **2 pages, unchanged**, with the control rendered in the same
session also 2. The carrier is not what manufactures `330`'s surplus sheet: page 1's ink already
reaches 595.5 of a 595.3 pt sheet, so the flow is over before the carrier is reached. This confirms
the 16 Dec attribution (`330`'s break is the title-block row set, not a gap and not a carrier) by a
different route.

## 5. What the next run should do

1. **Do not re-run the line-box arm, `atLeast`, or the carrier merge.** All three are measured now,
   at the current engine, with Google renders.
2. **The clamp is proven on the bytes and is one upload from landable** — but only after the model
   charges Google's line height. Take attempt 119 and make its three displaced documents not
   displaced (`59_shape_anchor` × 2, `25_invisible_text` × 3); then the clamp fires on the right
   pages and `script-devanagari-heavy-08` clears 2 → 1 without a per-document constant.
3. **`probe-face-em.py` measures LibreOffice's em, not Google's.** The Google figure has to come
   from a render. The two-paragraph probe in §4.2 is the cheapest form of it — one upload per face,
   and the corpus needs at most the faces `gverify` reports as failing: Effra, DejaVuSans, Arial,
   CM10, Noto-Serif, NotoSerifDevanagari.

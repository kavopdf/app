# gateB-01 — Does any recorded property separate the 8 autoflow gainers from the 5 losers?

**Read-only finding.** Repo clone `kavopdf/app` at `/scratch/work/CS`, `--depth 1`. No file in the
repository was edited; no conversion was run; nothing was pushed.

## The question

Under the autoflow arm (`-Dp2w.lineRule=autoflow`, the tight guard `-Dp2w.autoTight=skip`, measured on
the product path at attempt 9) 8 documents gained a check, 5 lost one, and `eq-matrix-05` became a
Google page-count refusal. Is there a document-level or paragraph-level property **already recorded**
in those findings (or derivable from the recorded numbers: `w:line`, declared pitch, face/size, page
count, number of flow paragraphs) that cleanly separates the 8 gainers from the 5 losers?

## Verdict

**No separator exists in the recorded data.** Every candidate recorded for all 13 documents collides:
one document from each group carries the same value. Four of the 13 (the three losers `600_…`,
`magazine-2col-pullquote-spanning`, and — for first-line numbers — `76_devanagari_table`, plus the
gainer `410_form_xobject_reused`) have **no** first-line measurement in the store at all, and the
per-document count of paragraphs the arm actually rewrites is recorded for **3 documents only**, none
of them a loser.

**The one measurement that would decide it:** for each of the 13 documents, the number of flow
paragraphs the arm actually rewrites (paragraphs emitted with `w:lineRule="auto"` under the
attempt-9 props) **and the twips each of those paragraphs gains** — i.e. the per-document total line-box
growth `Σ(pitch − 1.15·size·20)` over the rewritten paragraphs. This is the variable the arm's own
mechanism names (below) and the only candidate never recorded per document.

---

## What I read

Findings under `tools/p2w-bench/FINDINGS/`:

- `25DEC-AUTOFLOW-ON-THE-44-CLEARS-8-IN-GOOGLE-AND-LOSES-12-25DEC-fixer.md` (attempt 7)
- `25DEC-GATE-ATTEMPT-8-THE-TIGHT-GUARD-CUTS-THE-AUTOFLOW-LOSSES-12-TO-6-AND-THE-STORE-DISAGREES-WITH-HEAD-ON-11-OF-44-25DEC-fixer.md`
- `25DEC-GATE-ATTEMPT-9-THE-TIGHT-GUARD-ON-THE-FIXED-PRODUCT-PATH-CLEARS-8-LOSES-5-AND-ADDS-A-REFUSAL-25DEC-fixer.md`
- `25DEC-GATE-ATTEMPT-10-THE-PITCH-SCOPED-AUTOFLOW-ARM-IS-INERT-AND-KEEPS-THE-EQ-MATRIX-05-SPLIT-25DEC-fixer.md`
- `25DEC-VARIANT-CONVERT-SHIPS-A-DIFFERENT-DOCUMENT-34-OF-244-AND-THE-EQ-MATRIX-05-REFUSAL-WAS-THE-ARM-25DEC-fixer.md`
- `24DEC-AGENT-TOPMARGIN-415.md` (§4.2, the only per-document table of `w:top` / `w:line` / size / dy on this set)

Also: `tools/p2w-bench/ATTEMPTS.json` (row `defect-group-big:gate`), `benchmarks/gverify/<doc>.json`
(the committed Google verdict per document), and the committed emitted XML
`tools/engine-verify/--help/<doc>.docx` (read only).

## Evidence

### The arm and its outcome (attempt 9)

- Props and build: `25DEC-GATE-ATTEMPT-9-…md:19-22` — `-Dp2w.lineRule=autoflow -Dp2w.autoTight=skip`,
  244 of 244 converted through the fixed `variant-convert.py` (`:11-12`: that build now matches the
  corpus build on **244 of 244** `word/document.xml`).
- Result table: `…ATTEMPT-9…md:34-39` — clean **0 → 8** (`:36`), 21 documents gained a check (`:37`),
  **5 lost** (`:38`), page-count refusals **0 → 1** (`:39`); measured 43 of 44, `eq-matrix-05` refused
  2 pages where the source has 1 (`:28`).
- The 8 gainers: `…ATTEMPT-9…md:41-43`. The 5 losers with their before/after counts: `…ATTEMPT-9…md:45-51`.
- `eq-matrix-05`: `…ATTEMPT-9…md:53-54` — arm 1 → 2 pages; HEAD product 1 page. (Attempt 8's claim
  that HEAD itself was refused was refuted: `25DEC-VARIANT-CONVERT-…md:17-25` — the store's `docxml`
  `043dbb48…` is the product's bytes, the 2-page render belonged to the unfixed arm build.)
- The set of 44: first paragraph is a hairline `exact` flow line, folded, `w:pgMar w:top > 0`
  (`25DEC-AUTOFLOW-ON-THE-44-…md:21-22`; `24DEC-AGENT-TOPMARGIN-415.md:169`).
- What the loss list is: attempt 7's 12 losses carry check **names** (`…AUTOFLOW-ON-THE-44…md:47-58`),
  attempt 8's 6 carry names (`…ATTEMPT-8…md:47-54`), attempt 9's 5 carry **counts only**
  (`…ATTEMPT-9…md:45-51`). The named checks for the 4 attempt-9 losers that also appear in attempt 8:
  `600` 59_shape_anchor, `76` 47_margins, `magazine-2col-pullquote-spanning` 43_within_10pt_x +
  47_margins, `script-telugu-03` 34a_span_size_match (`…ATTEMPT-8…md:49-54`). The lost check for
  `65_two_col_full_width_figure_caption` is **not stated** in attempt 9 (attempt 8's
  `65_two_col_footnotes_bottom … 23_line_pitch` at `…ATTEMPT-8…md:72` is a different document).

### The 13 documents — recorded numbers

`HEAD` columns are the committed Google verdict, `benchmarks/gverify/<doc>.json` (`passed` :6,
`total` :7, `failed` :8, `pages` at :12–:22). The attempt-9 before-numbers for the 5 losers are
identical to these (`…ATTEMPT-9…md:47-51`). `w:top`, `w:line`, size, dy, dy/size, LO med_dy are from
`24DEC-AGENT-TOPMARGIN-415.md:185-212` (table) — recorded for **9 of the 13**.

| document | group | HEAD passed/total | HEAD failed n | pages | w:top tw | w:line tw | 1st run pt | Google 1st-line dy pt | dy/size | LO med_dy |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `20_numbered_list_separate_column_txtpos` | gain | 36/42 | 6 | 1 | 1190 | 13 | 12.0 | 10.71 | 0.893 | 0.0 |
| `410_form_xobject_reused` | gain | 40/42 | 2 | 1 | not stated | not stated | not stated | not stated | not stated | not stated |
| `413_tagged_pdf_actualtext` | gain | 41/42 | 1 | 1 | 2030 | 13 | 11.0 | 9.82 | 0.893 | 0.1 |
| `414_transparency_softmask` | gain | 41/42 | 1 | 1 | 5630 | 13 | 11.0 | 9.82 | 0.893 | 0.1 |
| `415_inline_images` | gain | 41/42 | 1 | 1 | 5230 | 13 | 11.0 | 9.82 | 0.893 | 0.1 |
| `601_fillable_admission_form` | gain | 38/42 | 4 | 1 | 1230 | 13 | 15.0 | 15.03 | 1.002 | 0.1 |
| `checkbox-acroform-08` | gain | 39/42 | 3 | 1 | 827 | 13 | 15.0 | 13.48 | 0.899 | 0.0 |
| `checkbox-blank-05` | gain | 39/42 | 3 | 1 | 827 | 13 | 15.0 | 13.48 | 0.899 | 0.0 |
| `600_reviewed_invoice_with_annotations` | lose | 39/44 | 5 | 1 | not stated | not stated | not stated | not stated | not stated | not stated |
| `65_two_col_full_width_figure_caption` | lose | 34/42 | 8 | 1 | 1190 | 13 | 11.0 | 11.10 | 1.009 | 0.0 |
| `76_devanagari_table` | lose | 44/47 | 3 | 1 | not stated | not stated | not stated | not stated | not stated | not stated |
| `magazine-2col-pullquote-spanning` | lose | 33/42 | 9 | 1 | not stated | not stated | not stated | not stated | not stated | not stated |
| `script-telugu-03` | lose | 36/42 | 6 | 1 | 1316 | 13 | 11.0 | 10.12 | 0.920 | 0.0 |
| `eq-matrix-05` (refusal) | refused | 31/42 | 11 | 1 | not stated | not stated | not stated | not stated | not stated | not stated |

Why the four "not stated" rows: `410_form_xobject_reused` and `76_devanagari_table` are two of the
three documents whose `out_runs` match is a *later* line, not the first line, and were dropped
(`24DEC-AGENT-TOPMARGIN-415.md:181-183` — `410` 63.35, `76` 210.02); `600_…`,
`magazine-2col-pullquote-spanning` and `eq-matrix-05` are among the 15 exact-fold documents with no
first-line number in the store (`:257-265`).

### Candidate separators, each tested against the 13

| candidate | gainers (recorded) | losers (recorded) | collision |
|---|---|---|---|
| `w:line` (the hairline) | 13 tw for all 7 recorded | 13 tw for both recorded | **identical** — no separation |
| declared pitch of para 1 (`w:before` 0 + `w:line` 13) | 13 tw | 13 tw | identical (`24DEC-…415.md:98-100` for the shape) |
| first-run size | 11, 11, 11, 12, 15, 15, 15 pt | 11, 11 pt | 11 pt in both (`413/414/415` vs `65`/`telugu-03`) |
| `w:pgMar w:top` | 827, 1190, 1230, 2030, 5230, 5630 | 1190, 1316 | **1190 in both** (`20_numbered` gainer, `65` loser) |
| Google first-line dy (pt) | 9.82–15.03 | 10.12, 11.10 | both losers inside the gainer range |
| dy/size | 0.893–1.002 | 0.920, 1.009 | `telugu-03` 0.920 sits inside (gainers 0.893–1.002; `601` 1.002) |
| LibreOffice med_dy | 0.0–0.1 | 0.0 | identical |
| page count | 1, want 1 | 1, want 1 | identical (only the arm makes `eq-matrix-05` 2) |
| checks offered (`total`) | 42 for all 8 | 44, 42, 47, 42, 42 | 42 in both |
| HEAD failed-check count | 1, 1, 1, 2, 3, 3, 4, 6 | 3, 5, 6, 8, 9 | 3, 5, 6 in both |
| HEAD passed fraction | 0.857–0.976 | 0.786–0.936 | overlap 0.857–0.936 |
| store `med_dy` / `n_out` (displacement) | 15.8–106.7 / 2–28 | 24.4–110.2 / 5–54 | all losers inside the gainer range |
| number of paragraphs the arm rewrites | recorded for 3 docs only (`415`: 2, `20_numbered`: 30, `eq-matrix-05`: 4) | **not recorded for any loser** | untestable |

The nearest thing to a signal, and why it is not a separator: at the same 11 pt and the same 13-tw
box, the two recorded losers have a larger first-line dy (11.10, 10.12 pt) than the three 11-pt
gainers (9.82 pt) — consistent with the per-face residue `24DEC-…415.md:218-221` names ("at 11 pt the
nine documents span 9.82–11.10 pt for the *same* size and the *same* 13-twip box … the residue is
per-face"). But the gainer `601_fillable_admission_form` has the highest dy/size of the whole 26-doc
table (1.002, `:209`), so no threshold on that ratio keeps all 8.

### What the arm's own mechanism says the variable is

`…ATTEMPT-8…md:56-58`: the remaining losses are "content moved by the auto box where the substitute
face's line height is wider than the engine's `AUTO_LINE_EM` 1.15". The guard only replaces the
paragraphs where `b = pitch − boxTw < 0` (`…ATTEMPT-8…md:14-19`; `…ATTEMPT-10…md:37-39`), so the
paragraphs the arm actually rewrites are exactly those with `pitch > 1.15·size`. Attempt 10 records
the count of those for three documents under the `autoLineMax=13` reading — `415`: 2, `eq-matrix-05`:
4, `20_numbered`: 30 (`…ATTEMPT-10…md:42-44`) — and the paragraph-level cause of the refusal on
`eq-matrix-05`: `w:ind w:right="6004"` on 156 → 204 paragraphs, still present in the bytes
(`…ATTEMPT-10…md:48-49`, table at `:33`). No count is recorded for `600`, `65`, `76`, `magazine` or
`script-telugu-03`.

## The one measurement that would decide it

One conversion of the 13 documents through the fixed `variant-convert.py` with
`-Dp2w.lineRule=autoflow -Dp2w.autoTight=skip`, then, per document:

1. **count** the paragraphs whose emitted `w:spacing` carries `w:lineRule="auto"` (the ones the tight
   guard did not skip), and
2. **sum** for those paragraphs `w:before + w:line − (exact hairline box)` in twips — the total
   vertical growth the arm adds to the page, split by the paragraph's substituted face.

If that per-document total (or the rewritten-paragraph count) does not order the 8 against the 5, no
document-level property of this kind separates them and the arm has to be scoped on the face (the
per-face line height), not on a document property. The counts exist today for 3 of the 14 documents
and for none of the 5 losers, so the question cannot be answered from the recorded data.

## Caveats (recorded, not inferred)

- The committed `tools/engine-verify/--help/<doc>.docx` matches the store's `docxml` for 8 of the 14
  (`410`, `413`, `414`, `415`, `601`, `checkbox-acroform-08`, `checkbox-blank-05`, `76_devanagari_table`)
  and does **not** match for `20_numbered`, `600`, `65`, `magazine-2col-pullquote-spanning`,
  `script-telugu-03`, `eq-matrix-05`. The store-vs-HEAD disagreement on this set is itself recorded
  (`…ATTEMPT-8…md:66-76`, refuted as an arm artefact in `25DEC-VARIANT-CONVERT-…md:41-45`). I therefore
  did not use any number read out of those committed `.docx` files in the table above; the first-run
  **face** of the 13 is not recorded in the findings at all (not stated), so face could not be tested.
- Attempt 9 reports 21 documents "gained a check" and 8 "became clean"; the per-document gain numbers
  for the 8 gainers are not tabulated — only that they are clean, i.e. at HEAD they offered 42 checks
  each and passed 36–41 of them.
- The ledger and the findings disagree on the row state: `ATTEMPTS.json` row `defect-group-big:gate`
  reads `"attempts": 8` with a 25 Dec entry saying it was reopened, while `…ATTEMPT-10…md:54` records
  10 of 10 → SKIPPED. Not needed for this question; noted because the question cites attempt 9.

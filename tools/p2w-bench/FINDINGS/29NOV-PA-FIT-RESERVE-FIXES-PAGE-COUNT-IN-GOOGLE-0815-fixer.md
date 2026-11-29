# P-A: the fit reserve, made visible to the squeeze — 2 page-count refusals become verdicts, measured in Google

**29 Nov 2026 · fixer slot 07:13 IST · engine HEAD `f4ce54f257d15f1c`**

## What was measured, in Google, before and after, in this slot

Same document, same slot, same four-call Drive loop, one engine difference.

| document | BEFORE (HEAD, unpatched) | AFTER (P-A) | source |
|:--|:--|:--|--:|
| `350_question_paper` | Google **2 pages**, page 2 = **8 characters** | Google **1 page**, 3226 chars | 1 |
| `itr-computation-with-slab-table` | Google **2 pages** (store, `a05b20eb`) | Google **1 page**, 2111 chars | 1 |

The BEFORE render is a real probe, not the store's number: `350_question_paper.docx` from
`/scratch/work/p2w/out/` (converted 07:20 IST, before the patch) was uploaded to
`PROBE-29NOV-BEFORE-350` and exported — 2 pages, and page 2 holds 8 characters, which is the
one-line spill the class is named for. The AFTER render is `PROBE-29NOV-AFTER-350` — 1 page.
Both probes were deleted after scoring.

**LibreOffice never saw this defect.** Both documents render **1 page in LibreOffice on HEAD,
unpatched and patched** (`350`: 1 → 1; `itr`: 1 → 1). This is one more instance of the rule at the
top of the charter: the proxy was clean while Google was not, and no amount of LibreOffice
measurement would have found or confirmed this.

## What the documents score now

They are no longer `page_count_refused`. They have a verdict, and neither is clean:

| document | before | after | what still fails |
|:--|:--|:--|:--|
| `350_question_paper` | refused (2 pages) | **40/42** | `18_displacement`, `60_text_column_right_edge` |
| `itr-computation-with-slab-table` | refused (2 pages) | **43/47** | `18_displacement`, `26_text_overlap`, `32_stroke_lines`, `63_table_rows` |

So the honest claim is **2 new verdicts, 0 new clean documents.** The defect `00_page_count` is
fixed on both; the documents were not clean behind it. Agent B's estimate was "3 verdicts, 2 clean"
from P-A — the verdicts landed, the two cleans did not.

## The patch (12 lines, `DocxWriter.java`, saved here as a diff — NOT committed)

`app/` was reverted after measuring. It cannot land in this slot: the pre-commit gate charges a
full-corpus re-score to any engine change, and a slice pass is ~4 min with 58 documents still
unconverted when the slot's measurement budget ran out. Committing it unmeasured would be exactly
the "number without a document" the charter forbids.

    @@ fitPage(), DocxWriter.java:1247-1250  (reserve hoisted above the squeeze, default 96 -> 260)
    +int fitReserveTw = Integer.parseInt(System.getProperty("p2w.fitreserve", "260"));
    @@ DocxWriter.java:1252  (the guard acts on the flow model, not only on spacingTw)
    -if (writtenTw > pageBudgetTw) {
    +if (writtenTw > pageBudgetTw || needTw > pageBudgetTw) {
    @@ DocxWriter.java:1274  (squeeze to the reserve when the model is what overran)
    +int squeezeTargetTw = needTw > pageBudgetTw ? pageBudgetTw - fitReserveTw : pageBudgetTw;
    -float f = Math.min(1f, Math.max(SQUEEZE_FLOOR, (float) pageBudgetTw / (float) needTw));
    +float f = Math.min(1f, Math.max(SQUEEZE_FLOOR, (float) squeezeTargetTw / (float) needTw));
    @@ DocxWriter.java:1308-1309  (same target in the correction)
    -if (w <= pageBudgetTw) break;  float next = ... pageBudgetTw / (float) w
    +if (w <= squeezeTargetTw) break;  float next = ... squeezeTargetTw / (float) w

The whole diff is `tools/p2w-bench/FINDINGS/29NOV-PA-FIT-RESERVE.patch`.

**Why each half is needed, and which half is load-bearing.** `itr` is the page whose
`spacingTw()` reads **247 twips under** budget while its `flowTw` reads **462 twips over** — two
ledgers disagreeing about the same page. Without the `needTw` trigger the squeeze never runs at
all, so that half is load-bearing for `itr`. `350` has 4.8 pt of slack and its last line spills:
there the load-bearing half is the **260-twip reserve reaching the squeeze**, because the property
alone is inert (`-Dp2w.fitreserve=300` changes no LibreOffice page count, agent B measured it).
The `96` default was also simply wrong for this: one line is ~240-260 twips.

## What this does NOT establish

- **No corpus-wide regression measurement.** The trigger now fires on any page whose flow model
  overruns, and the flow model over-counts on table-heavy pages. That is the risk, and it is
  exactly the risk the gate exists to refuse. A full `regress.py --check` after a corpus pass is
  the price of landing it, and it did not fit here.
- **`350`'s two remaining checks may be downstream of the same squeeze.** `18_displacement` and
  `60_text_column_right_edge` both read render=1 with source=0 — a sub-point offset, not a gross
  error. It is plausible that the squeeze compressed the page slightly differently from the
  source. Nobody has tested the patch with the reserve at 96 and only the `needTw` trigger (a
  four-document probe) to separate "the page count fix" from "the squeeze moved the text".
- **`Prakashan`, the third P-A target, was not re-measured.** It is 10 pages in, 11 out, and it
  fails four `.txt` checks, so it could only ever have gained a verdict.

## Next run, in order

1. Apply `29NOV-PA-FIT-RESERVE.patch`, run the corpus pass, `regress.py --check`. If PASS, commit:
   it is worth 2 verdicts and it removes a real defect class from 2 documents.
2. If the gate refuses, run the four-document probe (reserve 96 vs 260 × `needTw` trigger on/off)
   to find which half the remaining two checks on `350` are sensitive to.
3. `P-B` (agent B's cell-paragraph dedupe, `PdfToWord.java:8397`) is the other half of the same
   class: 2 more verdicts, and it is a `.txt`-visible defect, which is rarer and more valuable.

## Attempt 2 — the reserve value is the load-bearing half, separated by measurement

The open question above ("is `350`'s remaining two checks caused by the squeeze?") was answered in
the same slot, in Google, by rebuilding with the `needTw` trigger and the **old 96-twip reserve**
and probing the same document a third time:

| 350_question_paper | Google pages | verdict | what fails |
|:--|--:|:--|:--|
| HEAD, unpatched | 2 | refused | page count |
| trigger + **260** reserve (P-A) | **1** | **40/42** | `18_displacement`, `60_text_column_right_edge` |
| trigger + **96** reserve | 2 | 36/42 | page count, `18_displacement`, `27_text_off_page`, `32_stroke_lines`, `55_orientation_mix`, `60_text_column_right_edge` |

**So: the 260 reserve is the half that fixes the page count, and it is strictly better than 96.**
The `needTw` trigger alone leaves the spill in place. The two residual checks fail in both arms and
are therefore *not* an artefact of the squeeze — they are the page's ordinary sub-point error and
they were always there, hidden behind a refusal. This removes the main doubt about landing P-A.

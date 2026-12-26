# 26 DEC — `defect-group:colour` attempt 6/6: THE PAGE-SLACK-GATED FLOW BOX IS REFUTED IN GOOGLE — THREE PAGE-COUNT REFUSALS — AND THE ROW IS SKIPPED AT ITS LIMIT

**Run:** fixer, 26 Dec 15:19 IST slot · **Row:** `defect-group:colour`, frozen ·
**Outcome: reverted** · **Stage:** B — Google refused (page count) **0 of 244**, LibreOffice
refused **0 of 244**; snapshot **10 of 68 frozen rows still open** at the start, **9** at the end
(this attempt closes the row by its limit, not by a landing).

## What attempt 5 left

Attempt 5 landed the per-baseline colour-mark pick with a 1.0 pt mark-separation margin
(`FINDINGS/26DEC-COLOUR-ATTEMPT-5-...md`): `text-held-twice-shadow-text` gained
`13_text_colours` in both renderers. `13_text_colours` therefore fails on **33 of 244** Google
records (was 34).

## The arm, and why it is a different arm from attempts 1-3

Attempts 1-3 routed every anchored `wps:wsp` box to flow text (`anchorBox()` → `flowFromBox()`)
because Google's importer does not export the text of an anchored text box at all
(`FINDINGS/21DEC-GOOGLE-DOES-NOT-EXPORT-TEXTBOX-TEXT-AT-ALL-21DEC-agent.md`). As a default it was
refused: LO 12 documents worse (attempt 2), then **five Google page-count refusals** (322, 330,
400, magazine-2col-pullquote-spanning, Prakashan) — a hoisted line occupies flow height on a page
that has none left.

This attempt keeps the call swap and adds **one guard**: hoist only when the page's own budget
still has room for the line the hoist adds.

    DocxWriter.anchorBox():  before the anchor is written,
        if (!ctx.flowBoxIn && ctx.budgetTw > 0) {
            int needTw = (int) Math.round(b.size * LINE_FACTOR * TWIPS_PER_PT);
            if (ctx.budgetTw - ctx.flowTw >= needTw + 200) {
                ctx.flowBoxIn = true;
                try { flowFromBox(sb, p, b, ctx); } finally { ctx.flowBoxIn = false; }
                return;
            }
        }

`ctx.flowBoxIn` is the recursion guard (`flowFromBox` calls `anchorBox` at three sites). One
file, 15 lines.

## Measured

Built (`build-engine.sh`, 8 s), corpus converted 244/244 (3.9 min, engine `fc17700fd42d6e34`),
`corpus-changed.py --record`: **24 of 244 `word/document.xml` moved** (attempt 3's ungated arm
moved 22).

Google (primary): release `p2w-slackflow-26dec` (24 `.docx`),
`gcheck.py --tag p2w-slackflow-26dec --suffix sf26a --stems-from <first 12> --jobs 4`
— **9 scored of 12, 3 refused**:

| document | HEAD | this arm | change |
|---|---:|---:|---|
| `322_mutual_fund_factsheet` | 35/47 | **REFUSED 2 pages for 1** | page count |
| `330_cad_drawing_sheet` | 43/47 | **REFUSED 2 pages for 1** | page count |
| `400_comic_page_speech_bubbles` | 35/42 | **REFUSED 2 pages for 1** | page count |
| `20_numbered_list_separate_column_txtpos` | 36/42 | **42/42 CLEAN** | +6 checks |
| `323_credit_card_statement` | 36/47 | **42/47** | +6 |
| `311_fir_police_form` | 42/47 | **44/47** | +2 |
| `331_pid_diagram` | 33/42 | **35/42** | +2 |
| `65_two_col_full_width_figure_caption` | 34/42 | **36/42** | +2 |
| `66_two_col_footnotes_bottom` | 35/42 | **36/42** | +1 |
| `305_vaccination_certificate` | 39/47 | 39/47 | — |
| `041122-Account_Opening_Form` | 26/47 | 26/47 | — |
| `350_question_paper` | 39/42 | 39/42 | — |

**No document lost a check among the 9 scored, and 6 gained.** The arm is still refused: **Google
refusals 0 → 3**, the same three documents the ungated arm refused, so the slack guard does not
prevent the refusal. Under Stage A a change that takes Google refusals above zero cannot land
whatever it clears.

`regress.py --check` never ran on the arm because the refusal decides it first.

## Reverted

`DocxWriter.java` and `benchmarks/` back to HEAD, engine rebuilt `86cd59adce42ed88`, corpus
reconverted 244/244 (1.8 min), `corpus-changed.py --record`: 5 changed — the five documents the
landed attempt-5 colour change owns. Store restored from HEAD (the 12 arm records are gone).

## What this attempt proved

The three refusals are not about the *page's remaining budget in the writer's model*. The writer's
own slack test (`budgetTw - flowTw`) passed on all three at the moment the box was hoisted and
Google still laid the hoisted line onto a second page. So the overflow is in Google's line box,
not in the writer's charge — the same shape as the 17 Dec finding (Google lays its own box,
`r*size`, whatever the writer declared). A next attempt on this family would have to gate on
Google's laid height, not on the writer's budget; that is a new measurement, not a dose.

## The row

`skip.py --attempt defect-group:colour` → **attempt 6/6 → SKIPPED at its limit**. `snapshot.py`:
68 frozen, **9 still open** (was 10). `classpick.py` still refuses with PENDING FIRST — the gate
is the snapshot, and nine frozen rows remain.

## Agents (2 of 2)

* `frozB-01` — read-only closability audit of the 9 open frozen rows on the pushed state (before
  this attempt's skip): attempts/limit and own-check failing counts for each, and whether any row
  is at a measurement-closure. Found: no row's own check is at 0 of 244; three rows (encoding,
  image, stamp) own no Google check at all (vacuous); `defect-group-big:field` is the cheapest
  (3 of 244 failing, 7 attempts left).
* `fieldA-01` — read-only read of the `51_field_values` check and the three documents it fails.
  Found: **no lever** — the value is present and displaced (601 and checkbox by the page-pitch
  construct, Account by the 1-pt `w:sz` floor), and both levers were already measured and refused
  on the font row.

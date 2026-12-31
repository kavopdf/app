# 18_displacement attempt 107 (01 Jan 2027) — the auto-line over-read, scoped to the page whose squeeze it alone decides. REFUTED, 5 new page-count refusals.

**One line.** `spacingTw()` reads a rewritten page's `w:line="240"` as 240 twips whatever `lineRule`
says, and under `lineRule="auto"` the reader lays `AUTO_LINE_EM * size` (138–184 tw for the 6–8 pt
lines on 334's page). Correcting that sum **only where it is the whole overrun and so is what fires
the squeeze ladder** moves 33 of 244 documents: **Google clean 46 -> 46 (0 gained), 5 NEW
page-count refusals, 3 checks lost**. Reverted.

---

## The lever

Attempt 74 (30 Dec) applied the same correction as `pageSpacingTw = spacingTw(pg) - autoLineOverTw(pg)`
at **all ten** `spacingTw(pg)` call sites and was refuted: 35 moved, 3 new page-count refusals, 2
documents lost `59_shape_anchor`, 0 clean. This attempt keeps the arithmetic and narrows the scope to
the single decision it changes.

Change (one site, `DocxWriter.java`, the rewrite pass's own page sum):

```java
int autoTw = spacingTw(pg);
int autoOverTw = autoLineOverTw(pg);
if (autoOverTw > 0 && autoTw > pageBudgetTw && autoTw - autoOverTw <= pageBudgetTw) {
    autoTw -= autoOverTw;
}
```

plus two new helpers next to the existing `autoBoxDeficitTw`:

* `autoLineOverTw(CharSequence xml)` — sums over the page's **top-level** auto paragraphs (cells and
  text boxes skipped, exactly as `spacingTw` skips them);
* `autoLineOverOfParagraph(xml, from, to)` — `max(0, line - round(line/240 * AUTO_LINE_EM * maxSz/2 * 20))`.

**Checked against the writer's own trace before it was built.** On the HEAD build's
`334_patent_document` `word/document.xml`, the Python reproduction of the same arithmetic sums
**1622 tw** over the 28 paragraphs; the 30 Dec instrumented run printed `auto-exact` **1621 tw**.
The two agree to one twip.

## Measured

Engine `a4c4f1ea2c592d12`, 244/244 converted, **33 of 244 `word/document.xml` moved**, all 33
measured in Google (release `p2w-att107-autolineover-1jan`, suffix `att107autoline`).

| | before | after |
|---|---:|---:|
| Google clean, every check | 46 | **46** |
| page-count refusals, Google | 0 | **5** |
| checks gained | — | 12 documents |
| checks lost | — | 3 documents |

**The 5 new refusals** (all were `status: ok` at HEAD): `041122-Account_Opening_Form`,
`332_bom_on_drawing`, `Account_Opening_Form_Fillable_filled`, `Prakashan_Print_Fidelity_Handbook`,
`itr-computation-with-slab-table`.

**The 3 lost checks:** `334_patent_document` `59_shape_anchor`, `382_architecture_diagram`
`59_shape_anchor`, `journal-2col-with-footnotes` `47_margins`.

**The lever is real and lands where it is aimed.** Two documents GAINED `18_displacement` outright —
`boq-horizontal-rules-only` (41/42, only `45_char_accuracy` left) and
`itr-computation-with-slab-table` — and `334_patent_document`'s `w:before` went 4938 -> 5493 tw, so
the 25.93 pt gap it was built for was repaired: the `Dated this 18th day of March 2024` line moved
from -25.93 pt to inside tolerance. It still went 41/42 -> 40/42, because the page re-lay cost it
`59_shape_anchor` — the same loss attempt 74 measured on the same document.

**What it proves.** The auto-line over-read is a real engine defect and correcting it does repair the
one clause-3 tail in the class; but the correction re-lays the whole page, and a page re-laid is a
page whose page-anchored shapes move. **No scope that removes the squeeze was found that does not
also re-lay** — the two are the same event. Do not rebuild this arm without a guard on the shape
anchors, which this run did not find.

## Scope note

The sub-agent census predicted 2 documents in scope (`334_patent_document`,
`report-2col-table-spanning-both-columns`). Measured: **33**. The predicate
`autoTw > budget && autoTw - over <= budget` is far wider than "the over-read trips the ladder",
because a page only needs to be a few twips over its budget for `f = budget/bestWritten` to fall
below 1. Any future scope on this lever must be written from a measured count, not from the
prediction.

---

## What the two sub-agents found (read-only, 2 deployed)

* **A — the residual census of the 46 solo-`18_displacement` documents** (`01JAN-18_DISPLACEMENT-
  RESIDUAL-CENSUS-46-SOLO-DOCS-01JAN-agent.md`). No mechanism in the class has an expected gain
  above 2 documents. 35 of the 46 are a contiguous-suffix offset of +2.8…+33.3 pt whose boundary is
  a single table row, and every lever on that shape (row height, staircase rung, spacer exact line,
  face box, cell box) is refuted with "no docx-visible predicate separates the losers from the
  keepers". Only **one** of the 46 fails clause 3 alone: `334_patent_document`. 15 of the 46 carry
  phantom 100–566 pt "block moves" that are a ≤3-char token mispairing in the instrument, not a
  displacement. 9 write the source page footer as a flow body paragraph.
* **B — the regress gate audit** (`01JAN-REGRESS-GATE-AUDIT-ONE-REPORT-INTEGER-01JAN-agent.md`).
  `regress.py`'s "loses fidelity" refusal compares one **report-only** integer, `displacement.n_out`
  (`verify_google.py:6522` "It is a report and never a verdict"), against HEAD's committed store, with
  **no tolerance** — +1 run refuses — and it is one-sided: any single loss is fatal even when the same
  document gains a check. Three named false-refusal mechanisms exist (a count clause with no
  `checks_stamp` guard; `n_out` compared without `runs_matched`; a stale row's `_cf is None`). All
  three are **latent today: 0 of 244**. The gate measures what its own rule says; the rule is narrower
  than "no document gets worse". Nothing was changed on the strength of it.

## State after this run

Engine `0bb317f05f7da4c8`, corpus reconverted 244/244, both stores restored to HEAD.
Google clean **46 of 244**, LibreOffice **80 of 244**, refused **0 / 0**, .txt **243 of 244**.
`regress.py --check` PASS, txt gate PASS. Attempt 107 recorded on `18_displacement` as **reverted**,
33 of 244 moved.

# f6814b7a: the "deficit ≤ 12.5 %" narrowing (C3) is refuted, and a byte-diff proves why it had to be

**01 Dec 2026, fixer slot 03:57 IST. Engine tree `f4ce54f257d15f1c` → candidate `032b6f5dbb32aad2`.**
Measurement only. **No engine change kept** — the tree is byte-identical to HEAD.

## 0. The answer in one paragraph

`f6814b7a` costs 9 documents (measured 30 Nov, paired 9-of-9). The obvious narrowing is to fire the
LINE_BASE law only where the shortfall is small — add `deficitTw * 8 <= rowHeightTw` (≤ 12.5 % of the
row) to the existing `deficitTw * 4 <= rowHeightTw` (≤ 25 %). A sub-agent measured that narrowing at
**6 of the 9 fixed, 74 at 4.67**. **It is wrong.** Converted on the real corpus, the narrowing changes
**15 of 214 documents** and the nine regressions are **not among the ones it changes in the right
direction**: seven of the nine are byte-identical to HEAD, so their score cannot have moved at all.
Paired measurement of all 15 changed documents: **2 better, 1 worse, 12 unchanged.** The nine stay
regressed. Rejected, not committed.

## 1. Why the sub-agent's C3 arm was wrong, and how a byte-diff caught it

The sub-agent built a `CB_MODE` switch and reported a full 10×6 score matrix. Its `old` and `new`
arms reproduce the 30 Nov table exactly, so the harness was validated — on those two arms. Its `C3`
column does not. It reports `marksheet` 2.15 → 4.26 and `68_journal` 5.29 → 5.29, but C3's own
predicate **cannot reach** those documents' regressing cells: the geometry table the same agent
measured puts `marksheet`'s big-box rows at `deficit/H = 10.0 %` and `68`'s hairline rows at
19.5 %. A 12.5 % bound keeps the first and drops the second, so neither can produce the number
claimed.

The independent check is cheaper than any score: **convert the corpus on both engines and hash
`word/document.xml`**. The branch writes one attribute; if the attribute did not move, the document
cannot have moved.

    docx compared: 214   changed: 15   identical: 199

Those 199 are excluded from measurement by construction — not by trust. Direct confirmation on five
of the nine the agent claimed to have fixed:

    marksheet-subject-left-marks-right   head=decf47c0a80f  c3=decf47c0a80f  IDENTICAL
    68_journal_wide_table_spanning       head=21ca23072ff8  c3=21ca23072ff8  IDENTICAL
    salary-slip-corporate                head=f299ba1baea9  c3=f299ba1baea9  IDENTICAL
    itr-computation-with-slab-table      head=7c01ba801497  c3=7c01ba801497  IDENTICAL
    gst-invoice-3line-items              head=010461c417e4  c3=010461c417e4  IDENTICAL

## 2. The paired measurement of all 15 that did change

Same pod, same source PDFs, both arms rendered with `soffice` and scored by `p2w.position(...)["shares"][5]`,
worst page. **The `head` arm reproduces the 30 Nov table to two decimals on every document it overlaps**
(`370_offer_letter` 8.58, `600_reviewed_invoice` 62.40, `76_devanagari_table` 8.04, `purchase-order`
16.80) — the instrument is sound on this arm.

| document | head | C3 | verdict |
|:--|--:|--:|:--|
| purchase-order | 16.80 | **16.63** | better 0.17 |
| 600_reviewed_invoice_with_annotations | 62.40 | **62.37** | better 0.03 |
| 75_merged_header_cell_three_columns | 7.56 | **7.62** | **WORSE 0.06** |
| 370_offer_letter | 8.58 | 8.58 | unchanged |
| 76_devanagari_table | 8.04 | 8.04 | unchanged |
| 041122-Account_Opening_Form | 98.65 | 98.65 | unchanged |
| 300_prescription_rx | 0.06 | 0.06 | unchanged |
| 302_radiology_report | 0.00 | 0.00 | unchanged |
| 323_credit_card_statement | 0.00 | 0.00 | unchanged |
| 363_warranty_card | 10.58 | 10.58 | unchanged |
| 364_event_ticket | 0.25 | 0.25 | unchanged |
| 40_devanagari_shaping_font | 10.41 | 10.41 | unchanged |
| Account_Opening_Form_Fillable_filled | 97.62 | 97.62 | unchanged |
| Prakashan_Print_Fidelity_Handbook | 98.19 | 98.19 | unchanged |
| balance-sheet-two-columns-of-figures | 0.57 | 0.57 | unchanged |

**2 better, 1 worse, 12 unchanged.** `75_merged_header_cell_three_columns` is worse, so the commit
gate would refuse it on its own — a change that costs a document to buy 0.17 on another is exactly
what the ratchet exists to stop.

## 3. The structural reason C3 cannot work

The nine regressions are caused by cells whose `deficit/H` is **already inside the new bound**:

    74_balance_sheet (the win)   10.0 %      <- the branch must fire
    marksheet big-box rows       10.0 %      <- the branch must not
    itr-computation              10.0 %
    gst-invoice                  9.8 %
    370_offer_letter            13.6 %
    purchase-order              15.0 %

A bound at 12.5 % is *above* the deficit of the documents that must be excluded and *below* the
13.6–15 % of two that must be included. **Every threshold on `deficitTw` interleaves the two sets**,
because the win and the loss are at the same ratio. This is the same conclusion the 28 Nov relay
reached from the Google side (`18-displacement-GOOGLE-CELL-BEFORE-RESPONSE-AND-PATCH-C-REFUTED-2200-relay.md`):
Google's response to a cell's `w:before` is non-linear, so a rule keyed on the shortfall alone has no
monotone effect to exploit.

**The discriminator is not in the tuple `(rowHeightTw, cellBeforeTw, cellBoxTw, vspan, deficitTw)`.**
It has to come from outside it — column count, ruled-grid vs layout table, or a subitem marker. That
is the next attempt, and it should be measured with the byte-diff filter first (§1), because the
filter costs two conversions and settles "can this document move at all" before any score is spent.

## 4. What was measured and what was not

**Measured:** 214/214 conversion on both engines; the `document.xml` hash of all 214 on both arms;
the 15 changed documents scored on both arms in one pod; the head arm reproducing the 30 Nov table.

**Not measured:** the **Google** arm. Every number above is a LibreOffice proxy, which the 28 Nov
relay shows disagrees with Google by up to 5.4 pt on the same bytes. The verdict (reject) does not
depend on the proxy being right — a change that is neutral-or-worse on the proxy has nothing to
recommend it — but a *kept* change would need the Google arm before it counts.

**Not done:** the full 213-document re-score on `032b6f5dbb32aad2`. It was not needed: 199 documents
are byte-identical, and the 15 that are not were scored directly. The engine was reverted, so the
stamped corpus is back to `f4ce54f257d15f1c`.

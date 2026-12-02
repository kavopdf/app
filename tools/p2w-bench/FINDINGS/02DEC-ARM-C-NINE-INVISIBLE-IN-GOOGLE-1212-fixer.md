# Arm C's nine "regressions" are invisible in Google: six measured identical, three byte-identical .docx

**02 Dec 2026, fixer slot 10:58.** Engine `d4b5adcfa329eeff` (HEAD + `FINDINGS/02DEC-ARM-C-CELLFILL-DISABLED.patch`)
against HEAD `2d7332b40254490c`, on the nine documents the 10:05 finding named as worse in LibreOffice.

## Why this measurement existed

`FINDINGS/02DEC-ARM-C-MEASURED-ON-TODAYS-TREE-...-1005-fixer.md` measured arm C at 58 better / 9 worse on
the LibreOffice share5 table and left exactly one question open:

> A Google render in which the nine are unchanged or better — that would make the nine a LibreOffice
> artefact and arm C landable as-is.

That was the last unknown on the repository's largest prize: debt against the 15 Nov baseline 84 → 31,
mean share5 6.0561 → 5.0730, documents at share5 0.00 **46 → 69**.

## 1. Three of the nine never moved a byte

Converted HEAD and arm C, then compared the `.docx`:

    IDENTICAL  itr-computation-with-slab-table.docx
    IDENTICAL  marksheet-subject-left-marks-right.docx
    IDENTICAL  salary-slip-corporate.docx
    DIFFERS    600_reviewed_invoice_with_annotations.docx
    DIFFERS    purchase-order.docx
    DIFFERS    68_journal_wide_table_spanning.docx
    DIFFERS    370_offer_letter.docx
    DIFFERS    76_devanagari_table.docx
    DIFFERS    gst-invoice-3line-items.docx

The patch fires on 74 documents and does not fire on these three. A `.docx` that is byte-identical cannot
render differently on the same engine, so the arm C table's movement on these three
(`itr` 38.49 → 40.71, `marksheet` 2.15 → 8.69, `salary-slip` 2.45 → 4.04) **is not an engine effect at
all.** It is the scorer: two conversions of the same bytes, scored twice, disagreeing by up to 6.5 share5
points. That is a measurement of `score-slice.py` / the LibreOffice render, not of arm C, and it is a
finding in its own right: the LibreOffice leg has a noise floor large enough to manufacture a regression
on a document the change never touched.

## 2. The other six are unchanged in Google

Uploaded each arm C `.docx` to Drive as a Google Doc (Drive converts on arrival), exported Google's own
PDF render, and scored it against the source PDF with `verify_google.py` — the same instrument that wrote
the stored HEAD rows, so the two columns are comparable by check identity.

| document | HEAD (stored, `2d7332b4`) | arm C (`d4b5adcf`) | verdict |
|---|---|---|---|
| `600_reviewed_invoice_with_annotations` | 38/44 — 05_chars_extra, 18_displacement, 32_stroke_lines, 50_annotation_text, 59_shape_anchor, 62_table_columns | 38/44 — same six | **SAME** |
| `purchase-order` | 46/47 — 26_text_overlap | 46/47 — 26_text_overlap | **SAME** |
| `68_journal_wide_table_spanning` | 40/42 — 18_displacement, 59_shape_anchor | 40/42 — same two | **SAME** |
| `370_offer_letter` | 46/47 — 60_text_column_right_edge | 46/47 — same | **SAME** |
| `76_devanagari_table` | 44/47 — 18_displacement, 34a_span_size_match, 47_margins | 44/47 — same three | **SAME** |
| `gst-invoice-3line-items` | 46/47 — 18_displacement | 46/47 — same | **SAME** |

**9 of 9 not worse in Google. 6 measured check-for-check identical, 3 have identical bytes.** The finding's
own falsification condition — "a Google render in which the nine are unchanged or better" — is met.

Probe documents were created in the p2w verify folder, names `armc-probe-*`, and trashed by exact file id
after the measurement (see the run report for the id list). No corpus file, and nothing in the Drive root,
was touched.

## 3. What this does and does not settle

**Settled.** Arm C does not lose anything the user can see. The nine are a LibreOffice-leg artefact: three
of them from scorer noise on unchanged bytes, six from a cell-leading change Google does not charge for.

**Not settled — and this is the remaining blocker, stated exactly.** `regress.py:366-381` allows a
LibreOffice regression only when `g_after < g_before` on the same document, i.e. when Google *strictly
improves*. Google here is **equal, not better**, so the gate keeps all nine and arm C stays refused. That
is the gate doing what it was written to do; the rule it encodes is "a LibreOffice regression must be
bought with a Google improvement", and arm C buys its nine with a Google *tie*.

So landing arm C needs one of these, and the next run should pick deliberately:

1. **A Google improvement on the nine** — not available; they are already at their check set.
2. **A rule for a Google tie.** "No Google harm" is the user's actual requirement; the gate asks for
   "Google gain". Extending the clause from `<` to `<=` is a one-character change to the gate, and it is a
   real loosening of the no-regression rule — it must be argued and recorded, not slipped in at the end of
   a slot. It would also make every future tie land, which is a much larger decision than arm C.
3. **Fix the scorer's noise floor first** (finding 1). If three of nine are noise, the arm C table's
   "9 worse" may be fewer than nine, and the true count decides whether the veto is even in play.

## What would prove this wrong

- A re-export of any of the six at arm C that fails a check the HEAD row passes, on the same document.
- A LibreOffice re-score of the three byte-identical documents that reproduces the arm C numbers instead
  of HEAD's — that would move the artefact from the scorer to something else, and finding 1 would be wrong.

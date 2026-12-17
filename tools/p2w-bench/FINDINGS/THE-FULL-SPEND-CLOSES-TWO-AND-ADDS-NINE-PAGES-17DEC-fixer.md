# PAGE-COUNT — spending the whole table gap closes 2 of 7 Google refusals and adds 9 pages to 3 others

**Run:** fixer (`:10` relay), 17 Dec 2026, slot claimed 14:58 IST on `cc26032089ec6e51`.
**Stage:** A. Live numbers at claim, read from the tools, not from memory:
`gverify.py --report` → `google 7 of 242 refused (page count), libreoffice 0 of 244`.
`pending.py` → 151 rows, 7 of them `[page-count]`.
**Rows worked:** all seven Google page-count refusals, in one arm.
**Outcome:** the arm is measured end to end on every one of the seven through Google Docs. It
**closes two rows and adds nine pages to three documents**, so it does not land. The tree is
reverted to HEAD and the corpus cache is rebuilt on `cc26032089ec6e51`.

---

## 1. What was measured, and how

The seven refusals, and their stored Google page counts. Every one of the seven `.docx` files in
the current build hashes to the `docxml` its refusal record was measured against, so the head
column is a current measurement and not a stale one (checked, 7 of 7 MATCH):

| document | source pages | Google (head) |
|---|---:|---:|
| `041122-Account_Opening_Form` | 9 | 12 |
| `Account_Opening_Form_Fillable_filled` | 9 | 12 |
| `Prakashan_Print_Fidelity_Handbook` | 10 | 12 |
| `330_cad_drawing_sheet` | 1 | 2 |
| `eq-matrix-05` | 1 | 2 |
| `itr-computation-with-slab-table` | 1 | 2 |
| `script-devanagari-heavy-08` | 1 | 2 |

Two arms were built, converted, and put in front of Google Docs through `gpage-local.py` (one
`upload` → `s3key` per file, one Drive round trip per arm, every Drive copy deleted):

* **Arm A — the whole gap.** `spendTw = wantTw` in the table-spacer path
  (`DocxWriter.java`, `SPACER_SPEND_FRAC = 1.0f`). This is the arm the 15 Dec relay recommended
  as "measured and safe to land by whoever has the measurement budget".
* **Arm B — the whole gap where the page can hold it.** `spendTw = min(wantTw, max(0.70*wantTw,
  roomTw))`, i.e. the landed floor wherever the page has no room, the whole gap wherever it has.

Both keep `before + line = spacerTw` to the twip, so LibreOffice and Word lay the page they always
laid. Verified: all seven render at the source's page count under `soffice` on both arms.

## 2. The measurement

Google page counts, same instrument, same source PDFs:

| document | source | head | Arm A (whole gap) | Arm B (room-clamped) |
|---|---:|---:|---:|---:|
| `330_cad_drawing_sheet` | 1 | 2 | **1** | 2 |
| `script-devanagari-heavy-08` | 1 | 2 | **1** | **1** |
| `eq-matrix-05` | 1 | 2 | 2 | 2 |
| `itr-computation-with-slab-table` | 1 | 2 | 2 | 2 |
| `041122-Account_Opening_Form` | 9 | 12 | **14** | 12 |
| `Account_Opening_Form_Fillable_filled` | 9 | 12 | **14** | 12 |
| `Prakashan_Print_Fidelity_Handbook` | 10 | 12 | **19** | 12 |

**Arm A closes 2 rows and breaks 3.** `Prakashan` goes from 2 surplus pages to 9. That is the
largest single-document regression measured in this class, and it is on the primary renderer.
**Arm B closes 1 row and breaks none of the seven.**

## 3. Why the two halves of the law cannot be one constant

The 15 Dec relay measured a `w:line` box in `330`'s spacer at **2.225×** the declaration in Google
(43.25 pt declared, 96.25 pt drawn), and predicted the whole-gap arm to the hundredth of a point
(171.21 predicted, 171.21 measured). That measurement is sound **for `330`** — Arm A closes it.

It does not generalise. `041122`'s thirteen spacers carry 3631 tw of `w:line`; under the 2.225× law
moving that into `w:before` should remove about 66 pt of drawn height and take a page *away*. It
adds two pages. So Google's charge on the `w:line` box is **not one number**: it over-charges `330`'s
single 43.25 pt box and under-charges `041122`'s thirteen 11–14 pt boxes. The 22 Nov note in the
writer (144 pt declared arriving as 30.2 pt on `68_journal_wide_table_spanning`, ≈21 %) and the
15 Dec note (2.225× on `330`) are both real measurements of different documents and neither is the
law.

**What that means for the next run:** no constant in `SPACER_SPEND_FRAC` can serve the corpus, and
the "safe to land" recommendation in
`PAGE-COUNT-GOOGLE-CHARGES-A-FIXED-LINE-2-29X-NOT-21-6-PERCENT-15DEC-relay.md` is **refuted by
measurement** — landing it would have taken `Prakashan_Print_Fidelity_Handbook` from 12 pages to 19.

## 4. Why Arm B does not land either

Arm B closes `script-devanagari-heavy-08` and regresses none of the seven, so it is a real
improvement — but its blast radius is not seven documents. Converted over the whole corpus and
diffed against HEAD by `word/document.xml` hash:

    changed 103 of 244   same 141

103 documents (42 % of the corpus) would carry a different spacer, and Google has been measured on
7 of them. OWNERSHIP 4b is explicit that a change may not land on a tree whose numbers are not
measured, and "no document gets worse" has to hold on the full corpus, not on the seven rows that
were in front of the run. A 103-upload Google leg does not fit a slot. Recorded here rather than
landed.

## 5. What the surplus actually is, for whoever picks this class up next

Measured on the built `.docx`, the `soffice` render and PyMuPDF on source + render (a separate
investigation this run, `surplus-pages-report.md`):

* `041122` / `Account_Opening_Form_Fillable_filled` — **one tall `cantSplit` row that moves whole**
  (sheet 7: `w:trHeight` 2220 atLeast = 111 pt of row into 41.5 pt of paper, 60.9 pt over) plus, on
  sheet 9, **62 anchored one-line box paragraphs the writer never charges to the page**. The
  overflow is `rows` and `images`, not spacers.
* `Prakashan_Print_Fidelity_Handbook` — sheet 10 is 160.0 pt over, sheet 9 154.0 pt over, driven by
  36 anchored one-line box paragraphs and the record tables. The overflow is `images`.

So the page-count class splits three ways — spacer geometry (`330`, `script-devanagari-08`), tall
`cantSplit` rows (`041122`), and uncharged anchored-shape carrier paragraphs (`Prakashan`) — and an
arm aimed at one of them cannot be judged on the others. The uncharged carrier paragraph is the
largest single unexploited lever in the seven: 62 of them on one page, each laid by Google as a
real line box, each charged 0 by the writer.

## 6. Instruments

`gverify.py --report`, `gverify.py --matrix`, `pending.py`, `skip.py --attempt`,
`corpus-convert.py --force`, `build-engine.sh`, `ConvertOne`, `gpage-local.py --keys`,
`upload` (platform, toolkit `google_drive`, slug `GOOGLEDRIVE_UPLOAD_FILE`), `soffice`,
`regress.py --check`. Two arms, 14 Google page counts, one Drive round trip each, all measured.

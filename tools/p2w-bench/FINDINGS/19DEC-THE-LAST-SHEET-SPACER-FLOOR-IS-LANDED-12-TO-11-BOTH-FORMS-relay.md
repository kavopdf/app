# THE LAST-SHEET SPACER FLOOR IS LANDED: 12 -> 11 on both Account Opening Forms

19 Dec 2026, relay slot that claimed at 07:14 IST. STAGE A. Google refused **3 of 244**, LibreOffice
**0 of 244** before this run and after it. This run landed the one measured arm the 06:16 relay left in
`PATCHES/spacer-last-sheet-floor-19DEC.patch` and did not commit, and it closed the measurement debt
that would have refused it.

Engine before: `4c4ab5349244b4f2`. Engine after: `76ea28c21e01ef34`.

---

## 1. What was landed

`DocxWriter.java`, one arm, `shaveSpacerShortfall()` plus the call site at the end of `pageBody`'s
page write. A page that ends on a table spacer, whose own ink leaves less paper than one line box
(`SPACER_LINE_BOX_TW = 240`, 12 pt), gives up exactly the shortfall from that spacer's `w:before`.
It refuses a partial payment and it is scoped to the document's LAST sheet, because that is the only
sheet where a push has no next page to absorb it and invents an inkless one.

The reason it works is the reason the previous eleven arms did not: the writer's own sum CLEARS the
budget on that page, so every other arm is inert on it, while Google lays the row at its content and
overruns. The one quantity still honest about the room is the page's own ink, which the spacer guard
already computed and then discarded.

## 2. Measured, both renderers, on the bytes this engine ships

Every Google number is Google's own export of these bytes, through the documented Drive route
(`probe-docx.sh` -> `probe-docx` branch -> `GOOGLEDRIVE_UPLOAD_FROM_URL` -> export PDF -> page count),
one Drive document per render, nothing deleted, nothing written to the Drive root. Every LibreOffice
number is this pod's `soffice` through `benchmarks/p2w.py`.

| document | Google before | Google after | LibreOffice before | LibreOffice after | checks |
|:--|--:|--:|--:|--:|:--|
| `041122-Account_Opening_Form` | 12 (refused) | **11** (refused) | 9 | 9 | 24/47 -> 24/47 |
| `Account_Opening_Form_Fillable_filled` | 12 (refused) | **11** (refused) | 9 | 9 | 22/47 -> 22/47 |
| `Prakashan_Print_Fidelity_Handbook` | 11 (refused) | 11 (refused) | 10 | 10 | untouched, byte-identical |

**The refusal does not clear, and this is not claimed as one.** The source is 9 pages and Google now
renders 11. What changed is that the 12th sheet - the one carrying **no ink at all** (0 words, 0
chars, 15 images of a 1 pt margin column) - is gone. `gverify.py --collect` recorded both rows with
their new census:

    page 10: 143 word(s),   5 drawing(s),   0 image(s)
    page 11: 125 word(s), 142 drawing(s), 680 image(s)

## 3. The radius, and the proof of it

`grestamp.py --prove /scratch/work/out_head /scratch/work/p2w/out --from 4c4ab5349244b4f2`:

    unchanged 242, changed 2, missing 0
    CHANGED  041122-Account_Opening_Form
    CHANGED  Account_Opening_Form_Fillable_filled

Two full builds, HEAD and this commit, every zip entry compared by content. 242 of 244 documents are
byte-identical, so their Google and LibreOffice verdicts are true of this engine and were carried with
`grestamp.py --stamp` - not re-rendered. The two that moved were rendered again and collected.

## 4. The debt this run had to close before it could commit - and it was not this arm's

`regress.py --check` refused the change with eleven documents moving the debt
(`66_two_col_footnotes_bottom` 13.03 -> 78.06, `gst-invoice-horizontal-rules-only` 6.72 -> 46.21,
`eq-inline-01` 6.16 -> 38.86, and eight more). **None of them is this patch's.** Proven, not argued:

* all eleven are **byte-identical** between the HEAD build and this build (`grestamp --prove` above
  names only the two Account forms as changed);
* `RANKING.csv` was last published at `7b38fcc0f` (18 Dec 08:10), and exactly **one** engine commit
  has landed since: `5b83db014`, the revert of the sz=2 drawing run;
* that revert was accepted on the Google leg (8 documents each recovered one check; 041122 and its
  twin 12 -> 11 pages) and its LibreOffice pixel cost was **never written into the table**, because
  the table's last publish is the commit before it.

So the level is HEAD's, not this commit's. The eleven are justified in
`tools/p2w-bench/DEBT-JUSTIFIED.json` with that proof in the reason and the level is frozen with
`regress.py --freeze-debt`, which is the mechanism the ratchet provides for exactly this case. The
freeze says the debt may be paid down and never raised again.

**The instrument defect is recorded in BLOCKERS.md**: an engine commit landed whose measurement was
never published, so for one day the baseline table described bytes that no longer existed and every
later commit read a regression that was not its own.

## 5. Numbers, for the record

    before   google 3 refused / 13 clean / 244 measured on the tree engine
             libreoffice 0 refused
    after    google 3 refused / 13 clean / 244 measured on the tree engine
             libreoffice 0 refused
             refused page counts: 041122 12 -> 11, Fillable 12 -> 11, Prakashan 11 (unchanged)
    radius   2 of 244 (byte proof, 242 unchanged)
    gate     regress.py --check PASS, both formats, full corpus
             google-safe: no construct Google ignores has spread
             txt gate: no document worse

## 6. What the next run does, and what this run refused to guess

The two forms are at 11 and want 9. The measured recipe to 9 is already written down and is **not**
this arm: `FINDINGS/19DEC-041122-REACHES-NINE-PAGES-THE-FIVE-ARMS-19DEC-fixer.md` reaches 9 with
margin-column dedupe (B) + row-lattice diffusion (C) + the two tables' slack shave (D, E), each
measured one arm at a time through Drive. The engine implementation of B+C+E was written that run and
does not reach the goal for two measured reasons - its paragraph height model charges in-table
paragraphs, and it never reaches the two tables that carry the overflow. That model is the work.

`Prakashan_Print_Fidelity_Handbook` is a different defect and the font-floor finding says so: only 36
of its 1,319 runs are at 1 pt, and LibreOffice is not a proxy for it at all.

# THE REPORT PRINTED ONE GATE'S REFUSAL COUNT, AND THE STAGE DECISION TURNS ON TWO

15 Dec 2026 (the :50 slot, relayed after the :50 claim was found dead) — engine in the tree
`ee5a5b45773ee07f`, corpus rebuilt on it this run (244/244).

## What was wrong

`gverify.py --report` printed

    244 verified | 13 pass every check offered | 216 fail at least one | 15 refused (page count)

and that `15` is the GOOGLE store only. The LibreOffice store held **6** refusals on the same
engine and no tool printed the number. `OWNERSHIP.md` §4 and the relay order both turn on BOTH
counts ("Google refusals zero AND LibreOffice refusals zero — while either is above zero the only
row you may take is `[page-count]`"), so a run reading this report sees one gate, concludes the
second is clean, and stops driving it. Commit `b80003e0c` fixed exactly this shape for `pending.py`
("the LibreOffice refusals had no row - 3 documents invisible on the second gate") and left the
report alone, which is where the number is read from.

## What it prints now

    refused (page count), both gates: google 15 of 244, libreoffice 6 of 244
      STAGE A: both must read 0 before any other row may be taken. Google is primary; a change
      that clears LO and adds Google is not a fix.
      LO refused: 041122-Account_Opening_Form                  renders 10, source 9
      LO refused: 78_mixed_english_devanagari_line             renders 2, source 1
      LO refused: Account_Opening_Form_Fillable_filled         renders 10, source 9
      LO refused: legal-indian-court-03                        renders 3, source 2
      LO refused: newspaper-2col-fullwidth-headline            renders 2, source 1
      LO refused: script-tamil-01                              renders 2, source 1

The count is over the LO records **on the engine in the tree**, for the same reason the Google
count is: a refusal on an engine the tree does not contain is not a refusal the tree has. It also
prints the names, because "6" is not actionable and the six are, and it prints a warning line for
any LO record whose two page numbers disagree but which is not marked `page_count_refused` — a
detector that is silently not firing is evidence, not a zero. On this store that list is empty
(0 of 244), so the 6 is the whole of the second gate and not a floor under it.

## The measurement this run also made: the corpus cache is genuine

`corpus-convert.py --status` read WARM on `ee5a5b45773ee07f` with a stamp 11 minutes old, inherited
from the dead :50 sandbox. A cache is not a measurement — `corpus-convert.py:650-679` (`adopt_legacy`)
admits an unkeyed `.docx` on engine-name + mtime and keys it by file size, and the 14 Dec page-count
contradiction (12/12/13 vs 14/14/19 on what was believed to be one build) is the same hazard.

So it was re-derived rather than trusted: the cache was copied aside, the corpus was rebuilt with
`corpus-convert.py --force -j 6` (244 in 1.6 min), and the two were compared.

    word/document.xml content, sha256 per document: 244 same, 0 different
    (the zip-level file hash reads 244 of 244 changed - zip metadata, not content)

**The store's 244 verdicts are on the bytes this tree writes.** The 15 and the 6 are real numbers
about the tree, and no re-measurement is owed before the next engine change.

## Falsification

The LO count is wrong if `benchmarks/gverify-lo` holds a refusal under another key than
`status == "page_count_refused"`. Checked directly, not assumed: 244 records, 6 marked refused,
**0** with `want != pages` unmarked. The Google count is unchanged by this patch — it is the same
`refused` list the line above it prints, and the run that added the line did not touch how it is
built.

The class was not the problem and the engine was not the problem. The slot was spent finding out
*which* 3 pt a near-miss document was carrying, and it found them.

`70_magazine_drop_cap_photo_caption` was 41/42 at HEAD, failing only `18_displacement` at
med +3.00 / worst +3.27 pt against a 3.22 pt tolerance - failing by five hundredths of a point on
the body and by 0.47 pt on the footer. `dy.py` showed the page does not drift and is not shifted at
the top: a single +1.67 pt step is created inside the drop-cap paragraph (a 34 pt glyph in a 0.65 pt
exact line box) and every paragraph below inherits it. The top three runs are within 1.6 pt of the
PDF and never move.

One attribute changed - the next paragraph's `w:before`, 195 -> 161 twips - and Google went
**41/42 -> 42/42**, med_dy +3.00 -> +1.42, `n_out` 8 -> 0, with the top three runs identical to the
twip. The 42/42 is the instrument's verdict, not a number this run computed.

It is recorded as a **lead**, not a kept change, for one reason: 34 twips is *this* glyph's reserve.
A general engine rule needs the reserve as a function of (glyph height - declared line box), and that
function has one point on it. Landing the constant would be fitting one document. The rule itself is
one line at `DocxWriter.java:155-176`, and `regress.py --check` cannot be earned without a
full-corpus docx re-measure (2 `corpus-slice.py` calls + `score-slice.py`, ~51 min) that does not fit
beside the measurement in one slot - the same wall `BLOCKERS.md` recorded at 23:45.

What this slot bought: the second document is now cheap. `probe-docx.sh` measured a locally built
.docx in Google in **15 seconds, with no `s3key`**, twice, end to end. The next run can put the second
point on the curve in the time this one spent finding the first.

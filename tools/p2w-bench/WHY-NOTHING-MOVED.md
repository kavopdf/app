The class was 18_displacement, chosen because it is the largest debt in the repository and because a
29 Nov study had already root-caused all 84 documents that are worse than the 15 Nov baseline to two
commits, with a falsification test that restored 84/84 in document.xml and changed the page count of
none of the 214. That study never ran a scored corpus pass on the joint revert and explicitly deferred
the decision to a run that could.

This run ran that pass. It is not a mystery and it is not a blocked gate. The revert does exactly what
the study said: debt vs the 15 Nov baseline 84 -> 0, and the corpus mean goes 7.2034 -> 3.6705, past
the 6.1506 baseline rather than back to it. The construct was read out of the .docx bytes before any
score was spent and matched the study's deltas exactly (+260 tw of trHeight, -13077 tw of cell w:before).

It is not landed because it costs 8 documents against HEAD, by +0.32 to +6.80 share5. regress.py:325
refuses any document that moves up against the last commit, even when the same change erases 84
documents of baseline debt. That is the correct refusal: the trade is 84 documents of debt for 8
documents moved from better-than-baseline to at-baseline, and nobody authorised that trade.

The one escape is regress.py:367-381, which ALLOWS a LibreOffice regression when Google strictly
improves on the same document. That needs 8 Google measurements (upload, convert, export, collect),
and the slot reached the wind-down before them. So the number that decides this change is not measured,
and an unmeasured change is not a pass.

What the next run must do, in this order: apply FINDINGS/02DEC-JOINT-REVERT-PAYS-84-DEBT-TO-ZERO.patch,
build, convert, score six slices, rank, then gverify those 8 documents in Google. If each strictly
improves, the change lands and clears the entire debt in one commit. If fewer than 8 do, repair those
8 individually rather than abandon the revert - all 8 are table documents and the two hunks being
reverted are the only two changes in play.

Measured, for the next run's budget: build 41 s, full convert 1.2-1.5 min at -j 8, full score six
240 s slices (~26 min). The 11 multi-page documents are the tail: five slices reach 203/213 and the
sixth spends its whole budget on those 11.

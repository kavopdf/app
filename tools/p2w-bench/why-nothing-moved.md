Nothing was kept because the change was measured in Google and it did not finish the job, and the
measurement is worth more than a kept change would have been.

The run's hypothesis was Term B of 18_displacement: the emitted table places every row's content at the
row's foot (DocxWriter.java:7010-7013 rewrites w:before to rowHeight minus the line box) instead of at the
page's baseline, and on an unruled table the row top it measures against is invented - PdfToWord.java:9502
uses 0.8 * rowPitch as the ascent. That predicts a uniform, per-row displacement, which is the shape
bus-timetable shows at +4.2 pt.

Four renders in Google, engine untouched, only the emitted .docx edited. The control reproduced the
committed store to the digit (+4.2 pt, worst 5.9), so the deltas are the edit and not the renderer. Arm 1,
lifting the baseline 2.75 pt inside a row kept 328 tw, bought 2.8 pt: 1:1, exactly as the hypothesis said,
and cost 17 new text-crossing-rule crossings because the text rose inside a row whose rule did not move.
Arm 2 moved the row with the text (328 to 262 tw) and went to -1.1 pt, worst 2.7, one crossing. Arm 3, half
of arm 2, landed at -0.3 pt but with 51 crossings.

So Term B is real and it is worth 2.8 of the 4.2 pt, and the last 1.1 pt cannot be trimmed by any constant:
the crossing count is not monotonic in the shrink (17, 51, 1 across 0, 52, 66 tw). That is the same shape as
the 17:41 run's refutation of a constant row rung, and it says the fix belongs where the baseline is
computed - replace the 0.8 * lastPitch guess with the face's ascent - not in a constant. The document is
still 41/42, so nothing is kept and the engine is untouched: git diff against the engine is empty.

Two side results this slot: the 12:15 blocker that said a fixer run cannot render a patched .docx in Google
inside its own slot is wrong and is closed - four renders, all four probe Docs deleted after scoring; and
subagent B root-caused 60_text_column_right_edge to DocxWriter.java:4450, where the paragraph right indent
is hard 0 for a left-aligned body line, so the PDF's measured right edge never reaches the file.

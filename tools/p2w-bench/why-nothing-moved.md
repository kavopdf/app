No document became clean this run, and the reason is not that the lever was missing — it is that the
lever is wider than one run's evidence can authorise.

`18_displacement` fails on 217 of 244 documents and is the ONLY failing check on 47 of them. This run
found the construct behind it and proved it on one document, in Google, with a same-run control:
the writer emits body paragraphs as `w:line="13" w:lineRule="exact"`, a 13-twip line box that
LibreOffice honours and Google does not. Google lays its own 1.18 em box, so every body baseline sits
1.18*size below where the page drew it and the error accumulates down the page. Declaring Google's own
box and giving the same twips back to the gap that places each line moved 415_inline_images from
40/42 to 41/42 in Google, cleared 18_displacement, and left LibreOffice at 41/42 on both arms.

That is one document. The same paragraphs number 8 002 across 164 of the 244 documents. The commit gate
refused the writer-side version for exactly the right reason - "An unmeasured change is not a pass" -
and this run had no full Google pass left after four corpus conversions. So the change is committed as
a gated patch, built, and proven content-identical when off (243 of 244 document.xml hashes match the
stored verdicts), and the tree is reverted to the engine the table describes.

The honest summary: the run built the corpus that 59 documents were missing from, and it turned the
largest class in the corpus from "unknown cause" into a measured, reproduced, one-line arithmetic
defect with a switch and a guard. It did not land it, because landing it needs a measurement this run
could not finish.

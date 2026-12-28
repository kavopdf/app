# t01_A-01 - why eq-inline-01 loses t01_word_accuracy in the .txt, and is one general rule available

**28 Dec 2026 · sub-agent t01_A-01 · read-only, from verify_txt.py, txt/RANKING-TXT.csv and
ATTEMPTS.json**

Ledger: `t01_word_accuracy` 4 attempts, SKIPPED 23 Dec 05:29 (limit 3); `txt:eq-inline-01` 3
attempts, SKIPPED 24 Dec 11:08. No further attempt is allowed without `skip.py --reset`.

Mechanism - **not the .txt writer**. The lost tokens never reach TxtWriter. In
`PdfToWord.toParagraphs()` the claim loop marks a same-baseline cross-column field `b.mate = true`
(PdfToWord.java 6019-6020), the grouping loop skips every `mate` line (6107), and `addRowMates()`
(6176) only runs where a new group starts - both claimers here join prose via `sameParagraph()`,
so the mates are marked and dropped. The .docx carries the same damage, proving it is upstream.
The `3πr3` -> `πr3` + `3` fragmentation is `PdfToWord.toLines()`'s gap cut.

The TxtWriter line-break rule for a baseline-offset run is `TxtWriter.Floats.owner()`
(TxtWriter.java 433) with `isFloat`/`attach`/`absorb`/`splice`: a small line attaches only if
<0.85x body size, <=12 chars, within +-0.55x body size of the body baseline and horizontally
inside its span. Superscripts are already emitted inline.

No general rule is available. The one arm that reached t01 100.0 (release the claim) passed the
.txt gate (1 improved, 0 worse) but `google_safe` refused it - the released line lands in an
anchor box Google drops. Attempt 2 (`Line.mateAttached`) recovered t01 but broke t04_structure and
two t12. A TxtWriter-only rule cannot recover text absent from the shared model.

Missing evidence: no measurement of widening `Floats.owner`'s bands; nothing shows a docx-writer
fix is feasible inside the Google gate.

# Two sub-agents, 23 Dec — what each was sent to find and what it found

Both were deployed in this slot, before any attempt, and each changed what the run did.

## A — "Is the `.txt` failure on `eq-inline-01` a writer defect or a check defect?"

**Answer: the check is right; the loss is upstream in `PdfToWord.toParagraphs()`.**

- The check's predicate (`verify_txt.py`, `t01_word_accuracy`) is a WORD multiset deficit, capped by
  a character multiset so that pure regrouping is forgiven. The deficit on this document is
  non-empty, so the cap cannot fire: 19 tokens charged, 92.3 %.
- The genuinely absent strings are `= u2`, `+ 2as, which is` and `m/k, so a stifler`. All three are
  lines the model *claimed* as a row-mate and never attached: `b.mate = true` at claim,
  `addRowMates()` refusing because `group.size() != 1`, and the grouping pass skipping every
  `mate` line. The text is written nowhere.
- Both of its own first hypotheses were refuted by measurement, which saved an arm: the ﬁ/ﬂ ligature
  is absent from the source's own glyph truth, and superscripts are emitted inline.
- It also measured the collateral: the `.txt` writer refuses to weld a same-baseline continuation
  (`TxtWriter.java:1350`, `&& pad > rowEnd`), which is why recovering three lines pushed the line
  count from 33 to 36 against a ceiling of 34.

## B — "Which construct makes Google drop text that IS in the `.docx`?"

**Answer: text carried inside a `wps:txbx` DrawingML text box.** Not `behindDoc="1"`, and not
`w:line ... lineRule="exact"`.

- 45 of 45 documents in the corpus carrying a `<wps:txbx>` fail `04_chars_missing`; flipping
  `behindDoc`, `wrapNone`, the anchor kind or adding a VML fallback leaves the character count
  identical, and hoisting the same text to `<w:p>` recovers every character.
- It refuted the `lineRule="exact"` candidate by experiment (LibreOffice, four variants, character
  multisets): relaxing it costs text in LibreOffice too, so it is load-bearing geometry, not the
  Google drop. It explains `18_displacement` / `23_line_pitch`, not missing characters.
- It also named the prepared fix and why the old patch would not have worked here: the
  `FINDINGS/TXBX-HOIST-PORTED-07DEC` patch carries a `rotDeg == 0f` term, and this document's boxes
  are at 180°.

Both answers are load-bearing: A produced the two arms recorded in `ATTEMPTS.json`, and B is why
arm 1 was not pursued past its first refusal and why the 45-document hoist is named as the next work.

# Agent read: defect-group-big:field owns no Google check - all 31 documents its files name still fail 18_displacement

**24 Dec 2026 · sub-agent 2 of 2 this run · read-only, no commits · reported by the fixer**

Question: is there a landable change in the frozen row `defect-group-big:field` (2 of 10 attempts,
38 items, 6 patches) that would clear a Google check?

Findings (the agent's own numbers; not re-measured by the fixer):

* 4 of the group's 6 patches are already in the tree (`TXT-P1-WIDGET`,
  `widget-ap-glyph-walk-0436`, `widget-AP-walk-PLUS-WHITESPACE-GUARD` - `readAnnotationAppearances`,
  `stateAppearanceOf`, `getAppearanceState`, `getSubDictionary`, `h.text.trim().isEmpty()` all
  present; `git apply --check` fails). `t09-FIX-band-scoped` does not apply and its symbols are
  absent. Two apply clean and are unapplied: `TXT-P4-INSTRUMENT` (deletes a `dropped_symbol` block
  in verify_txt.py - an instrument, not a Google check) and `TXT-P3-JUSTIFIED` (`wordGaps` absent;
  `outlier = Math.max(6f, median * 0.85f)` still at PdfToWord.java:4457; targets
  `journal-2col-with-footnotes`).
* Every one of the 31 documents the group's files name still fails, all of them including
  `18_displacement`; `51_field_values` - the only field check the files name - fails on exactly
  three documents, and the group's own change for it is already applied.
* Verdict: NOT LANDABLE. The group owns no Google check; no document can go clean from it.

Next measurement it named: whether `TXT-P3-JUSTIFIED` clears `23_line_pitch` on
`journal-2col-with-footnotes` (unmeasured; no engine build attempted).

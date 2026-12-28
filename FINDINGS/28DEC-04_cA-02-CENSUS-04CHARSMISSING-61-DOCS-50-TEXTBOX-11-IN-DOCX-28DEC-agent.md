# 04_cA-02 - what causes 04_chars_missing, and is one untried engine lever left

**28 Dec 2026 · sub-agent 04_cA-02 · read-only census from benchmarks/gverify/*.json, FINDINGS/ and
tools/p2w-bench/ATTEMPTS.json · answer to the fixer's question before 04_chars_missing attempt 3/3**

61 of 244 documents fail `04_chars_missing` in the Google store.

* **50** carry `<wps:txbx>` (FINDINGS/txbx_hoist_classification.csv): Google discards text-box text
  on import and source chars == docx chars exactly. Of these **33** have every box hoistable,
  **17** hold refused rotated/vertical boxes.
* **11** have no text box: eq-* (4), script-* (6), 38_faux_bold (1). CENSUS.csv shows
  docx_chars < src_chars - the loss is already in the emitted .docx.

The lever on the largest group is the textbox hoist: `DocxWriter.anchorShape` (~line 8986), no
`hoistTxbx` in HEAD, the port is the unlanded `FINDINGS/TXBX-HOIST-PORTED-07DEC-fixer.patch`.
Supporting functions `hairlinePt()` and `inFootBand()` exist.

Ledger: `04_chars_missing` 2 attempts of 3, OPEN, outcomes lead + reverted - one attempt left.
That attempt was spent by the fixer on the hoist plus a stamp guard: 9 documents gain Google
checks, 2 lose, 5 become page-count refused - REVERTED (see
FINDINGS/28DEC-TEXTBOX-HOIST-WITH-STAMP-GUARD-9-GAIN-2-LOSE-5-GOOGLE-REFUSALS-28DEC-fixer.md).

Missing evidence: no current per-document box census (the 04 Dec census covers 50 of today's 61);
no measurement of the hoist on today's build; no character diff proving the cause for the 11
non-box documents.

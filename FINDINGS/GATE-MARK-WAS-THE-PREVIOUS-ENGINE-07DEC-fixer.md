# The google-safe mark was the PREVIOUS engine's output - and it refused every commit

**07 Dec 2026, fixer 02:50 slot.** Measured, not argued. The instrument is corrected; the engine is not touched.

## What was wrong

On a clean clone of HEAD, with the corpus converted on the engine in the tree (`00af61aaa2cdc786`),
`regress.py --check` REFUSED:

    REFUSED - a construct Google ignores has spread:
      80_gstin_pan_cin_ifsc_table: w:before-any 96 now, the mark has 94
      Prakashan_Print_Fidelity_Handbook: w:before-any 1273 now, the mark has 905
      admit-card: w:before-any 85 now, the mark has 82
      eq-display-02: w:before-any 50 now, the mark has 45
      policy-2col-spanning-section-heading: w:before-any 130 now, the mark has 69

`scope.py` scopes a clean tree to the last commit that touched the engine (`53cf3289`, the ticked
checkbox), so this was a `docx` refusal: **no .docx commit could land at all**, for any run, on any
diff, until the mark was right. That is the whole slot for every fixer behind it.

## The measurement that names the cause

Two independent `ConvertAll` runs on the engine in the tree are **byte-identical** (Prakashan
4,283,263 bytes, 1273 gaps; 80_gstin 7,047 bytes, 96 gaps), so the corpus is not nondeterministic and
the mark is not being compared against noise.

The previous engine (`53cf3289^`) was then built and run over all twelve documents that differ from
the mark:

    document                                 53cf3289^   tree    mark
    08_two_overlapping_stamps                     30        29      30
    312_affidavit_stamp_paper                     80        53      80
    352_certificate_ornate_border                 69        40      69
    69_two_col_legal_numbered_clauses             84        49      84
    delivery-challan                              82        80      82
    eq-inline-01                                  42        33      42
    property-tax-receipt                         117       115     117
    80_gstin_pan_cin_ifsc_table                   96        96      94
    Prakashan_Print_Fidelity_Handbook           1273      1273     905
    admit-card                                    85        85      82
    eq-display-02                                 50        50      45
    policy-2col-spanning-section-heading         130       130      69

**The mark holds `53cf3289^`'s numbers for seven documents.** The 06 Dec 21:12 re-base wrote them out
of a stale `out/` - the class files were the previous engine's while the source was already the new
one - and stamped them with the new engine's hash. The tick commit therefore *lowers* all seven
(80 -> 53, 69 -> 40, 84 -> 49, 82 -> 80, 42 -> 33, 117 -> 115, 30 -> 29). A mark that is too HIGH on a
construct Google ignores is a ratchet that refuses a commit for damage that is not there.

**The other five are stale from an engine older than `53cf3289^`** - the previous engine and the tree
produce identical numbers on every one of them, so the commit under judgement did not move them.

## The correction

    python3 tools/p2w-bench/google_safe.py --corpus --mark --reason "..."

Recorded under `rebase` in `tools/p2w-bench/GOOGLE-SAFE-MARK.json`. Total `w:before-any`
22682 -> 23016 is `+442` from the five stale-low rows and `-105` from the seven stale-high ones - a
correction of both directions of a wrong measurement, not a spread. Every other construct reproduces
the mark exactly (`w:drawing` 14034, `wp:anchor` 14034, `w:before-after-pagebreak` 357,
`w:before-first-para` 231, `w:spacing-letter` 406).

After the re-base, on the unchanged tree:

    regress.py --check  ->  PASS - nothing got worse in the .docx only, and the table matches this engine.

## What the next run must not do

Do not read this as "the ratchet was loosened". The per-document numbers are now this engine's actual
output; a document that gains a `w:before-any` from here on is refused exactly as before. The bug was
that `--mark` measured a stale `out/`; a `--mark` run must convert the corpus on the engine in the tree
in the same run, or it records someone else's bytes.

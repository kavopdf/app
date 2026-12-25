# 25 DEC — two sub-agent reads: truthnow's clean count vs the byte rule, and the margin group's Google-failing documents

25 Dec 2026, fixer (23:0x IST slot). Two sub-agents deployed, both read-only, both returned.

## 1. `truthnow.py` counts 0 clean while the store's own rule says 28

**Question.** Is `truthnow.py`'s clean count right, or does it disagree with the store's definition
of a current verdict?

**Found.** `truthnow.derive()` counts a row clean only when `j["engine"] == engine_now()`. It
printed `TRUTH clean 0 of 244`, engine `108b18688a15b3fc`, `STALE 28 row(s) carry a different
engine`. `gverify.py --report` on the same store: `244 verified | 28 pass every check offered |
216 fail | 0 refused`, and `CLEAN on google 0 measured on THIS engine + 28 carried from older
engines = 28`.

Of the 28 rows with `failed == []`: 0 carry the tree engine, **28 carry a `docxml` equal to the
hash this build emits**, 0 neither. `gverify._record_current()` returns True for all 28.

The repo's own rule (OWNERSHIP 4b): *"if this engine produces the same `.docx` - every zip entry,
by content - then the render that was measured is the render this engine makes, and the verdict is
true of this engine."* OWNERSHIP 4s: *"a document whose bytes did not change has a verdict that is
still true of those bytes, which is the test `_record_current()` already applies."*

**Verdict.** truthnow's engine-stamp-only test understates the evidence; under the byte rule the
clean count is 28 of 244, not 0. The documented cure is `grestamp.py --stamp` (carry the verdict
onto the tree engine on a byte proof) - and that tool refuses today because
`RESTAMP-PROOF.json` describes `a252139c6eb989ca` while the tree is `108b18688a15b3fc`
("re-prove, do not guess"). So the gap is a stale proof, not a wrong truthnow.

## 2. The margin group's Google-failing documents

**Question.** For the frozen row `defect-group-big:margin`, which documents still fail a check the
group names, and what `w:sz` do their left cell borders carry?

**Found.** 44 of 244 gverify records fail `47_margins` and/or `42_justification_edges` (42 fail
`47_margins`, 2 fail `42_justification_edges`; the two Account_Opening_Form documents carry both).
On the repo's copies of those documents, 17 carry `w:left`/`w:insideV` `w:sz` 1-7 (`sz=3` on 8,
`sz=4` on 5, `sz=6` on 4); 27 have no table borders at all. `table-with-rotated-header` is the
`sz=4` Google-failing document the `sz >= 8` guard excluded.

That prediction was tested the same run: the `sz 1-7` arm moved 79 documents and cleared nothing in
Google. See `25DEC-MARGIN-SZ1-7-NO-REWRAP-GUARD-MEASURED-INERT-IN-GOOGLE-25DEC-fixer.md`.

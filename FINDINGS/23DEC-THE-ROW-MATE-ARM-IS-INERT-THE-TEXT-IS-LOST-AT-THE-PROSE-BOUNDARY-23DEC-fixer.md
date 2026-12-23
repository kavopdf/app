# The row-mate arm is inert — and the text is lost at the PROSE boundary, not the row boundary

23 Dec, fixer slot (22:58 →). Row worked: `defect-group-big:chars-missing` (frozen, 0/10 attempts).
Attempt 1 recorded in `ATTEMPTS.json`. **Nothing landed: the change moves zero documents, measured.**

## What was proposed, and what it measured

The 23 Dec finding `FINDINGS/23DEC-ROW-MATE-CLAIM-IS-NOT-AN-ATTACHMENT-TWO-ARMS-MEASURED-23DEC-fixer.md`
left one lever for the next run: apply the one-line guard in `PdfToWord.addRowMates`

    - if (group.size() != 1 || line.rowMates == null) return;
    + if (line.rowMates == null || !isRow(group)) return;

and measure the 161 documents it said the arm moved.

**It moves none.** Built (engine `20097051ab5cba90`), corpus converted 244/244,
`corpus-changed.py --record`:

    Change A (the guard alone)                              0 of 244 word/document.xml changed
    Change B (the guard + addRowMates(group,line) after     0 of 244 word/document.xml changed
              group.add(line) in the sameRow branch)

**Why Change A cannot move anything, from the code:** `addRowMates()` has exactly two call sites and
both sit where a NEW group starts (`group.isEmpty()` and the `else` that flushes and restarts), so the
group is always `size()==1` when the guard runs. `group.size() != 1` was never the thing refusing a
mate, and `isRow()` of a one-line group is trivially true. The guard rewrite is a no-op.

**Why Change B moves nothing either, measured with `-Dp2w.debugMate` on `eq-inline-01`:**

    CLAIM [depends only on the radius. …] claims [and the]
    CLAIM [time t is s = ut +]            claims [= u2]
    CLAIM [time t is s = ut +]            claims [+ 2as, which is]
    CLAIM [is U]                          claims [m/k, so a stiber]
    MATE-SKIP [and the] / [= u2] / [+ 2as, which is] / [m/k, so a stiber]

All four claims fire, all four mates are skipped by the grouping pass — and **not one claimer reaches
either attachment site**. `START [...]` and `JOINROW [...]` never print for `time t is s = ut +` or
`is U`: they join a **prose** paragraph through `sameParagraph()`, where attaching a field is refused
on purpose ("a field from another column belongs beside its own line, not at the end of a sentence").
The row-mate construct cannot reach the text this group is losing.

So the loss is at the **claim / prose boundary**, not at the row boundary. A claim is made by a line
that then becomes prose, and the claimed line is marked `mate` and dropped for good.

## The one path that does restore the text, and why it is still refused

Arm 1 of the 23 Dec finding — release the claim when `addRowMates` did not really attach it — is the
only arm that puts the characters back, and it was measured:

    .txt  eq-inline-01  2060 -> 2324 chars, t01_word_accuracy 92.3 -> 100.0  PASS
    .txt  full corpus gate  PASS — 1 improved, 0 worse
    docx  google_safe REFUSED — eq-inline-01: w:drawing 16, wp:anchor 16 (the released line is laid
          by DocxWriter's anchored path, i.e. as wps:txbx, the construct Google drops)

That refusal is correct and this run does not re-open it. Releasing the claim trades "the model drops
the line" for "the line is in a box Google drops". On the docx leg — the primary one — it is not a fix.

## What the next run should do with this row, and what it must not do

1. **Do not re-propose the `addRowMates` guard.** It has now been written up twice as the lever and
   measured once: 0 of 244 documents move. Any future attempt that starts here has already failed.
2. **Do not re-run arm 1 as it stands.** Its docx refusal is the construct census, not the idea.
3. The live question is narrower and it is a **docx writer** question: when a claimed line is released
   because its claimer became prose, `DocxWriter` lays it through `anchorBox(...)`
   (`if (ctx.positioned || containerOf(ctx.curShapes, b) != null) anchorBox(...)`). The fix has to make
   that released line land **in the flow at its measured x** instead of in a box Google drops. Until
   that is answered, this group's text cannot come back on the primary renderer.
4. `eq-inline-01` is also one of the **four** documents the `.txt` half still fails (240 of 244 clean
   this run; failing: `Prakashan_Print_Fidelity_Handbook` t01/t03/t07/t12, `eq-inline-01` t01,
   `legal-pleading-us-02` t08, `script-telugu-03` t12). The `.txt` half is three documents from its
   243 target and this document is one of them — which is why the writer question above is worth more
   than another row-mate arm.

## Numbers this run, for the record

| | |
|---|---|
| Google refused / LibreOffice refused | **0 / 0** (244 documents, engine `ded5e02b6021dfbd`) |
| Google clean | **28** of 243 |
| LibreOffice clean | **74** of 244 |
| .txt clean | **240** of 244 |
| Frozen rows closed this run | 8 (`page-count:*`, measured not refused on both renderers) |
| Attempts recorded this run | 1 (`defect-group-big:chars-missing`, 1/10) |
| Documents moved by this run's change | **0** |
| `regress.py --check` after revert | **PASS** — no document worse, no new debt, google-safe clean |

# BLOCKER - 03 Dec, watchdog pass 12:02

## This watchdog has no cron tool

My declared tool list carries no `cron` operation, and one `tool_search` for it returned only unrelated
Hugging Face, Drive and Sheets tools. So STEP 4 A (a zombie run) and STEP 4 B (a stale `next_fire_at`)
cannot be executed from this run: a paused or zombie cron cannot be moved by automation here.

The exact calls I would have made, with the ids from HEALTH-BRIEF's table, never from memory:

    cron(action="list")
    cron(action="runs", cron_id="01M7Y5WNJ9E0N78KRHX2TRJGQ6")      # fixer :50
    cron(action="runs", cron_id="01M7Y6DSBB2KBYAREFVMHYAB4D")      # fixer relay :10
    cron(action="pause", cron_id="<id>"); cron(action="resume", cron_id="<id>")     # stale next_fire_at
    cron(action="delete", cron_id="<id>"); cron(action="create", name=..., schedule=..., prompt=...)  # zombie

On this pass's evidence none of them was needed: `health.py --stalled` exits 0, every stage reads
done or moving, and the fixer slot was claimed by a live run while this pass ran. The gap is the missing
tool, not a decision anyone has to make - and it is the one fault this watchdog exists for that it
cannot fix itself.

## Both formats moved backwards today

`progress.py` today against 2026-12-02: docx open 116 -> 136, txt failing 3 -> 16, google 206 -> 236
(clean 52 -> 54). `health.py` records the fix stage at 4 attempt(s) in 3 h, so this is not a stalled
pipeline - it is a pipeline whose last attempts cost ground in both formats while the Google
measurement advanced.

Also found: today's committed PROGRESS row said `txt failing 3` while RANKING-TXT.csv reads 16 failing
of 236 applicable. Corrected with `progress.py --amend`, which rewrites only today's row and keeps the
old values in its note; no past row was touched.

Decision (STEP 5, on the evidence): not a stall, so nothing is parked and no class is exhausted. The
next pass reads the next row: if docx open and txt failing are unchanged or worse again while the fixer's
attempt count keeps rising, the construct being tried is the wrong one and the entry will name the
approach to replace it, not the coordination.

What would overturn this: the next row with docx open and txt failing lower than today's, or a fixer
attempt that lands a document in Google and keeps it.

# BLOCKER - 03 Dec, fixer slot 08:49

**The corpus stamp cannot be written, so no engine change can be recorded, so no engine change can land.**

`corpus-convert.py --force -j 8` on the patched engine converts **236 of 244** in 189 s and then writes
**no stamp**, because `_docx_ok` reads "no .docx on disk" as a corpse left by a killed worker. The other
eight are image-only sheets with **zero extractable characters** (`hand-note-ruled-01`, `hand-note-stamp-04`,
`scan-form-clean-05`, `scan-form-shadow-06`, `scan-receipt-07`, +3). The engine correctly writes nothing for
them, and `p2w.py --status` already counts them as present - it prints `docx 244/244`, `measured 0/235`.
So the engine and the scorer agree and the converter is the odd one out.

Consequence, measured this run: `gverify.py --collect` refuses every document with
`out/ was built by engine e2e92d44fae74de4, the tree is b4732e49b5588163`, so a Google verdict cannot enter
the store, and `attempt.py` cannot credit a kept attempt even when the construct is fixed.

The one-line repair is to make `_docx_ok` mirror `p2w.py --status`'s own rule. It was not made in this slot
because the slot was spent proving the construct (see
`FINDINGS/PAGE-TOP-PATCH-TAKES-TWO-DOCS-TO-42-OF-42-IN-GOOGLE-03DEC-fixer.md`), and it is the first item of
the next run.

## 03 Dec - the second agent, and why it was not deployed

| date | what I was doing | the obstacle | status |
|:--|:--|:--|:--|
| 2026-12-03 | the page-top patch measured on all 243 documents | `pending.py` printed NOTHING PENDING - no findings to answer, an empty list - and delegation runs SYNCHRONOUSLY in this unattended slot: the one agent deployed (the page-count refusals) ran 21 minutes inside the turn. A second agent would have taken the 20 minutes the 243-document convert-and-score needed, and that measurement is what decides whether a patch lands. Recorded so the next run does not read the missing second agent as an oversight | open |

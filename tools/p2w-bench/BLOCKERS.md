# BLOCKERS

## 22 Dec 2026, fixer slot 22:21 IST

**Unresolved: the hairline-exact-line class needs an engine change, not a property, and cannot be
landed safely in the time left in this slot.**

Two rows worked and three arms measured, all refuted with numbers:

| arm | result |
|---|---|
| `-Dp2w.anchorkeep=0` | byte-identical `document.xml` on `364_event_ticket` (`zeroGapAnchored=0`) |
| `-Dp2w.lineRule=auto` | LO goes 1.6 pt → 13.4 pt worse |
| `autoEm` 1.15 / 1.18 / 1.20 | −13.4 / −14.9 / −15.8 pt, monotone away from zero |
| `-Dp2w.pagepos` | already on at HEAD (`pagepos=0` reproduces HEAD byte-for-byte) |

`364_event_ticket` and `401_trifold_brochure` are the same class: every flow paragraph is a hairline
`lineRule="exact"` line, LibreOffice honours it and is correct to ≤1.6 pt, Google does not implement
it and accumulates 74.9–85.9 pt median / 99.4–245.3 pt worst down the page. The fix is to stop
emitting the flow as hairline paragraphs — anchor the text or pay the pitch in `w:before` alone — and
that is a change to *what gets anchored*, which must be built, converted over 244 and regression
checked. Attempting it inside this slot's remaining minutes would risk a regression across the
corpus, which the non-negotiables forbid, so it is written down rather than rushed.

Full evidence: `FINDINGS/22DEC-ROW1-364-IS-GOOGLE-ONLY-AND-NEITHER-CONSTRUCT-SERVES-BOTH-22DEC-fixer.md`.

## Table (the release gate reads a row dated today whose `unresolved` cell starts with yes)

| date | what I was doing | the obstacle | unresolved |
|---|---|---|---|
| 2026-12-22 | Stage B, rows 1 and 2 (`364_event_ticket`, `401_trifold_brochure`) | the hairline-`lineRule="exact"` class needs an engine change in what gets anchored, not a property; the four cheap levers are measured and spent, and landing a construct change inside the remaining minutes would risk a corpus-wide regression | yes |

## 23 Dec 2026 00:05 IST, watchdog

Not a gate blocker: `health.py --stalled` exits 0 and `health.py --json` carries an empty `blockers`
list. Four things recorded because the watchdog is the only thing that reads them.

**1. This run has no `cron` tool.** It cannot list, pause, resume, delete or create a cron, so STEP 3
and STEP 4 A and B of the watchdog prompt cannot run, and a paused or zombie cron cannot be moved by
automation. The exact calls I would have made, with ids from HEALTH-BRIEF's table:
`cron(action="list")`, and for the fix stage `cron(action="runs", cron_id="01M7Y5WNJ9E0N78KRHX2TRJGQ6")`.
This is a missing tool, not a decision for a person.

**2. The Google leg has produced nothing for three days while the fixer worked.** `docx open` reads 161
on the rows for 19, 20, 21 and 22 Dec; `google clean` reads 21 on 20, 21 and 22 Dec. Fixer attempts in
the last 3 h: 7 (`health.py --json`). In `ATTEMPTS.json`, every `open:` arm since 17:06 on 22 Dec is
reverted - `open:table-across-page-break-repeated-header` (moved 0),
`open:balance-sheet-and-profit-loss` three times (moved 1, no value, moved 0),
`open:bank-statement-5-pages` (moved 0), `open:364_event_ticket` three times (moved 0). The only two
keeps are `.txt` arms - `t09_page_furniture` at 22:18 (moved 2) and `t06_encoding` at 23:09 (moved 2,
completed 2) - and `txt failing` is the one column that moved, 11 to 9.

Decision: I am not parking a class this run. The pipeline is moving and two arms were kept inside the
last 3 h, so `classpick.py --exhaust` would park a class while the fixer is still landing work. The
trigger I set instead: if the row for 23 Dec still reads `docx open` 161 after the next three `open:`
arms, park the top `open` class with `classpick.py --exhaust` naming what those arms proved. What
overturns this: one kept arm that moves a single Google document, or an `open:` arm that records a
`moved` above 0 and is not reverted.

**3. The `measure-google` row cannot be read from a fresh pod, and that is the instrument, not the
stage.** `health.py` reports `unreadable 3 of 244` because 241 of 244 verdicts carry a
`word/document.xml` hash whose `.docx` is not on the pod; `corpus-convert.py --status` reports 0 corpus
PDFs and 0 cached `.docx`, state COLD, so the `--ensure` that the row tells you to run has nothing to
build from. A watchdog on a new pod therefore cannot tell a healthy gverify from a stopped one by that
row - it reads `unreadable` either way, and the age it shows is the age of the verdict files, not of a
run. The replacement I would make, not made here because it changes what the watchdog reports and needs
its own measurement: have `health.py` age the committed Google store (`benchmarks/gverify/`) by its own
newest verdict and by its git commit time, instead of hashing local `.docx` that the repository does not
carry. The store is what the stage actually produces; the `.docx` are an input this pod never has.

**4. `progress.py --amend` writes its note with the labels shifted.** `amend()` formats
`"amended: was google %s/%s, docx %s, txt %s"` with `(txt_failing, google_clean, docx_open, google)` in
that order, so the old `.txt` failing count is written where `google` is labelled and the old Google
total where `txt` is labelled. Today's note reads `was google 11/21, docx 161, txt 244` for a row whose
Google store was 21 clean of 244 and whose `.txt` failing count was 11; every amended row in
`PROGRESS.md` carries the same shift, e.g. 19 Dec. The columns of the row are correct - only the note's
labels are wrong. Not fixed: `progress.py` is protected. Today's row was amended through the tool from
`txt failing` 11 to the live 9, so the trend for 22 Dec is not read off a stale row.

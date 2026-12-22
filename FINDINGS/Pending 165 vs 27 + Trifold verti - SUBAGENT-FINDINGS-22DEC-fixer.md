# THE TWO SUB-AGENTS OF THE 22/23 DEC FIXER SLOT, AND WHAT EACH FOUND

Both were deployed in-turn (the platform had no one to answer later), both are registered in
`round.py --agent`, and both are named here so a later run can find them by id.

---

## Agent 1 - `Pending 165 vs 27` (role Explore)

**The question.** `pending.py` printed `PENDING (165) - this is the work` while `classpick.py`
refused with `27 item(s) you can close`. Two tools, one queue, two numbers 138 apart. Which counter is
wrong?

**Its answer: neither.** It read `pending.py:1808`, `pending.py:1956-1963` and `classpick.py:686-730`
and showed the two numbers answer two different questions, and that `pending.py` already prints the
bridge on its own next line.

**Verified afterwards, and one part of its answer was wrong.** It said the gap was the
decision-needed blockers (`_dec`). Measured: `pending.py` prints `0 need a decision` and `classpick`
prints `0 more need a decision`, so `_dec` is **0** and explains none of the gap. The real cut is the
**snapshot watermark** - `snapshot.status()` reads `68 frozen, 26 open, 141 deferred`, and
`classpick.py:715-720` drops the 141 rows added after the 07 Dec snapshot. So: neither counter wrong,
but the refusal printed one number for a two-number fact.

**What it changed in the tree.** It proposed `close` -> `take` in both refusal messages, which landed
in `769e19d24` - the count includes rows with no verdict yet, and `pending.py` had already renamed the
same quantity for that reason. The messages now print both numbers.

**Its second contribution, unasked and correct.** It spotted that `_apply_skip()` returns a 2-tuple at
`pending.py:199` and a 3-tuple at `:271` while the text path unpacks three. Reproduced by stubbing
`_skipped_ids()` to the empty set - `ValueError: not enough values to unpack (expected 3, got 2)` - and
fixed in the same commit. That is the state at the end of Stage B.

---

## Agent 2 - `Trifold verti`cal drift (role Explore)

**The question.** `401_trifold_brochure` renders one page correctly in LibreOffice (all 19 flow runs
at dy 0.00) and badly in Google (dy 24.75 to 99.38, growing down the page). What single mechanism
produces an accumulating vertical displacement, and where in the converter does it come from?

**Its measurements were sound and are used.** It extracted the PDF baselines with pymupdf and pdfminer,
dumped the docx internals, and found 32 `w:p`, 17 tables, 5 textboxes, and that the 180°-rotated
contact block is the only part that is off in LibreOffice.

**Its conclusion was WRONG, and this is the important part.** It proposed that `w:line` is written in
points into a twips field - a 20x error - and that the fix is a bigger `w:line` with `lineRule=exact`.
That construct is **deliberate and documented** at `DocxWriter.java:258-298`: `w:line = 1.38*size` is
the one box that makes Word and Google charge the same hairline, and the pitch is carried in
`w:before`. `FINDINGS/PITCH-IN-LINE-IS-REFUTED-AT-CORPUS-SCALE-18DEC-fixer.md` had already refuted it
at corpus scale. Applying its fix would have been a corpus-wide regression.

**What verifying it instead produced.** The real mechanism, and it matches the verdict to a tenth of a
point: LibreOffice honours `lineRule="exact"` and advances by `before + line/20`; Google does not
implement `exact`, lays its own box at the face's natural line height and charges `w:before` on top.
Google's box is **1.20 em**, not the `0.069 em` floor `HAIRLINE_EM` compensates for. Predicted excess
**+9.60** and **+6.11** pt per paragraph against measured **9.60** and **6.11**.

Full write-up, both refuted arms and the harness:
`FINDINGS/22DEC-GOOGLE-SUBSTITUTES-ITS-OWN-LINE-BOX-401-TRIFOLD-BOTH-CONSTRUCTS-BREAK-LO-22DEC-fixer.md`

---

## The lesson worth carrying

One agent was right on the mechanism and wrong on the cause of a count; the other was right on every
measurement and wrong on the construct. **Both were worth deploying, and neither was worth trusting.**
Every number either of them produced was re-run before it entered the tree, and the two claims that
did not survive that re-run are named above rather than quietly dropped.

# The LO regression is named: e3d0ac784 cost 33 documents

Bisected 13 Dec from the LibreOffice store's own snapshots. One boundary, one commit.

## The bisect

    08 Dec 20:09    engine 8ed6314c    244 rows    128 clean
    09 Dec 05:57    engine c0113d35    241 rows    130 clean    <- went UP
    09 Dec 16:17    engine 0ef903d2    244 rows     97 clean    <- dropped 33

Between the 05:57 snapshot (130 clean) and the 16:17 snapshot (97 clean) there is exactly **one**
commit that touches the engine:

    e3d0ac784   09 Dec 12:54
    engine: re-land the auto line box, scoped to the page - the 92-worse was a stale corpus

It adds `GOOGLE_LINE_EM = 1.18f` and `googleLineExcessTw` to `DocxWriter.java` - a prediction of
the line box Google lays, used to charge the overrun on a page.

## What it cost

33 documents dropped. Of those:

    18_displacement      31
    59_shape_anchor      10
    23_line_pitch         4
    page_count            2

Thirty-one of thirty-three fail the same check. That is one geometry decision, not 33 faults.

## The trap in its own commit message

It was landed on the belief that **"the 92-worse was a stale corpus"** - that the previous
measurement showing 92 documents worse was an artifact. So a change that had already been seen to
cost documents was re-landed because the evidence against it was judged unreliable.

The evidence was not unreliable. The LibreOffice store at 05:57 was 130 clean on one engine with
241 of 244 rows; four hours later, on the next engine, it was 97. Nothing else touched the engine
in between.

## What the fixer should take from this

1. **This is the named cause of the biggest loss in the repo.** 62 LO documents went between 08 and
   10 Dec; this commit is 33 of them, on one boundary.
2. **Decide revert or repair, not patch.** The commit adds a prediction constant used to charge
   page overrun. Reverting it returns 33 documents and takes LO back toward 130. Repairing it means
   finding why the prediction displaces 31 documents by the same check.
3. **Do not re-land a change whose cost was already measured, on the argument that the measurement
   was stale.** That argument is what put these 33 documents here. If a corpus is suspect, rebuild
   it and measure again - do not reason the cost away.
4. **The next 30 are a separate boundary.** 09 Dec 97 -> 10 Dec 67 is another drop with its own
   cause. Bisect it after this one is decided.

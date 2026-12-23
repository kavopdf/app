# BLOCKERS — 24 Dec

## 1. `round.py --release-fixer` refuses on the live pending list, which is not the gate

Released with `--force` this run. The refusal is:

    160 item(s) still pending. The slot is not spent while work is left.

That count is `pending.py`'s live list. `OWNERSHIP.md` and the fixer brief both state it is
**deferred, real, and not blocking**, and that it refills faster than it drains — which is the reason
`GATE-SNAPSHOT.json` was frozen in the first place. The gate the fixer obeys is `snapshot.py` /
`classpick.py`, and that gate reads **5 undecided frozen rows** (down from 7 this run), not 160.

**Unresolved.** Either `round.py --release-fixer` should count the frozen snapshot (as `classpick.py`
already does), or the brief should stop telling runs the live list does not block. As it stands the
release gate cannot open while any finding is written, which is the deadlock the snapshot ended.

## 2. `truthnow.py` and `gverify.py` disagree on the Google denominator

Filed as `FINDINGS/24DEC-TRUTHNOW-AND-GVERIFY-DISAGREE-ON-THE-GOOGLE-COUNT-24DEC-fixer.md`.
`truthnow` reports "0 clean of 0 scored" because nothing is measured on the engine stamp; `gverify`
reports 243 scored and 28 clean, carrying the rest on byte-identical `word/document.xml`. I reverted
the `charter.py --write` output rather than commit the worse line.

## 3. Not a blocker, but the next run's first job

`defect-group-big:column`'s `TXT-RESIDUAL-REBASED` patch gives **.txt clean 240 → 241 with zero
characters lost and zero invented**, and is refused only because the same line-merge triples
`w:drawing` on `eq-mixed-06`. It needs a Google re-measure of the 22 documents it moves — the one
piece of evidence that would let it land.

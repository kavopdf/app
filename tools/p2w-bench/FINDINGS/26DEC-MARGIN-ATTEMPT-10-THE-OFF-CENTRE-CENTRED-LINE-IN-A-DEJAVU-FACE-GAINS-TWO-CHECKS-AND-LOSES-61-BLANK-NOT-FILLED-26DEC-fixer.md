# 26 DEC — `defect-group-big:margin` attempt 10/10: the off-centre centred line in a substituted face is placed by `w:ind`, gains two Google checks, loses `61_blank_not_filled` — REVERTED, row SKIPPED at its limit

**Run:** fixer, 26 Dec 14:31 UTC slot · **Row:** `defect-group-big:margin` (9 → 10 attempts, limit 10) ·
**Outcome: REVERTED**, engine back at `658d89848a3cca19`, corpus 244/244, `regress.py --check` PASS.

## Why this lever

The landed 07 Dec construct (`DocxWriter.flowFromBox`, the `p.align == 1` branch) places a line by
indent only when it is centred **on the paper**: `|centre - ctx.pageWidthPt/2| <= 2 pt`. A line
centred inside a band — `rightTw` set, `<w:jc w:val="center"/>` still emitted — delegates its left
ink edge to the reader's substituted width in exactly the same way. That sub-branch was untried
(nothing in `ATTEMPTS.json` mentions it).

A read-only sub-agent read the lever space for this row and named it as the one untried construct,
and predicted it INERT (it reaches one document, `332_bom_on_drawing`, whose DejaVuSans Google
substitutes with Verdana at 1.006 width, so the predicted dx is 0.6 pt against a 2.0 pt tolerance).
The prediction was wrong on the gain and wrong on the loss.

## The change

`DocxWriter.java:7153-7163`, the `p.align == 1` non-column branch:

```java
boolean offCentre = Math.abs(centre - ctx.pageWidthPt / 2f) > 2f;
if (offCentre) {
    rightTw = (int) Math.max(0L, Math.round((ctx.pageWidthPt - b.right) * TWIPS_PER_PT));
    if (faceSubstituted(b)) placeByIndent = true;   // NEW
} else if (faceSubstituted(b)) {
    placeByIndent = true;
} else {
    leftTw = 0;
}
```

`placeByIndent` keeps the measured `w:ind w:left` and drops `w:jc center` (emission site
`DocxWriter.java:7474`). `faceSubstituted(b)` is the DejaVu-only predicate (`:7773-7800`).

## Measured

Built engine `be5a9dce9617ac46` (8 s), corpus converted 244/244 (1.9 min). `word/document.xml`
hash against `benchmarks/gverify/*.json`: **exactly 1 of 244 moved** — `332_bom_on_drawing`
(`ec9c1c63…` → `decd02a0…`).

| leg | HEAD | arm | what moved |
|:--|:--|:--|:--|
| Google (`gcheck --tag p2w-margin10-26dec --suffix m10a26`, 1 of 1 scored, 0 refused) | 44/47, failed `18_displacement`, `47_margins`, `60_text_column_right_edge` | **45/47**, failed `18_displacement`, `61_blank_not_filled` | **+`47_margins` +`60_text_column_right_edge`**, **−`61_blank_not_filled`** |
| LibreOffice (`gverify --lo`, same document) | 45/47, failed `18_displacement`, `59_shape_anchor` | 45/47, same two | unchanged |

Google clean 28 → 28, LibreOffice clean 75 → 75, refused 0 of 244 on both gates.

## Verdict

`regress.py --check` **REFUSES**:

```
docx: 1 document(s) whose bytes this change moved newly fail Google check(s) the committed verdict passed:
332_bom_on_drawing  newly fails 61_blank_not_filled
REFUSED. This commit would land a regression or an unmeasured engine.
```

The document gained two checks and lost one it passed — the rule "no document gets worse" refuses
the arm on its own. The arm is not landed; the tree is reverted.

**What it proves.** The off-centre centred line in a substituted face IS reachable (1 of 244
documents) and `47_margins` there is NOT inert — the predicted 0/0 is refuted. The lever is
refused on the price, not on the reach: `61_blank_not_filled` (ink drawn into a region the source
shows blank) is the cost of dropping `w:jc center` on that line. A narrower form — the same
construct gated on the line's own band geometry rather than on the face — is the only thing that
would reopen it, and the row has no attempt left to spend.

## Row closed

This was attempt **10 of 10**. `skip.py --attempt` returned
`defect-group-big:margin: attempt 10/10 - NOW SKIPPED`. `snapshot.py` → **68 frozen, 8 still
open** (was 9). `skip.py --status` → `SKIPPED defect-group-big:margin reached 10 attempts
without closing`.

## State left in the tree

`DocxWriter.java` reverted to HEAD; engine `658d89848a3cca19` rebuilt; corpus 244/244 reconverted;
`benchmarks/gverify/332_bom_on_drawing.json` and `benchmarks/gverify-lo/332_bom_on_drawing.json`
restored to HEAD; `regress.py --check` **PASS**; `gverify.py --report` 0 refused both gates,
Google clean 28, LO clean 75.

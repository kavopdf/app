# Row-height rung: gate it on one laid pixel-bucket over the page pitch

Repo https://github.com/kavopdf/app, throwaway clone at HEAD `99f7086`.
File `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`, method
`private static void table(StringBuilder sb, PdfToWord.Table t, Ctx ctx)` (opens at line 6048).
Nothing was committed; the clone's working tree was restored to clean (`git status` empty).

## 1. The change (one hunk, applies clean at 6747, verified with `git apply --check`)

Old, line 6750:

```java
            if (pitchBinds && footRoom && rowHeightTw > ROW_RUNG_UNDER_TW) rowHeightTw -= ROW_RUNG_UNDER_TW;
```

New:

```java
            boolean rungOneBucketOver = pitchTwHere > 0
                    && laidTw(rowHeightTw) - laidTw(pitchTwHere) == 15;
            if (pitchBinds && footRoom && rungOneBucketOver
                    && rowHeightTw > ROW_RUNG_UNDER_TW) rowHeightTw -= ROW_RUNG_UNDER_TW;
```

(plus the comment block in the patch file). Patch: `row-rung-one-bucket.patch`.

Why the comparison is `laidTw(a) - laidTw(b) == 15` and not `laidTw(rowHeightTw) - pitchTwHere == k`:
`laidTw(d) = (round(d/15)+1)*15` adds the same +1 bucket to both sides, so the difference of the
two laid heights is exactly the difference of their bucket indices times 15. Against the raw pitch
the same two examples read 390-360 = 30 and 375-360 = 15, i.e. the number you would have to write
is 30, and it is not stable: with pitch 364 and declaration 379 the raw difference is 26, not 30,
while the bucket difference is still 15. Arithmetic check (Python, same rounding as Java
`Math.round(float)`), pitch 360:

    decl 360 -> laid 375  gate: keep  (laidTw(360)-laidTw(360) = 0)
    decl 375 -> laid 390  gate: TAKE  (laidTw(375)-laidTw(360) = 15)
    decl 380 -> laid 390  gate: TAKE  (same bucket as 375)
    decl 385 -> laid 405  gate: keep  (2 buckets over)

The gate admits a window of three 5-twip declarations at the foot of one bucket (367.5..382.5 for
pitch 360). That is inherent: a bucket is 15 wide and a declaration is a point in it.

## 2. Variables used, and where each is assigned

| identifier | type | assigned at | meaning at 6750 |
|:--|:--|:--|:--|
| `pitchTwHere` | `int` | 6611, `int pitchTwHere = rowTwHere;` — single assignment, never reassigned | the page's own row pitch in twips for this row |
| `rowTwHere` | `int` | 6580 `= rowTw` (the table's average, from 6350 `rowTw = extentPt/rowCount*TWIPS_PER_PT`); reassigned 6584 `= round((rowEdge[r+1]-rowEdge[r])*TWIPS_PER_PT)` when `exactRows`; reassigned 6593 to the paper remainder when the last row straddles the sheet | source of `pitchTwHere`; not read again after 6611 except at 6612 and 6692 |
| `rowHeightTw` | `int` | 6693 `= Math.max(rowTwHere, rowLineTw)`; reassigned 6695 by `twScale(rowHeightTw, ctx.squeeze)` when `ctx.squeeze != 1f`; reassigned at 6750 by the rung; later 6788 (excess charge) and 6836 (recut content floor) | the row's declared height in twips — the number written to `w:trHeight w:val` at 6878 |
| `rowLineTw` | `int` | 6653 `= baseLineTw`, floored by the cell's type size at 6668, capped by `rowCapTw` at 6676 | the row's content line; only enters via `rowHeightTw`/`pitchBinds` |
| `laidTw` | `private static int laidTw(int)` | 69-71, `(Math.round(declaredTw/15f)+1)*15` | Google's staircase, static and in scope |
| `pitchBinds` | `boolean` | 6692, `rowLineTw <= rowTwHere` | unchanged |
| `footRoom` | `boolean` | 6705 `= true`, relaxed to `true` again at 6745 | unchanged |
| `ROW_RUNG_UNDER_TW` | `static final int` | 54, `= 10` | unchanged |
| `exactRows` | `boolean` | 6396 | decides whether `rowTwHere` is the page's per-row pitch or the table average |
| `rowCapTw` | `int` | 6590 `= -1`, set at 6593 | > 0 exactly on the straddling last row |

`pitchTwHere` is in scope at 6750: declared at 6611 inside the same `for (int r = 0; r < keepRows; r++)`
body, no inner block between 6611 and 6750 re-declares or shadows it, and it is read at 6742-6744
inside a nested block, so the compiler already proves the scope. **The "if `pitchTwHere` is not in
scope" fallback is therefore not needed**: the exact expression if it were would be
`laidTw(rowHeightTw) - laidTw(rowTwHere) == 15`, because `pitchTwHere` *is* `rowTwHere` (6611), and
`rowTwHere` is declared at 6580, i.e. 170 lines earlier in the same block.

## 3. Where the predicate cannot be computed, and the nearest place it can

1. **The straddling last row.** At 6591-6594, when `keepRows < t.rows.size() && r == keepRows - 1`,
   `rowTwHere` — and therefore `pitchTwHere` — is overwritten with the sheet's remaining height, so
   the predicate compares the declaration to a *paper cap*, not to a page pitch. Nearest honest
   place: capture the pitch before the cap, `int pagePitchTw = rowTwHere;` between 6586 and 6590,
   and test against `pagePitchTw`. Not in the patch: it is a second decision (a capped row is cut
   anyway, and `rowCapTw > 0` also disqualifies the row from the excess budget at 6771).
2. **`!exactRows`.** Then `rowTwHere` is the table's average pitch (6350), not this row's, so the
   predicate is computable but answers a different question — the same limitation the existing
   `pitchTwHere` logic already carries.
3. **`ctx.squeeze != 1f`.** `rowHeightTw` was already scaled at 6695 before 6750, while
   `pitchTwHere` is not scaled, so at 6750 the test compares a squeezed declaration to an unscaled
   pitch and will essentially never be exactly one bucket: the rung silently stops firing on
   squeezed pages, where today it can fire. Nearest place where the test means what it says:
   compute the boolean immediately after 6693, before the `if (ctx.squeeze != 1f)` block, and read
   it at 6750. Moving it there is the right call if squeezed pages matter; it is a placement
   decision, not an arithmetic one.
4. **The re-cut (`t.recut`) content floor** at 6836 raises `rowHeightTw` *after* the gate has been
   evaluated, so for those rows the decision is taken on a height that is not the one written.
5. **The pre-pass at 6520-6573** already has `rowTw0` = the row's own pitch (6525) and `rowH0`
   (6551), so it can compute the same predicate; see the companion patch.

## 4. Companion hunk (separate file, not part of the minimal change)

`pitchRungRows` (6520-6573) is the count that gates the relaxed-foot-room branch at 6742, which
sets `rungToPitch` and so suppresses the deficit fill at 7203. It counts rows where the *old*
predicate would fire. After the gate, that count over-counts, and a row can get `rungToPitch = true`
for a rung that is no longer taken. The one-line mirror of the gate, at 6569:

```java
                if (rowTw0 > 0
                        && laidTw(rowH0) - laidTw(rowTw0) == 15
                        && laidTw(rowH0 - ROW_RUNG_UNDER_TW) <= rowTw0
                        && (lowest0 - topPt0) <= rowTw0 / (float) TWIPS_PER_PT) {
```

Patch: `row-rung-prepas-consistency.patch`. Both patches apply to a clean tree and to each other
(`git apply --check` on both orders).

## 5. Two alternative predicates, for the record

* **Strictly "the rung lands the row on the pitch's bucket"** — a strict subset of the patch, and
  the form the existing relaxed-foot-room branch at 6743 already uses:
  `laidTw(rowHeightTw - ROW_RUNG_UNDER_TW) == laidTw(pitchTwHere)`. For pitch 360 it admits
  declarations 370 and 375 but not 380: at 380 the rung's 370 still lays 390, i.e. the rung costs
  0.5 pt in LibreOffice and changes nothing in Google. If the 20 regressions survive the gate,
  this is the next narrowing to try.
* **The 06 Dec finding's draft one-liner**, `rowHeightTw > pitchTwHere + ROW_RUNG_UNDER_TW`, is an
  open inequality: it fires on every row more than 10 twips over the pitch, including rows two or
  more buckets over. It reproduces the hypothesis's two examples but not "only when one bucket
  taller".

## 6. What remains unproven until it is measured

Nothing in this note is a measurement of the corpus: it is source reading plus arithmetic on
`laidTw`. Whether the gate keeps the 51 documents that `ROW_RUNG_UNDER_TW = 0` improved and
releases the 20 it made worse is untested — the gate is strictly weaker than setting the rung to 0
(it still fires on rows one bucket over the pitch, which is a non-empty set on any table whose
declared heights are quantised above its pitch), so it will not reproduce the 51/166/20 split, and
the size of the residual is a number only a corpus run gives. Three further things are untested:
that the released rows (declaration at or under the pitch's bucket) are the ones whose 0.5 pt
accumulation causes the eight worst regressions; that the rows the gate keeps are the ones Google
needs (the LibreOffice `share5` instrument is documented in `FINDINGS/BUCKET-RULE-04DEC-...` as
moving in the *opposite* direction to Google on this construct, so a `share5` result for this arm
would not settle it — the three regressions named in the 06 Dec finding need a Google export,
control and arm in one slot); and what `ctx.squeeze != 1f` does to the firing rate, which the
placement question in §3(3) turns on. Also unverified here for want of a JDK in this sandbox: that
the patched file compiles. The change is a single boolean local with unchanged types, and the
precedence (`-` before `==` before `&&`) is what the parenthesisation-free line relies on, but no
`javac` was run.

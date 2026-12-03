# Does the whole-point quantisation reach COLUMN x as well as ROW y?

Repository: `github.com/kavopdf/app`, cloned read-only to `/scratch/work/CS`.
All citations are `app/src/main/java/com/kavopdf/app/engine/PdfToWord.java` unless stated otherwise.

**Short answer:** Yes. The rounding that reaches the model is **not** the `Math.round` in `mergeEdges`
(that one is only a grouping key). It is `pointKey`, whose rounded output is *read back out* by
`keyX`/`keyY` and written into every cell rectangle — so it quantises x and y identically, and
`colX` ends up whole-point exactly as `rowEdge` does. The true float is still present inside the
grouping code (`isect` holds the `Edge` objects, which carry the un-rounded `x0`/`top`), so a fix
can recover it there without re-parsing the page.

---

## The value path, in order

```
pageEdges (8915-8928)            float x0/top from the drawing operators
  -> findTables (8930-8949)      EDGE_MIN filter
  -> mergeEdges (7784-7799)      snapEdges average (floats) then group by Math.round  [key only]
  -> edgesToIntersections (7811-7830)   pointKey(v.x0, h.top)                      [ROUNDS]
  -> intersectionsToCells (7853-7881)   keyX/keyY -> cells {left,top,right,bottom} [ROUNDED OUT]
  -> cellsToTables (7884-7916)   corner strings from the same rounded floats
  -> tableFromCells (7923-...)   C = c[0], R = c[1] -> t.colX, t.rowEdge           [ROUNDED STORED]
```

---

## Answer 1 — Where does the rounding happen, and is the rounded value stored or only a key?

There are **three** `Math.round` sites. Only one of them destroys the value.

**(a) `mergeEdges`, line 7791 — grouping key only, does NOT quantise the stored value.**

```java
7791:                int key = Math.round(horiz ? e.top : e.x0);
```

The key is used only for the `HashMap` bucket; what comes back out of the bucket is the `Edge`
object itself, and `joinEdgeGroup` copies its float fields through untouched:

```java
7773:                            ? new Edge(true, last.x0, last.top, eMax, last.top)
7774:                            : new Edge(false, last.x0, last.top, last.x0, eMax));
```

So after `mergeEdges` the edge geometry is still fractional. (The `Math.round` key here *can* split
two collinear edges that snapped to values either side of a half-point into different groups so they
never get joined — a secondary defect — but it does not itself round any coordinate that is stored.)

**(b) `pointKey`, line 7803 — this is the one that rounds x AND y.**

```java
7802:    private static long pointKey(float x, float y) {
7803:        return ((long) Math.round(x) << 32) | (Math.round(y) & 0xffffffffL);
7804:    }
```

`x` and `y` are treated identically — `Math.round` on each half of the 64-bit key. There is no
asymmetry between the horizontal and vertical axis anywhere in this function.

It is applied at the intersection:

```java
7819:                    long key = pointKey(v.x0, h.top);
```

**(c) `keyX` / `keyY` decode the rounded integer back out, and it is written into the model.**

```java
7806:    private static float keyX(long key) { return (float) (key >> 32); }
7808:    private static float keyY(long key) { return (float) (int) (key & 0xffffffffL); }
```

```java
7859:            float px = keyX(pt), py = keyY(pt);
```

```java
7873:                        cells.add(new float[]{px, py, keyX(rp), keyY(bp)});
```

`cells` is therefore `{left, top, right, bottom}` in **whole points**, in both axes. `keyX` returns
`(float)(key >> 32)`, i.e. an integral float — the fractional part is gone before the cell exists.

**So: the rounded value is the one stored, not merely a grouping key.** It flows through
`tableFromCells` unchanged:

```java
7925:        for (float[] c : group) { colXs.add(c[0]); rowYs.add(c[1]); }
```

```java
8063:        for (int r = 0; r < nrow; r++) rowEdge[r] = R.get(r);
8065:        t.rowEdge = rowEdge;
8068:        for (int i = 0; i < ncol; i++) cx[i] = C.get(i);
8070:        t.colX = cx;
```

`C` and `R` are the sorted `TreeSet`s of `c[0]` and `c[1]`, i.e. of `keyX`/`keyY` output. `rowEdge`
takes `R`, and `colX` takes `C` — **the two are built by the same two lines, from the same rounded
cell array.** `cx[ncol] = right;` (8069) where `right = Math.max(right, c[2])` over the same rounded
cells, so the last column edge is rounded too.

The downstream consumer confirms the x half is load-bearing, not cosmetic —
`app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`:

```java
6025:                colTw[c] = Math.max(1, Math.round((float) ((t.colX[c + 1] - t.colX[c])
```

i.e. column width in twips comes from a **difference of two whole-point `colX` values**, exactly the
mechanism that produces `w:trHeight` 360/380 from `rowEdge`.

(For completeness: the other two places that assign `t.rowEdge`/`t.colX` — 9217-9229 and 9625-9638 —
belong to the *text-derived* table builders, which take their edges from glyph baselines/columns and
are not on the ruled path. `recutColumnBands` copies them unchanged: `8665: u.colX = t.colX.clone();`)

---

## Answer 2 — Can a uniform off-grid column pitch produce alternating `colX` values?

**Yes — measured on a real PDF in the repo, and it alternates exactly as the rows do.**

Experiment: I ported `snapEdges` → `mergeEdges` → `joinEdgeGroup` → `pointKey`/`keyX`/`keyY` →
`edgesToIntersections` → `intersectionsToCells` → the `colX`/`rowEdge` build of `tableFromCells` to
Python (`/scratch/work/exp/port.py`), fed it the drawn rules of real corpus pages via pdfplumber, and
printed both the raw rule positions and the resulting `colX`.

`benchmarks/corpus-extra/script-tamil-01.pdf`, page 0 — five column rules at a uniform 123.30 pt pitch:

```
raw vertical x:  [51.1, 174.4, 297.7, 421.0, 544.3]     <- uniform 123.3 pitch
colX:            [51.0, 174.0, 298.0, 421.0, 544.0]
col diffs:       [123.0, 124.0, 123.0, 123.0]           <- the page draws 123.3 four times
```

The fractional part drifts .1 → .4 → .7 → .0 → .3 across the row, so `Math.round` at 7803 lifts
297.7 to 298 while leaving its neighbours alone, and the pitch becomes 123/124/123/123 — the exact
column analogue of 18/18/19/18/19 in the row case.

Second page, `benchmarks/corpus-extra/Prakashan_Print_Fidelity_Handbook.pdf`, page 4 — uniform
61.861 pt pitch, seven steps:

```
after mergeEdges vertical x: [39.885, 117.2109, 148.6763, 184.2266, 246.0872, 298.5933, 307.9479, 369.8086, 431.6692, 493.5299, 555.3906]
colX (C + right):            [40.0, 117.0, 149.0, 184.0, 246.0, 308.0, 370.0, 432.0, 494.0, 555.0]
col diffs:                   [77.0, 32.0, 35.0, 62.0, 62.0, 62.0, 62.0, 62.0, 61.0]
```

Seven columns at 61.861 pt become 62,62,62,62,62,62,61 — 434 pt of grid where the page drew
432.03, i.e. a ~2 pt drift in the table's own width, the horizontal twin of the 5.8 pt row drift.
Note the same run also shows `rowEdge` quantised on the same page
(`[158.0, 181.0, 204.0, 226.0, 247.0, ...]` from rules at 158.0194, 181.1169, 204.2145, 225.5003,
246.786).

Corroboration inside the repo's own notes: `FINDINGS/29NOV-PRAKASHAN-DUP-TABLE.md:64` records a ruled
table as `colX=[307.0, 336.0, 425.0, 555.0]` — every entry a whole point — while the text-derived
tables on the same page (lines 65-66) carry fractions, `colX=[39.69, 306.14, 380.84]`. The ruled path
is the one that is snapped to integers.

Caveat on the experiment, stated plainly: my harness derives rules from pdfplumber rather than from
PDFBox's path collector (`pageEdges`, 8915-8928), so the exact edge lists may differ slightly from the
Java run. The quantisation itself is a faithful port of 7791-7876 and the arithmetic is unaffected —
but the *page-specific* colX numbers above are from my port, not from an executed Java build.

---

## Answer 3 — Is the un-rounded value still recoverable inside the grouping code?

**Yes. `snapEdges` already averages, and the `Edge` objects carrying the true float are still sitting
in the intersection map when the rounding is applied.**

`snapEdges` (7711-7752) computes a mean over each cluster — it is already the "one-line mean" the
question asks about, but it runs *before* the rounding, so it preserves precision rather than
recovering it:

```java
7742:                for (Edge e : cluster) sum += horiz ? e.top : e.x0;
7743:                float avg = sum / cluster.size();
```

After it, `mergeEdges`/`joinEdgeGroup` carry that `avg` through as a float (7773-7774). So at
`edgesToIntersections` the edges are fractional — and the map it returns keeps them:

```java
7822:                        slot = new List[]{new ArrayList<Edge>(), new ArrayList<Edge>()};
7825:                    slot[0].add(v);
```

`slot[0]` is the list of vertical edges at that point and `slot[1]` the horizontal ones, each still
holding `x0`/`top` as floats. **The true value is therefore reachable inside `intersectionsToCells`**,
which currently throws it away by calling `keyX`/`keyY` (7859, 7873).

Verified on the same page as Answer 2 — the mean of the edge `x0` values behind each rounded key:

```
x=  51.0  mean_v_x0= 51.1000  n=1
x= 174.0  mean_v_x0=174.4000  n=1
x= 298.0  mean_v_x0=297.7000  n=1
x= 421.0  mean_v_x0=421.0000  n=1
x= 544.0  mean_v_x0=544.3000  n=1
```

The exact page-drawn 51.1 / 174.4 / 297.7 / 421.0 / 544.3 come straight back out of the group. So the
fix is not a re-parse and not a tolerance heuristic: it is replacing the decoded integer with the mean
of the members already in the slot (or, where a slot has one member, simply `slot[0].get(0).x0` /
`slot[1].get(0).top`). Caveat: the *bucket* is still keyed by `Math.round`, so two genuinely distinct
rules 0.6 pt apart still collapse into one point; recovering the mean fixes the value of a point, not
the merging of two near-but-distinct points.

---

## What a fix would touch

- **`intersectionsToCells`, PdfToWord.java:7859 and 7873** — the primary change. Stop emitting
  `keyX(pt)`/`keyY(pt)`; emit the mean of the `Edge` fields in `isect.get(pt)[0]` (x) and
  `isect.get(pt)[1]` (y), i.e. `v.x0` / `h.top`. Both axes, so this fixes `rowEdge` and `colX` in one
  edit. Line 7871's `pointKey(keyX(rp), keyY(bp))` should stay on the *rounded* key — it is looking up
  the far corner of the rectangle, and the key must match the map.
- **`pointKey` / `keyX` / `keyY`, 7802-7808** — keep for lookup and identity; do not keep as the value
  source. Optionally widen the key (e.g. round to 1/10 pt) so distinct rules 0.6 pt apart stop merging.
- **`edgesToIntersections`, 7819** — unchanged keying, but the slot lists are what make recovery
  possible; if that structure is refactored, the float must be preserved alongside the key.
- **`mergeEdges`, 7791** — the `Math.round` bucket splits collinear edges that straddle a half point;
  a tolerance-based bucketing (or keying on `snapEdges` clusters) removes that secondary defect. It
  does not by itself change stored coordinates.
- **`tableFromCells`, 7925, 8063-8070** — no change needed if the cells arrive fractional; `C`/`R`
  are built from the cell values and `colX`/`rowEdge` follow. The 6 pt narrow-column rejection at
  7938-7942 and `edgeIdx` lookups are difference-based and tolerate fractional edges.
- **`DocxWriter.java:6025` and the `rowEdge` pitch sites (6460, 6587, 6661, 6904)** — no change; they
  read `colX`/`rowEdge` differences and will simply produce the page's true pitch once the values are
  fractional. Worth re-measuring the twips output after the fix rather than editing it.

**The single line a fix starts at: `PdfToWord.java:7873`** (with 7859 as the same edit for the
rectangle's top-left corner).

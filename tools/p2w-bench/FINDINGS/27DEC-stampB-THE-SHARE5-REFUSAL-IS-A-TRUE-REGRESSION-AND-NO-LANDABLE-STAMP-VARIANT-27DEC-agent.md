# `share@5` and the stamp-rotation refusal — read-only analysis

Repository `kavopdf/app` at `0580f1b4ad6ee07b94ec39a878a95b54198320e5` (2026-12-26).
Nothing in the repository was modified, committed or pushed; no corpus conversion was run
(the engine's PDF→.docx build was never invoked). Everything below was measured by rendering
four already-existing `.docx` files with the sandbox's LibreOffice 7.4.7.2 (the build named in
`benchmarks/RANKING.csv`'s `renderer` column, `lo-7.4.7.2-c2cb43f9c758a342`) and scoring them
with `benchmarks/p2w.py`'s own `position()`.

## Short answer

1. `share@5` is the **percentage of the SOURCE PDF's ink pixels that sit more than 5 px from the
   nearest ink pixel of our rendered `.docx`**. **Higher is worse.** It is computed on the
   **LibreOffice** render of the `.docx`, against the source PDF render.
2. The refusal is a **TRUE regression, not a false positive**. The arm's `.docx` differs from
   HEAD's by exactly one attribute (`<a:xfrm rot="16200000">` / `"10800000"`), and that one
   attribute moves the stamp's **drawn frame** off the ink the source drew it on: the share of the
   stamp box's source ink that is more than 5 px from our ink goes **2.92 % → 53.92 %** (03) and
   **0.00 % → 70.07 %** (04). The 6.8 noise floor does not apply here — it is calibrated on
   `.docx` files whose bytes did **not** change, and these bytes changed.
3. **Yes** — the **split-anchor** mechanism (attempt 3) clears `35_rotation` on both documents with
   `share@5` **exactly** at HEAD (22.64 and 3.28, reproduced independently here). It is refused by
   a *different* hard ratchet: `google_safe.py`'s per-document construct count (+1 `w:drawing` /
   `wp:anchor` per stamp). So: a variant exists that satisfies the two conditions asked; no variant
   is currently landable.
4. **Same quantity, different instrument and different baseline.** `benchmarks/gate.py`'s
   `NOISE_FLOOR = 6.8` is applied to the same `share@5` column of `RANKING.csv`, but against a
   *remote* baseline (`raw.githubusercontent.com/.../RANKING.csv`) and it only writes a verdict
   string in `STATE.json` (exit code 0). `regress.py --check` compares against the *committed* table
   (`git show HEAD:benchmarks/RANKING.csv`) and `DEBT-SNAPSHOT.json`, at `> before + 1e-9`, and
   exits non-zero.

---

## 1. What `share@5` is, and which way is better

### The computation — `benchmarks/p2w.py`

`position()` (p2w.py:1136–1145):

```python
def position(src,our):
    H=max(src.shape[0],our.shape[0]); W=max(src.shape[1],our.shape[1])
    sm=pad(src,H,W)<INK; om=pad(our,H,W)<INK
    n=int(sm.sum()); no=int(om.sum())
    ...
    d,_=edt(om,sm.shape)
    un=sm&(d>1)
    shares={t:round(float((sm&(d>t)).sum())/n*100,2) for t in SWEEP}
```

`SWEEP=[1,2,3,5,10]`, `INK=68`, `DPI=150` (p2w.py:103–104). So for `t=5`:

* `sm` = **source** ink mask (the source PDF page, rendered at 150 DPI, rotation neutralised by
  `_pix()` at p2w.py:1244–1248);
* `om` = **our** ink mask (the LibreOffice render of the engine's `.docx`);
* `d` = Euclidean distance from every pixel to the nearest pixel of `om` (`edt()`);
* `shares[5]` = **(source ink pixels farther than 5 px from our ink) / (all source ink pixels) × 100**.

The numerator is source ink that our render failed to cover; the denominator is the source's own
ink. **A larger number therefore means more of the source's ink is missing or displaced → a worse
document.**

The source side of the comparison (`measure_doc`, p2w.py:1482, 1500–1502):

```python
ds=fitz.open(pdf); do=fitz.open(rp)          # rp = conv(dx,tmp) = the soffice render of the .docx
...
a=_pix(ds[i],m); b=_pix(do[i],m)
p=position(a,b)
```

`conv()` (p2w.py:934–942) is `soffice_pdf([dx], od, ...)` — LibreOffice. Confirmed by the table
itself: every `03_stamp_vertical_90deg` / `04_stamp_180deg_upside_down` row in
`benchmarks/RANKING.csv` carries `renderer = lo-7.4.7.2-c2cb43f9c758a342`.

The published number is the **worst page**: p2w.py:1554 `share5=worst["shares"][5] if worst else 0.0`
(both these documents are 1 page, so it is page 1). The column is written to `RANKING.csv` at
p2w.py:2277–2278, and the table is ranked by it (p2w.py:2239–2241:
`r=sorted(seen.values(),key=lambda x:(-x['share5'],-x['max_pt']))` — largest first).

### The direction, in the gate's own words

`tools/p2w-bench/regress.py:17–19`:

```
    .docx   share@5px went UP for any document. share5 is the share of the page's ink that sits
            more than 5 px from where the page drew it, so a larger number is a worse document.
            The bar for FIXED is share5 <= 1.0 (99 %), but the bar for NOT WORSE is zero movement
            upward - a document at 40 may not drift to 40.1.
```

and `problem_name()` (p2w.py:1209): `if share5 <= 1.0: return "none"   # 99 %: at most 1 % of ink over 5 px away`.

**So: a RISE in share@5 is a worsening. Higher is worse.**

---

## 2. Is the `regress.py --check` refusal on these two documents a TRUE regression?

### What the gate actually does

`tools/p2w-bench/regress.py:1562` (docx table clause, against the last commit's table):

```python
        if pv is not None and c > pv + 1e-9:
            ...
            if _unchanged is not None and d not in _unchanged:
                print("  docx: UNCHANGED-BYTES %-26s %.2f -> %.2f vs the last commit" ...)
                continue
            worse.append((d, pv, c, "share@5 up %.2f -> %.2f vs the last commit" % (pv, c)))
```

`regress.py:769` (debt clause, against the frozen `DEBT-SNAPSHOT.json` level — 22.64 and 3.28):

```python
        if before is not None and c is not None and c > before + 1e-9:
            out.append((d, before, c, "DEEPENED", j))
```

Both are strict, per-document, zero-tolerance. The only noise handling in this gate is
**byte-identity** (`unchanged_bytes_set()`, regress.py:1188–1210): a document is excused *only*
when this build's `.docx` content hash equals the previous build's, on the ground that
"a document whose bytes this change did not touch cannot have been made worse by this change".

### The arm's bytes DID change — and by exactly one attribute

`word/document.xml` of the released arm (`p2w-stamp-rot-26dec`) vs HEAD (`p2w-stamp-revert-26dec`)
differs by one line in each document:

```
03_stamp_vertical_90deg      -<a:xfrm>   +<a:xfrm rot="16200000">
04_stamp_180deg_upside_down  -<a:xfrm>   +<a:xfrm rot="10800000">
```

So the `UNCHANGED-BYTES` escape cannot apply: this change is the sole difference between the two
`.docx` files. Anything that moved in the render, moved because of that attribute.

### Measured here, from the committed/released bytes

Source PDFs from the `corpus-v1` release (`p2w-batch-1.zip`), `.docx` from the release assets
`p2w-stamp-revert-26dec` (HEAD bytes), `p2w-stamp-rot-26dec` (attempt 2), `p2w-stampsplit-26dec`
(attempt 3). Rendered with soffice, scored with `p2w.position()`:

| document | HEAD | rot-only arm | split-anchor arm | committed `RANKING.csv` |
|---|---:|---:|---:|---:|
| 03_stamp_vertical_90deg | **22.64** | **25.85** | **22.64** | 22.64 |
| 04_stamp_180deg_upside_down | **3.28** | **6.94** | **3.28** | 3.28 |

The HEAD numbers reproduce the committed table to the digit, and the arm's numbers reproduce the
fixer's report to the digit (22.64→25.85, 3.28→6.94). **The measurement is deterministic on these
two documents**: three renders, three variants, exact agreement — there is no scatter here for a
noise floor to absorb.

### Where the ink actually moved

Splitting the source ink into "inside the stamp box" and "outside it" (box rectangle taken from
`wp:positionH/positionV` + `wp:extent` in the `.docx`), with the same 5 px rule:

| document | variant | share@5 (all) | far-in-box / box source ink | far-outside-box / other source ink |
|---|---|---:|---:|---:|
| 03 | HEAD | 22.64 | 64 / 2192 = **2.92 %** | 8873 / 37283 = 23.80 % |
| 03 | rot arm | 25.85 | 1182 / 2192 = **53.92 %** | 9021 / 37283 = 24.20 % |
| 03 | split arm | 22.64 | 64 / 2192 = 2.92 % | 23.80 % |
| 04 | HEAD | 3.28 | 0 / 2215 = **0.00 %** | 2107 / 62110 = 3.39 % |
| 04 | rot arm | 6.94 | 1552 / 2215 = **70.07 %** | 2910 / 62110 = 4.69 % |
| 04 | split arm | 3.28 | 0 / 2215 = 0.00 % | 3.39 % |

The HEAD-vs-arm render ink difference is confined to the stamp box exactly
(03: 7113 px, bbox x 991–1240, y 794–1048 = the box x 1005–1231, y 795–1048; 04: 9427 px,
bbox x 623–1004, y 803–957 = the box x 625–1003, y 805–956). The colour of the changed pixels is
the stamp's frame stroke, not text: 03 median RGB ≈ (33, 56, 147) — the `0D268C` blue of the
`<a:ln>` in the custGeom — and 04 median RGB ≈ (123, 21, 39), dark red. The text ink is unchanged
(03 non-blue ink: 31457 px at HEAD, 31452 px in the arm, same bbox).

### Why it moves — the geometry, measured from the `.docx`

The stamp box at HEAD is a `wps:wsp` whose `wps:spPr` carries a `a:custGeom` that **already draws
the frame in the source's rotated orientation**; `a:xfrm` has no `rot`:

* 03: box extent 108.45 × 121.52 pt; the drawn frame is 55.15 × 121.52 pt, centred in the box.
* 04: box extent 181.79 × 72.94 pt; the drawn frame is 181.79 × 63.60 pt, offset −4.67 pt in y.

LibreOffice ignores `a:xfrm rot` for the text box's **text** but rotates the **shape's outline**
about the shape centre (recorded in the writer itself, DocxWriter.java:8515 and 8927; D-13/D-16).
So the one added attribute:

* 03 — turns a 55.15 × 121.52 frame by 90° about the box centre → 121.52 × 55.15, which is **wider
  than the 108.45 pt box**, so the frame is drawn where the source has none (the arm's diff bbox
  extends to x 1240, 9 px right of the box edge, and to x 991, 14 px left of it).
* 04 — turns a frame whose centre is 4.67 pt above the box centre by 180° → displaced by 9.34 pt
  ≈ 19 px, well past the 5 px tolerance.

That is exactly what the numbers show: at HEAD the frame ink is 0–3 % off the source's frame ink;
after the attribute it is 54–70 % off. **The frame was right and the change made it wrong.**

### Verdict on Q2

**A true regression, not a noise-floor false positive.** Reasons, in order of weight:

1. The change is one attribute on one shape, and the entire rise is inside that shape's own ink.
   A `share@5` rise that is 100 % localised to the element that was edited is signal, not
   instrument drift.
2. The gate's own noise mechanism is byte-identity, and the bytes changed. The 6.8 floor is a
   property of *unchanged* files (see §4) and cannot be invoked for a file the change edited.
3. The measurement is deterministic here: HEAD and the split arm both read 22.64 / 3.28, matching
   the committed table to two decimals, so the ±3.21 / ±3.66 deltas are far outside any scatter
   observed on these two documents.
4. Independently of `share@5`, the underlying fact is a visual fact: the stamp frame that sat on
   the source's frame ink now does not.

Two honest qualifications, neither of which rescues the arm:

* **The rise is on the LibreOffice leg only.** `share@5` in `RANKING.csv` is measured on the LO
  render; Google was never scored on this metric. The arm's Google leg was check-counted
  (36→37/44 and 36→37/42, 0 checks lost) but not ink-scored, so "Google got no worse in ink" is
  not established either way.
* **The gain the arm buys is a `.docx` read, not a render improvement.** `35_rotation`
  (verify_google.py:3562–3730) reads the `.docx`: every off-level source run must be contained in
  a `wps:wsp` anchor whose angle (`wps:spPr/a:xfrm/@rot` or `wps:bodyPr/@vert`) is within
  `ROT_ANGLE_TOL = 2.0` (verify_google.py:3614), keep floor `ROT_KEEP_FLOOR = 0.8` (:3621),
  `ROT_INVENTED_MAX = 0` (:3629); helper `docx_rot_anchors()` at verify_google.py:1549–1600. I ran
  `docx_rot_anchors()` on the three `.docx` files:

  ```
  HEAD   03  []                          04  []
  ROT    03  [(270.0, '31-03-2026verifiedforauditinternalauditcell', ...)]
         04  [(180.0, 'cancelledduplicateissued', ...)]
  SPLIT  03  [(270.0, ...)]              04  [(180.0, ...)]
  ```

  So the check flips to PASS on the `.docx` while the LibreOffice render gets worse. Under the
  project's own rule (`OWNERSHIP.md:222–243`, §4d, the owner's hard rule of 19 Dec: *"A change that
  makes any document worse on any check, on either renderer, is reverted in the run that made it.
  It is not frozen, not justified, not paid down later…"*) that is a trade, and the ratchet is
  right to refuse it.

---

## 3. Is there a variant that clears `35_rotation` on both documents and leaves `share@5` at HEAD?

**YES — one, and it is the split-anchor mechanism (attempt 3).** It is not in the tree at HEAD (it
was reverted); its bytes are the release asset `p2w-stampsplit-26dec`, which I measured:

| document | `share@5` HEAD | `share@5` split arm | rot anchors in `.docx` |
|---|---:|---:|---|
| 03_stamp_vertical_90deg | 22.64 | **22.64** (identical, same 64 far-in-box pixels) | 270.0° |
| 04_stamp_180deg_upside_down | 3.28 | **3.28** (identical, 0 far-in-box) | 180.0° |

It is ink-neutral *by construction*: the shape that carries `a:xfrm rot` has no drawn outline
(`a:prstGeom prst="rect"` + `a:noFill` + `<a:ln><a:noFill/></a:ln>`), and the existing `custGeom`
outline that LibreOffice does rotate stays on a second anchor with **no** `rot`. My HEAD-vs-split
comparison shows no ink difference at all (both 22.64 / 3.28; the far-in-box counts are identical),
and `docx_rot_anchors()` returns the angle the check requires.

Where it lives, with the code that has to change:

* `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java:8405` — `private static void stampBox(...)`,
  the single-anchor stamp emitter. The arm splits its output into two `wps:wsp` anchors at the same
  page position and extent.
* `DocxWriter.java:8536` — `boolean rotBox = STAMP_ROT && Math.abs(ux * uy) > 1e-3;` — the guard
  that excludes quarter and half turns from the existing `a:xfrm rot` path (its own comment at
  8539–8546 records that turning the box at 90/180 "moved it off its ink": 03 38/44→36/44,
  04 39/42→38/42). This is the line the rot-only arm widened, and the line a split-anchor variant
  would keep.
* `DocxWriter.java:8548–8573` — the `boxRot` assignment; `DocxWriter.java:8648` — the call into
  `anchorShape(...)` with the centre form `boxW/2f, boxH/2f` that keeps `posOffset` byte-identical.
* `DocxWriter.java:8843` — `anchorShape(...)`, and `DocxWriter.java:8881`
  `if (rotDeg == 0f && wPt < ctx.pageWidthPt) {` — the horizontal page clamp, which a non-zero
  `rotDeg` silently skips; 03 is clamped today, so any variant must widen this guard to accept
  exact multiples of 90 or it loses 03's clamp (the arm's second half of the change).
* `DocxWriter.java:503` — `STAMP_ROT = !"0".equals(System.getProperty("p2w.stampRot"))`.

**Why it is still not landable — a different hard ratchet.** `tools/p2w-bench/google_safe.py:404–417`
refuses any per-document construct count above the mark (`if v > b: bad.append(...)`, no tolerance)
against `tools/p2w-bench/GOOGLE-SAFE-MARK.json` `docs`:

```
03_stamp_vertical_90deg    mark w:drawing 22, wp:anchor 22   ->  split arm 23, 23
04_stamp_180deg_upside_down mark w:drawing 16, wp:anchor 16  ->  split arm 17, 17
```

(Counted here directly from the three `.docx` files; HEAD's build emits exactly 22 and 16, so the
mark is not stale and `--mark --reason` is not the escape hatch.)

**The other single-anchor family, and why it is dead:**

* put `rot` on the existing box (attempt 2) → raises `share@5` (§2), refused.
* put `rot` on the box and pre-turn the `custGeom` outline by `-lineAngle` (attempt 4) → 04 comes
  out exact at 3.28 but 03 reads 23.89 vs 22.64, because the un-turned frame (121.52 × 55.15 pt)
  does not fit the AABB extent (108.45 × 121.52 pt) and `pt()` clamps the path to
  `[0,cx]×[0,cy]` — `DocxWriter.java:5535–5542`:

  ```java
      private static void pt(StringBuilder g, Shape s, long cx, long cy, float x, float y) {
          long px = Math.round((x - s.xPt) * EMU_PER_PT);
          long py = Math.round((y - s.topPt) * EMU_PER_PT);
          if (px < 0) px = 0;
          if (py < 0) py = 0;
          if (px > cx) px = cx;
          if (py > cy) py = cy;
  ```

  (the "pre-turned outline" result is from `FINDINGS/26DEC-STAMP-ATTEMPT-3-…-26DEC-fixer.md:64–71`,
  which marks it "Dead end; do not rebuild it"; the extent arithmetic above is my own reading of
  the `.docx` and agrees with it).
* `wps:bodyPr vert="vert270"` → LibreOffice lays Latin as vertical CJK, 37/44 (recorded in
  `FINDINGS/26DEC-STAMP-ROT-ONLY-…-26DEC-fixer.md:23–24`).

**So the precise answer to Q3: yes, exactly one measured variant — the split anchor — leaves
`share@5` at its HEAD value and clears `35_rotation` on both documents. It is blocked, not by
`share@5`, but by the construct-count ratchet in `google_safe.py`. No variant is currently
landable; which ratchet to open (one extra `wps:wsp` anchor per quarter/half-turn stamp, or the
sub-noise debt move) is an owner's ruling, not a measurement question.**

---

## 4. Does the 6.8 noise floor in `benchmarks/gate.py` apply to the same quantity `regress.py --check` reads?

**Same quantity, different instrument, different baseline, different consequence.**

`benchmarks/gate.py:123–125`:

```python
# The measured noise floor of share@5px on documents whose .docx is byte-identical. See the comment at
# the comparison below for the measurement. Anything inside it is the instrument, not the engine.
NOISE_FLOOR = 6.8
```

`benchmarks/gate.py:128–172`, `ratchet()`:

```python
def ratchet():
    """Compare current RANKING.csv against the committed baseline."""
    cur = read_rank(RANK)
    base = {}
    try:
        with urllib.request.urlopen(RAW, timeout=30) as f:
            ...
        base = read_rank(tmp)
    ...
            delta = round(v - base[d], 2)
            # THE THRESHOLD WAS 0.5 AND THE INSTRUMENT'S OWN NOISE FLOOR IS AT LEAST 6.8.
            #   documents compared, HEAD vs patched   105 of 214
            #   byte-identical                         91
            #   of the 9 "regressions", byte-identical  9 of 9
            #   of all 67 movers, byte-identical       30 of 67
            ...
            if delta > NOISE_FLOOR:   reg.append(dict(document=d, was=base[d], now=v, delta=delta))
            elif delta < -NOISE_FLOOR: imp.append(dict(document=d, was=base[d], now=v, delta=delta))
            elif abs(delta) > 0.5: within_noise.append(dict(document=d, was=base[d], now=v, delta=delta))
```

* `RANK = "/scratch/output/RANKING.csv"` (gate.py:56), `RAW = "https://raw.githubusercontent.com/kavopdf/app/main/benchmarks/RANKING.csv"` (gate.py:68). It reads the **same `share5` column** (`read_rank`, gate.py:115–125, `float(r["share5"])`) — the quantity is identical to the one `regress.py --check` reads (`read_rank`, regress.py:179–191).
* But its "before" is the **remote main-branch table**, not the frozen `DEBT-SNAPSHOT.json` level and not `git show HEAD:…`. When the tree is clean these coincide; during a run they need not.
* And its consequence is a **verdict string in `STATE.json`**: `S["verdict"] = f"REGRESSION: {len(reg)} document(s) worse than baseline"` (gate.py:592), and `main()` ends `return 0` (gate.py:601). It does **not** refuse a commit. The commit gate is `regress.py --check` (and the `pre-commit` hook), whose thresholds are `c > pv + 1e-9` (regress.py:1562) and `c > before + 1e-9` (regress.py:769) with no tolerance at all.
* Critically, the 6.8 constant is explicitly a floor for **documents whose `.docx` is byte-identical** — the comment says so, and the measurement behind it (30 Nov: 30 of 67 movers had byte-identical `word/document.xml`) is a study of files the engine did not touch. It is a dead-band for *"nothing changed, yet the number moved"*, not a licence for a real change to move a document by less than 6.8.

For the two stamp documents the arm's deltas are +3.21 (03) and +3.66 (04) — both **below** 6.8, so
`gate.py`'s `ratchet()` would have filed them under `within_noise` and called the corpus
"OK: no regressions against baseline", while `regress.py --check` refuses them. The fixer's ledger
sentence "both within the 6.8 noise floor, both a rise" quotes the instrument that did **not**
refuse. That is the origin of the "noise-floor-free ratchet" framing — but the framing does not
make the rise a false positive, because the 6.8 band is not about this case (the bytes changed)
and the rise is real and reproducible (§2).

---

## What I could not determine

* **The Google render's ink after the arm.** `share@5` in `RANKING.csv` is LibreOffice-only
  (`renderer lo-7.4.7.2-…`); no committed Google ink score exists for these two documents, so
  whether the arm's Google render is visually closer or farther cannot be stated from the repo.
  (Its Google *check* count was measured: 36→37/44 and 36→37/42, 0 lost — from
  `FINDINGS/26DEC-STAMP-ROT-ONLY-…-26DEC-fixer.md`.)
* **Whether `35_rotation` flips to PASS in the full check harness** for the arm/split `.docx` — I
  ran `docx_rot_anchors()` (the helper the check uses) on the three files and it returns the
  required angles, but I did not run `verify_google.py` end to end (it needs a render of each
  document and the full source-run extraction). The fixer's finding reports 35_rotation cleared in
  both renderers for both arms.
* **Whether any variant outside the ones already built would pass all ratchets at once** — that is
  a build-and-measure question, not a read-only one.

## Method / artefacts (all under `/scratch/work`, nothing written to the repo)

* clone: `/scratch/work/CS` at `0580f1b4ad6ee07b94ec39a878a95b54198320e5`.
* source PDFs: `gh release download corpus-v1 -p p2w-batch-1.zip` → `03_stamp_vertical_90deg.pdf`,
  `04_stamp_180deg_upside_down.pdf`.
* `.docx` variants: releases `p2w-stamp-revert-26dec` (HEAD bytes), `p2w-stamp-rot-26dec`
  (attempt 2), `p2w-stampsplit-26dec` (attempt 3); HEAD also cross-checked against the committed
  `tools/engine-verify/--help/03_stamp_vertical_90deg.docx` and `…04…docx` (identical scores).
* render: `soffice --headless --convert-to pdf` (LibreOffice 7.4.7.2), one document at a time.
* score: `benchmarks/p2w.py` imported and its `position()` / `_pix()` / `pad()` / `edt()` called
  directly with `INK=68`, `DPI=150`.

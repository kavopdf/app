# 334_patent_document — the squeeze + shave chain, independently re-measured

**Verdict on the reading, in one line.** The chain is right in every number it states **except three**:
the source pitch the code actually uses is **282.72 pt**, not 283.85 pt (283.85 is the bbox-*top*
pitch; the writer solves on the *baseline* pitch); the squeeze costs **161 tw = 8.05 pt**, not 7.55 pt
(7.55 pt = 151 tw is the box term `lineTw − boxTw`, which cancels against the box Google lays and is
not a loss); and the final shortfall is **27.31 pt against 282.72**, of which the measured dy carries
**+1.38 pt** of page drift — not 28.4 pt against 283.85. Every twip of the intermediate chain
(5644 → 5483 → 5332 → 4938) reproduces to the twip from a fresh build of the tree, and the shave-only
case was measured directly. **The answer to the question asked is NO: neither the shave alone nor the
squeeze alone clears 334, and removing both is not a narrower construct — it is the page-sum model.**

---

## 0. What was run, and on what

All numbers below are **measured on this pod**, not read from a finding.

```
git clone --depth 1 https://github.com/kavopdf/app /scratch/work/CS
cd /scratch/work/CS
bash tools/p2w-bench/jdk-fetch.sh
bash tools/p2w-bench/build-engine.sh          # "engine built - ConvertAll ready (8s)"
bash tools/p2w-bench/corpus-fetch.sh          # "corpus: 244 PDFs, 244 scored, 0 missing"
python3 tools/p2w-bench/corpus-convert.py --ensure -j 6 -q
                                              # "244 converted in 2.0 min (6 workers)
                                              #  - cached for engine 0bb317f05f7da4c8"
```

* Tree: `git rev-parse HEAD` = `057075677da0878fdd680f41c5e3fa539759424d`.
* Engine fingerprint of the built corpus: **`0bb317f05f7da4c8`** — the hash in the brief.
* **Read-only respected.** `git status --porcelain` shows exactly one entry,
  ` M tools/p2w-bench/TRACE.md`, which is the pipeline's own append-only log that `build-engine.sh`
  writes to when it runs. **No `.java` file, no engine source, was touched.** Nothing committed,
  nothing pushed.
* The build of 334 is **byte-identical to the document the stored Google verdict measured**:
  `sha256(word/document.xml)` = `e606dc5176ea…` = the `docxml` field of
  `benchmarks/gverify/334_patent_document.json`. So the stored dy of −25.93 pt is the verdict for
  exactly the bytes this tree emits today (the verdict's `engine` field says `dc5072e4a11656a6`,
  27 Dec; the bytes are the same bytes).

Instruments used, exactly as the brief names them:

```
java -cp "out:libs/aar/classes.jar:libs/aar/assets:libs/bcprov.jar:libs/bcpkix.jar:libs/bcutil.jar" \
     -Dp2w.debugFlow=1 -Dp2w.traceLines=/scratch/work/w334/tr.txt \
     ConvertOne /scratch/work/p2w/corpus/334_patent_document.pdf /scratch/work/w334
```

Reproduces the brief's output line for line:

```
AUTOSCOPE box=0 cellGrow=0 total=0
AUTOPAGE exact=15647 google=20584 extra=4937 budget=16836 auto=17268
SHAVE over=394 left=0 writtenTw=16436
FLOW page=1 flowTw=15209 budgetTw=16836 overTw=-1627 needTw=15647 writtenTw=16436 overheadTw=0 f=0.97146136
AUTOPAGE-FINAL spacing=15841
```

---

## 1. The verified arithmetic

All line numbers are HEAD `0570756`, file
`app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`.

### 1.1 The source geometry (measured off the PDF, not quoted)

`pymupdf` on `/scratch/work/p2w/corpus/334_patent_document.pdf`, page 1
(`rect.height = 841.8898`):

| line | span `origin` (baseline) | `bbox` top | size | font |
|---|---|---|---|---|
| `5. A system comprising a memory and a pr…` | **y = 499.174957** | 492.716949 | 8.5 | DejaVuSerif |
| `Dated this 18th day of March 2024.  Appl…` | **y = 781.889771** | 776.571411 | 7.0 | DejaVuSans |

* **baseline pitch = 781.889771 − 499.174957 = 282.714813 pt** ← the pitch the code uses.
* bbox-top pitch = 776.571411 − 492.716949 = **283.854462 pt** ← the brief's 283.85.
* The 1.1396 pt difference is exactly `0.7598 em` of each line's own size
  ((499.175−492.717)/8.5 = 0.7598; (781.890−776.571)/7.0 = 0.7598). Both are legitimate "pitches";
  the writer's is the baseline one, because it stores baselines.

### 1.2 `beforeTw` — the pitch branch of `flowFromBox()`

```
8034  } else if (pitch > 0f) {
8039      float extra = pitch - (1f - LINE_BASE) * ctx.lastLinePt - LINE_BASE * linePt;
8054      beforeTw = (int) Math.round(extra * TWIPS_PER_PT);
```

* `pitch` is `b.y − ctx.lastBaseline` (set at `:7867` `recordBaseline`, `ctx.lastBaseline = … : y`
  at `:7882–7884`), i.e. 781.8898 − 499.1750 = **282.714813**.
* `linePt = hairlinePt(7) = min(0.069 × 7, 0.6485) = 0.483` (`:7542`); `lastLinePt = hairlinePt(8.5) = 0.5865`.
* `LINE_BASE = 0.8` (`:1051`).

```
extra = 282.714813 − 0.2 × 0.5865 − 0.8 × 0.483 = 282.211113 pt
      × 20 = 5644.22 →  beforeTw = 5644 tw
```

**Confirmed by the trace**: pass 1 line 28 of `tr.txt` reads
`… y=781.89  before=5644  line=10 …` and `line=10 = round(0.483 × 20)`.

> **Wrong in the brief (step 1).** `283.85 − 0.2·lastLinePt − 0.8·linePt` = **5667 tw**, not 5644.
> The right operand is 282.72. The answer 5644 is right; the input that produces it is not 283.85.
> Settling line: `DocxWriter.java:8039` with `pitch` from `:7867`/`:7882–7884`.

### 1.3 The squeeze — `twScale` in `fitPage`

```
2453  private static int twScale(int tw, float squeeze) {
2454      return squeeze == 1f ? tw : (int) Math.max(0L, Math.round(tw * squeeze));
8108  int[] fit = fitPage(ctx, twScale(beforeTw, ctx.squeeze), twScale(lineTw, ctx.squeeze), b.size);
8126  beforeTw = fit[0];
```

`f` is set by the squeeze ladder at `:4043` (`f = min(1, max(SQUEEZE_FLOOR, budget/needTw))`,
`SQUEEZE_FLOOR = 0.85` at `:1219`) and iterated at `:4086`
(`next = min(1, f * budget / w)`). `ctx.squeeze = f` at `:4056`; `usedF` recorded at `:4082`.
The ladder converged in 5 passes on this page (trace: `before = 5644, 5644, 5503, 5486, 5483`), and
`f = 0.97146136` is the value the `FLOW` line prints.

```
twScale(5644, 0.97146136) = round(5482.928) = 5483 tw
loss = 5644 − 5483 = 161 tw = 8.05 pt
```

**Confirmed by the trace**: winning pass line 140 `… before=5483 …`. ✔ the brief's "5483" is right.

> **Wrong in the brief (step 5).** The brief calls the squeeze **7.55 pt**. 7.55 pt is 151 tw —
> that is `lineTw − boxTw = 10 − 161`, the box term, not the squeeze. The squeeze is 161 tw = 8.05 pt.

### 1.4 What `spacing()` writes in `auto` mode

```
926   long b = (long) beforeTw + lineTw - boxTw;      // boxTw = round(AUTO_LINE_EM*size*20) at :826
1004  return "<w:spacing … w:before=\""
1005          + b + "\" w:after=\"0\" w:line=\"" + lineOut + "\" w:lineRule=\"auto\"/>";
```

`AUTO_LINE_EM = 1.15` (`:322`), so `boxTw = round(1.15 × 7 × 20) = round(161.0) = 161` (`:826`);
`lineTw = 10`; `lineOut = 240` (`:953`).

```
before' = 5483 + 10 − 161 = 5332 tw
```

**Measured, twice over:** the emitted `word/document.xml` has 28 top-level `<w:p>`, 0 `<w:tbl>`,
0 `<w:txbxContent>`, and every one carries `w:line="240" w:lineRule="auto"`. Reconstructing all 28
gaps from the trace at `f = 1` gives Σ`w:before` = 10548, and 10548 + 28×240 = **17268**, which is
exactly the `auto=17268` the `AUTOPAGE` line prints — the model is closed to the twip.

And the value is directly observable: rebuild with **`-Dp2w.noshave=1`** and the last paragraph is
emitted as `w:before="5332"` (all other 27 paragraphs and every other byte identical; the two
`document.xml` differ in exactly that one integer, verified with a diff).

### 1.5 The shave — `shaveToFit()`

```
1667  private static int shaveToFit(StringBuilder xml, int excessTw) {
1670      while (excessTw > 0) { … scan for BEFORE ("w:before=\"", :1349) at depth 0 of
                              <w:tbl> / <w:txbxContent> … take from the LARGEST value …
1695      int take = Math.min(excessTw, bestVal);
```

Call site and dose:

```
4193  int over = writtenTw - (pageBudgetTw - fitReserveTw);
4194  int left = shaveToFit(pg, over);
```

`fitReserveTw = 400` (`p2w.autoreserve`, `:4128`), `pageBudgetTw = 16836` (`:3271` with
`PAGE_ROUNDING_TW = 2` at `:1249`; `round(841.9×20) − 2`). The ladder's best pass wrote `16830` tw, so
`over = 16830 − (16836 − 400) = 394` — **the `SHAVE over=394` the brief quotes.**

The largest top-level `w:before` at that moment is this paragraph's 5332 (next largest is 1202,
paragraph 14), and `394 < 5332`, so the whole 394 lands on this one gap:

```
5332 − 394 = 4938 tw        ← the emitted w:before
```

**Measured three ways:** the emitted `w:before="4938"`; the `noshave` build's `5332`;
`5332 − 4938 = 394 = over`. ✔ the brief's "leaving 4938" is right.
`foldTopGapIntoMargin` (`:4595`, runs after the `FLOW` print) then moves 595 tw of the *first*
paragraph's gap into `w:pgMar w:top="595"`, leaving `AUTOPAGE-FINAL spacing=15841`
(= 9121 + 6720, verified by summing the emitted bytes).

### 1.6 What Google lays, and the dy

Google ignores `w:line` under `lineRule="auto"` and lays its own box for the substituted face:
`r_g = 1.215 em` for DejaVuSans (`boxExactExactEm` at `:586`; the same table is quoted at `:569` and
`:755` as measured on a Google render, attempt 50, 29 Dec). So

```
advance = w:before + r_g × size = 4938/20 + 1.215 × 7 = 246.9 + 8.505 = 255.405 pt
```

Against the page's own pitch:

```
282.714813 − 255.405 = 27.3098 pt short
measured dy = −25.93 pt  →  residual +1.3798 pt
```

The residual is the drift of the flow *above* this run (the verdict's `med_dy` is +1.2 pt, its
other out-run `FIG. 1` is +2.63 pt). It is not decomposed further here — I did not measure it
separately, and I say so rather than apportioning it.

> **Wrong in the brief (last step).** "28.4 pt short against the source's 283.85" — the reference is
> 282.7148 (baseline pitch), giving 27.31, and the measured −25.93 differs from that by the +1.38 pt
> of page drift. Also `1.2153 em` does not appear anywhere in the tree; the constant is `1.215f`
> (`DocxWriter.java:586`). On a 7 pt run the difference is 0.002 pt — immaterial, but it is not the
> number in the code.

### 1.7 The chain, closed

| step | value | where it is settled | measured by |
|---|---|---|---|
| source baseline pitch | 282.714813 pt | `:8039` with `pitch` from `:7867`/`:7882–7884` | pymupdf on the PDF |
| `beforeTw` | 5644 tw | `:8039`, `:8054` | trace pass 1 `before=5644` |
| squeeze `f` | 0.97146136 | `:4043`, `:4056`, `:4086` | `FLOW … f=0.97146136` |
| after squeeze | 5483 tw (loss 161 = 8.05 pt) | `:2453`, `:8108` | trace pass 5 `before=5483` |
| `w:before` written | 5332 tw | `:926`, `:1004` | `-Dp2w.noshave=1` → `w:before="5332"` |
| after shave | 4938 tw (loss 394 = 19.70 pt) | `:1667`, `:4184` | emitted `w:before="4938"`, `SHAVE over=394` |
| Google advance | 255.405 pt | `:586` (1.215 em) | stored Google verdict |
| shortfall vs pitch | 27.3098 pt | — | arithmetic |
| measured dy | −25.93 pt | — | `benchmarks/gverify/334_patent_document.json` |

Total removed from the solve: **555 tw = 27.75 pt** (161 squeeze + 394 shave). The 151-tw box term is
not part of it. ✔ the brief's "the squeeze plus the shave ARE the whole displacement" is **right in
substance** (555 tw of the 706 tw by which 5644 became 4938; the other 151 tw is the construct's own
box, which Google hands back).

---

## 2. The tolerance

`tools/p2w-bench/verify_google.py`:

```
6507  def _tol(size):
6508      return min(max(0.35 * size, 1.5), 4.5)
6546  worst_here = max(abs(d) / _tol(sz) for d, sz in ds)
6547  _budget = max(2, -(-len(ds) * 5 // 100))
6548  _fails = (n_out > _budget or n_out == len(ds) or worst_here > TAIL_FACTOR)   # TAIL_FACTOR = 2.0
6555  "worst_over_tolerance": round(worst_here, 2)
```

* **tolerance for this run = `clamp(0.35 × 7.0, 1.5, 4.5)` = 2.45 pt.**
* `worst_over_tolerance` is a **ratio**, not a pt figure: 25.93 / 2.45 = **10.58** ✔.
  So the brief's "tolerance ~2.45 pt" is right, but read it from the *size*, not from dividing the
  two stored numbers — 25.93 − 10.58 is not a tolerance, and 10.58 is not in points.
* Page 1: `runs_matched 32`, `n_out 2`, `budget 2` (= `max(2, ceil(32×0.05))`), `every_run_out false`.

**Would −6.2 pt pass? NO.** 6.2 / 2.45 = **2.53** > `TAIL_FACTOR` 2.0 → the tail clause fails the
page even though `n_out` would still be 2 ≤ budget 2.

**Would −0.7 pt pass? YES.** 0.7 ≤ 2.45 so it is no longer an out-run; `n_out` falls to 1 (`FIG. 1`,
+2.63) ≤ budget 2, `every_run_out` false, and `worst_here = 2.63/2.45 = 1.07` ≤ 2.0 → 18_displacement
PASS, 42/42.

---

## 3. Does removing the shave / the squeeze / both clear 334?

### 3.1 Shave alone — **measured**, and it does **not** clear 334

Built with `-Dp2w.noshave=1` (`:4188` gates the shave, `:4171` the autoscope pay). The result differs
from the baseline `document.xml` in exactly one integer: `w:before="4938"` → `"5332"`. Everything
above the paragraph is byte-identical, so the run's Google position moves by exactly
`(5332 − 4938)/20 = +19.70 pt` and by nothing else.

```
predicted dy = −25.93 + 19.70 = −6.23 pt
```

Independently: 5332/20 + 8.505 = 275.105 pt advance, 282.7148 − 275.105 = 7.610 pt short,
+1.380 drift = −6.23 pt. Both routes agree.

**−6.23 pt against a 2.45 pt tolerance is 2.54× over → FAILS.** Removing the shave leaves the squeeze
(161 tw = 8.05 pt) in place and that alone is 3.3× the tolerance.

### 3.2 Squeeze alone — **does not clear 334**, and makes it worse

`f` is not a free switch (there is no `p2w.nosqueeze`); the arithmetic below is taken from measured
trace values, not estimated. With the squeeze pinned at 1:

* the solve is untouched: `beforeTw = 5644` (trace pass 1),
* `w:before` would be `5644 + 10 − 161 = 5493`,
* the page's own ledger at f = 1 reads **17268** (measured: reconstruction of the trace's 28 gaps at
  f = 1 = 10548 + 28×240 = 17268 = the printed `AUTOPAGE auto=17268`),
* the shave excess becomes `17268 − 16436 = 832`, and 5493 is still the largest top-level
  `w:before`, so all 832 lands on this same gap: `5493 − 832 = 4661`,
* advance = 4661/20 + 8.505 = 241.555 → 41.160 pt short → **dy ≈ −39.8 pt**. Worse than today.

### 3.3 Both — clears the run by arithmetic, but it **is** the page-sum model

No squeeze and no shave: `w:before = 5493`, advance = 5493/20 + 8.505 = **283.155 pt** against a
282.7148 pt pitch — **0.44 pt long**, so the run lands ~+0.4 pt (plus page drift) instead of
−25.93. Inside 2.45 pt on this run.

**But** the page's own ledger then reads **17268 tw against a 16836 tw budget — 432 tw = 21.60 pt
over the sheet.** That is the page-sum model objecting: "removing both" is not a narrower construct,
it is deleting the payment while leaving the debt. It is also exactly the change the repo already
measured at corpus scale and reverted (the ledger correction of attempt 74, recorded in
`tools/p2w-bench/FINDINGS/334 dated-gap mechanism-31DEC-agent.md`: 35 of 244 documents moved, 3 new
page-count refusals, 0 documents became clean). I did not re-run that corpus experiment.

### 3.4 So: is there a narrower construct?

**No — not by editing the shave or the squeeze.** Both are load-bearing: 555 tw of the 706 tw gap
loss is them, and the smallest of the two (8.05 pt) is already 3.3× the tolerance.

The only construct in the tree that would reach the number without touching the budget is the
**box-exact line box** (`spacing()`'s construct, `boxExactExactEm` `:572`, `r_g = 1.215` for
DejaVuSans), which stops the writer's own ledger over-reading `w:line="240"` as 240 tw per line —
the 4937-tw (246.85 pt) phantom that is the actual cause of both the squeeze and the shave
(`AUTOPAGE exact=15647 google=20584 extra=4937`). **It does not reach 334 on this tree, measured:**
converting 334 with `-Dp2w.boxExact=0` produces a **byte-identical** `document.xml`
(`sha256 002689c79fe0…7077`, same with the arm on and off) — the arm writes nothing here. The two
gates that stop it are visible in the code: the auto-branch box-exact arm has a hard size floor,
`boxExactAutoEm` `:525` `if (!boxExactArm() || size < 9.5f …) return 0f;` and this paragraph is
**7 pt**; and its face table (`:536`–`:545`) carries DejaVuSerif and (widened scope only) Courier
New, **not DejaVuSans**. The 31 Dec finding's P0 prediction (that the current tree would emit
`lineRule="exact"` for this paragraph) is therefore **falsified by measurement**.

---

## 4. The population a shave scope would touch

**Command that produced the count** (after the four setup commands in §0, on the 244-document corpus
cached for engine `0bb317f05f7da4c8`):

```
python3 /scratch/work/an/shave_scope.py
```

which reads every `word/document.xml` in `/scratch/work/p2w/out`, replicates `shaveToFit`'s own scan
(`w:before="` at depth 0 of `<w:tbl>` / `<w:txbxContent>`, `:1667`), and asks whether the maximum
equals the last top-level occurrence.

**Answer: 34 of 244 documents** have the largest top-level `w:before` on the last top-level
paragraph (unique argmax = last). **37 of 244** if ties are allowed — the 3 extra are
`331_pid_diagram`, `400_comic_page_speech_bubbles`, `77_arabic_rtl_document`, where the same maximum
also occurs earlier. Independently confirmed with an ElementTree parse of the same 244 files: in all
34 (+3) the last top-level `<w:p>` carries the document's maximum `w:before`; and in **all 244**
documents the last top-level `<w:p>` has a `w:before` (0 exceptions).

Two stricter, more relevant populations, also measured:

| population | count | command |
|---|---|---|
| documents whose **last top-level `w:p`** carries the document's max `w:before` | **34** (37 with ties) | `python3 /scratch/work/an/shave_scope.py` |
| documents with ≥1 **page** whose max top-level `w:before` is that page's last paragraph | **42** (46 of 603 pages) | `python3 /scratch/work/an/perpage.py` (pages split on `<w:br w:type="page"/>`) |
| documents where `shaveToFit` **actually fires** | **29 of 244** (71 events) | `python3 /scratch/work/an/dflow.py` — `ConvertOne -Dp2w.debugFlow=1` over all 244, counting `SHAVE over=` lines |
| … **and** the max `w:before` is the last paragraph's | **3**: `334_patent_document` (394 tw), `balance-sheet-and-profit-loss` (86 tw), `gst-invoice-multipage-item-table` (643 tw) | intersection of the two above |

So a shave scope written as "never take from the last top-level paragraph's gap" changes the bytes of
**3 documents**, and 334's own share of it is the 394 tw that leaves it at −6.23 pt — still 2.54× out.
The other two are also 18_displacement failures (`balance-sheet-and-profit-loss` 46/47, worst_dy
40.0; `gst-invoice-multipage-item-table` 44/47, worst_dy 119.1), and their shaves (4.3 pt and 32.2 pt)
are an order of magnitude smaller than their displacements, so the same scope cannot clear them
either.

---

## 5. Confidence, and what was not measured

* **Measured on this pod:** the corpus conversion (244/244), 334's `document.xml` (and its identity
  with the stored verdict's `docxml`), the trace of all 5 squeeze passes, the `noshave` and
  `boxExact=0` builds, the 244-document scans, the source PDF's baselines and page height.
* **Read from the tree, not measured:** that Google lays `w:before + 1.215 em × size` for a
  `lineRule="auto"` paragraph (a constant measured on a Google render, attempt 50, 29 Dec, quoted at
  `:569`). The +1.38 pt drift is taken as the residual, not decomposed.
* **Not measured:** no Google render was made in this run, so the dy figures in §3 are arithmetic on
  the stored measured −25.93 pt (for §3.1 the prediction is exact, since the two documents differ in
  exactly one integer and nothing above the paragraph moves; for §3.2 and §3.3 the drift term could
  change, so those are arithmetic only). The corpus-scale result of removing the squeeze and the
  shave together is quoted from the 30 Dec finding, not re-run.
* `p2w.debugFlow` prints the shave without a page number, so the 29/71 figures are per document and
  per event, not attributed to pages.

# The spacer fold: is there a DOSE or a narrower SCOPE that keeps 29 clean without raising n_out on the three losers?

**Answer in one line:** no **dose** works — the shift 29 needs (≥ 3.005 pt) is larger than the
headroom of all three losers (1.62, 0.23 and 0.55 pt), so any partial fold that clears 29 pushes
at least one loser out. A **scope** does work, but only if it is a threshold on the spacer's own
declaration: fold only spacers whose `w:before + w:line` exceeds **301 twips**. 29's spacer is 317
twips and is folded; the three losers' spacers are 301, 247 and 166/168 twips and are left
byte-identical to HEAD, so their renders and their n_out cannot move.

---

## 0. How the numbers here were taken

The arm's Google records (`/scratch/work/att91_store/`) were **not present** in this sandbox — the
directory does not exist and nothing matching `att91` exists anywhere on the filesystem. So the
before/after states were re-measured from scratch, in Google, rather than read off a store:

| state | bytes | source |
|---|---|---|
| **before (HEAD)** | `word/document.xml` sha256 identical to the `docxml` in `benchmarks/gverify/<name>.json` at HEAD for all four documents | release `p2w-exactbranch2-29dec` |
| **after (fold)** | the att91 arm's own assets | release `p2w-att91-spacerfold-hairline-31dec` |

Eight documents were uploaded to Drive, converted to a Google Doc, exported to PDF and scored with
`verify_google.py` (an instrumented *copy* in `/scratch/work`, with every matched run's dy dumped —
the repo copy was not touched). The four HEAD renders reproduce the stored HEAD records exactly:

| document | stored HEAD n_out | re-measured HEAD n_out | stored HEAD verdict | re-measured HEAD verdict |
|---|---:|---:|---|---|
| 29_dot_leaders_txtpos | 12 | 12 | 41/42, fails 18_displacement | 41/42, fails 18_displacement |
| eq-fraction-03 | 74 | 74 | 34/42 | 34/42 (same 8 checks) |
| form16-part-b | 98 | 98 | 44/47 | 44/47 (same 3 checks) |
| table-with-no-header-row | 196 | 196 | 46/47 | 46/47 |

and the fold renders reproduce the arm's reported moves: 29 → **passes 42/42**; eq-fraction-03
74 → 75; form16-part-b 98 → 99 (page 2 only, 56 → 57); table-with-no-header-row 196 → 200.

The only `word/document.xml` difference between the two builds, for each of the four, is the one
spacer paragraph (`before`/`line`); every other part of the package is byte-identical.

### 0.1 Two corrections to the premise, both measured

**(a) The fold's shift is not 7.08 / 6.71 / 7.45 / 5.51 pt.** Those figures are
`1.49 × (line_HEAD − 1) / 20`, i.e. the saving you get if `w:before` did not change. The fold
*does* raise `w:before` (221 → 316 on 29), and the measured block shift in the Google renders is
roughly half that:

| document | spacer (HEAD → fold) | shift assumed in the brief | **measured shift** |
|---|---|---|---:|
| 29_dot_leaders_txtpos | 221/96 → 316/1 | 7.08 pt | **3.49 pt** |
| eq-fraction-03 | 210/91 → 300/1 | 6.71 pt | **3.17 pt** |
| form16-part-b | 116/50 → 165/1, 117/51 → 167/1 | 7.45 pt | **0.53 pt (p1) / 0.59 pt (p2)** |
| table-with-no-header-row | 172/75 → 246/1 | 5.51 pt | **2.14 pt** |

(The simple additive charge law `before 1:1 + 1.49 × exact line` predicts 2.33 pt for 29, so the
measured 3.49 pt is 1.16 pt more than that law allows. The per-twip charge on these spacers is
therefore not fully explained by the 303 probe — see §4.)

**(b) 29's "n_out 12 → 0" is not 0 out-of-tolerance runs.** The stored `n_out` is the sum of
`n_out` over **failing pages only** (`page_report`), so a page that stops failing reports 0
whatever its runs do. In the fold render 29 still has **2** runs past tolerance — `Total` and
`1,047.38` at dy +5.78 against a 3.85 pt tolerance — and it passes because n_out 2 ≤ the page's
budget of 3 and worst/tolerance 1.50 ≤ the tail factor 2.0. That is what makes the threshold in
§3 land where it does.

---

## 1. The out_run deltas for the three losers

Runs are paired between the two renders the way `18_displacement` pairs them (same page, text and
size), so a "crossing" is a run that was inside its tolerance at HEAD and is outside it after the
fold. Tolerance is `clamp(0.35 × size, 1.5, 4.5)` pt.

### eq-fraction-03 — n_out 74 → 75 (+1), 129 runs, page 1, budget 7

| run | size | tol | dy at HEAD | dy folded | over by | shift |
|---|---:|---:|---:|---:|---:|---:|
| `a` (roy 206.50) | 10.9 | 3.81 | −2.19 | −5.35 | **1.53 pt** | 3.17 |

One crossing, no run came back. The run was 1.62 pt from its tolerance and the fold moved it
3.17 pt further from the source.

### form16-part-b — n_out 98 → 99 (+1), page 2 goes 56 → 57, page 1 unchanged (42)

| run | page | size | tol | dy at HEAD | dy folded | over by | shift |
|---|---:|---:|---:|---:|---:|---:|---:|
| `0.00` (roy −158.83) | 2 | 7.2 | 2.52 | −2.29 | −2.88 | **0.36 pt** | 0.59 |

One crossing, no run came back. Page 1's 38 folded runs shift 0.53 pt and no page-1 run crosses.

### table-with-no-header-row — n_out 196 → 200 (+4), 215 runs, page 1, budget 11

| run | size | tol | dy at HEAD | dy folded | over by | shift |
|---|---:|---:|---:|---:|---:|---:|
| `Diesel` (roy −11.03) | 7.4 | 2.59 | −2.04 | −4.18 | **1.59 pt** | 2.14 |
| `196` (roy −11.03) | 7.4 | 2.59 | −2.04 | −4.18 | **1.59 pt** | 2.14 |
| `1,840` (roy −11.03) | 7.4 | 2.59 | −2.04 | −4.18 | **1.59 pt** | 2.14 |
| `Diesel` (roy 7.37) | 7.4 | 2.59 | −1.29 | −3.43 | **0.84 pt** | 2.14 |
| `148` (roy 25.77) | 7.4 | 2.59 | −0.79 | −2.93 | **0.34 pt** | 2.14 |
| `1,240` (roy 25.77) | 7.4 | 2.59 | −0.79 | −2.93 | **0.34 pt** | 2.14 |
| `Diesel` (roy 25.77) | 7.4 | 2.59 | −0.79 | −2.93 | **0.34 pt** | 2.14 |

Seven crossed out and three came back in (`Diesel`/`312`/`2,640` at roy 136.17: 3.21 → 1.07), net
+4. Caveat: this document's HEAD render is badly displaced (dy up to 371.7 pt), so the check's
own nearest-distance assignment re-pairs its duplicate `Diesel`/number labels differently in the
two renders — a handful of runs show absurd "shifts" (363.99, −302.51, 21.29 pt). The seven runs
above are the ones on the modal 2.14 pt shift, i.e. the ones whose attribution is trustworthy.

**Common shape of all three losers:** every crossing run had a **negative** dy at HEAD (the render
already drew it slightly *above* the source). The fold moves the block below the spacer further
up, so it is exactly these runs that are at risk — never the positive-dy ones, which the fold
brings back in.

---

## 2. The minimum shift each loser needs (equivalently: the shift it can absorb)

A run with dy at HEAD of `d < 0` and tolerance `t` crosses when the shift `S > t − |d|`. So the
headroom is `t − |d|`:

| document | tightest run | headroom = largest shift it tolerates |
|---|---|---:|
| eq-fraction-03 | `a`, size 10.9, dy −2.19, tol 3.81 | **1.62 pt** |
| form16-part-b | `0.00` (p2), size 7.2, dy −2.29, tol 2.52 | **0.23 pt** |
| table-with-no-header-row | `Diesel`/`196`/`1,840`, size 7.4, dy −2.04, tol 2.59 | **0.55 pt** |

(Second-tightest: form16-part-b `0.00` at 0.73 pt; table-with-no-header-row `Diesel` at 1.30 pt.)

For 29 the requirement runs the other way — a page fails until enough of its out runs are pulled
back. Sweeping `S` over its 52 runs (12 move, 40 are above the spacer and do not move):

| S | n_out | worst/tolerance | verdict |
|---:|---:|---:|---|
| 0.00 | 12 | 2.41 | FAIL |
| 1.99 | 4 | 1.89 | FAIL |
| 3.00 | 4 | 1.63 | FAIL |
| **3.005** | **3** | **1.62** | **PASS** (budget 3) |
| 3.49 (what the fold delivers) | 2 | 1.50 | PASS |

**29 needs S ≥ 3.005 pt.** The fold gives it 3.49 pt, i.e. it clears with 0.49 pt to spare — it is
a near miss on the budget (3 out runs against a budget of 3 at the threshold), not a comfortable
clear.

---

## 3. Dose or scope?

### 3.1 No dose works

The admissible shift intervals are disjoint:

- 29 must have **S ≥ 3.005 pt**
- eq-fraction-03 must have **S < 1.62 pt**
- form16-part-b must have **S < 0.23 pt**
- table-with-no-header-row must have **S < 0.55 pt**

A dose is a rule, and it acts on each document's own spacer, so the right test is whether any rule
maps the four spacers into their admissible intervals. The natural family — fold a **fraction f**
of the overcharge (e.g. write `line = line_HEAD − k`, or fold only the 0.49× above some floor),
which scales each document's shift by f of what the full fold gives it — fails on all three losers
simultaneously:

| document | full-fold shift | f needed | f allowed |
|---|---:|---:|---:|
| 29 | 3.49 | f ≥ 3.005/3.49 = **0.861** | — |
| eq-fraction-03 | 3.17 | — | f < 1.62/3.17 = **0.511** |
| form16-part-b | 0.59 (p2) | — | f < 0.23/0.59 = **0.390** |
| table-with-no-header-row | 2.14 | — | f < 0.55/2.14 = **0.257** |

f ≥ 0.861 and f < 0.257 cannot both hold. The same contradiction kills the "fold only the
overcharge above a size threshold" dose expressed as a floor on the line declaration
(`line = max(T, line_HEAD − k)`): 29's line is 96 tw and it needs the fold to remove ≥ 82 tw of it
(T ≤ 14), while eq-fraction-03's line is 91 tw and it must lose ≤ 46 tw (T ≥ 45). The two
requirements cross.

Note this is *not* an artefact of the fold's magnitude being small: it is a coincidence of the
three losers' dy at HEAD already sitting near tolerance (0.23–1.62 pt of headroom) while 29 needs
three full points of shift to fall under its budget.

### 3.2 A scope does work — a threshold on the spacer's own declaration

The four folded spacers are, in twips of `w:before + w:line`:

| document | spacer declaration (tw) | folds? | result |
|---|---:|---|---|
| 29_dot_leaders_txtpos | **317** | yes | clean (measured, 42/42) |
| eq-fraction-03 | **301** | no | bytes identical to HEAD → n_out unchanged (74) |
| table-with-no-header-row | **247** | no | bytes identical to HEAD → n_out unchanged (196) |
| form16-part-b | **166, 168** | no | bytes identical to HEAD → n_out unchanged (98) |

So the rule **"fold the spacer only when `before + line > 301` twips (i.e. ≥ 302)"** selects 29 and
excludes all three losers. For the excluded three the emitter writes exactly HEAD's
`before = round(0.70 × (spacerTw − 1))`, `line = spacerTw − before`, so their `word/document.xml`
is byte-identical to HEAD's — proven here by diffing the two releases, not inferred — and a
byte-identical document cannot change n_out.

Reach of that scope, measured across the 30 assets of the arm (spacer declarations read out of the
folded .docx):

- **10 of the 30** documents have at least one folded spacer > 301 twips
  (25_signature_block_underscores 1253, text-held-twice-shadow-text 419, 72_bank_statement 366,
  77_arabic_rtl 355, 40_devanagari_shaping 335, 73_marksheet 334, 76_devanagari_table 331,
  29_dot_leaders 317, landscape-page-inside-portrait 310, 362_price_list_dense 304);
- **9 of the 30** have *every* folded spacer > 301 (25_signature_block also carries a 118-tw
  spacer, which the threshold would leave at HEAD);
- the other 20 documents, including eq-display-02 (297), balance-sheet-two-columns (252),
  two-tables-stacked-with-no-gap (247) and form16-part-b (166/168), would not be touched at all.

So the threshold keeps roughly a third of the arm's blast radius and, of the four documents this
question is about, keeps the one win and drops all three losses. The clean count would still go
42 → 43 (29), the same net gain the arm claimed, without the three n_out increases.

---

## 4. What I could not establish

1. **The att91 arm's own store was missing.** `/scratch/work/att91_store/` does not exist and
   nothing named `att91*` exists anywhere on the filesystem, so the after-state numbers here are
   my own Google re-measurements, not the arm's records. They agree with every figure quoted in
   the brief (74 → 75, 98 → 99, 196 → 200, 29 clean), which is the only cross-check available.
   `/scratch/work/att91_moved.txt` was also missing, so the 30 moved documents were taken from the
   release's asset list.
2. **The fold's charge law is not fully explained.** The additive law measured on 303
   (`w:before` 1:1 + exact line at 1.49× its declaration) predicts a 2.33 pt shift on 29, 2.21 pt
   on eq-fraction-03, 1.81 pt on table-with-no-header-row and 1.20/1.23 pt on form16-part-b. The
   measured shifts are 3.49, 3.17, 2.14 and 0.53/0.59. No simple linear charge
   (`α·before + β·line`, or a constant multiple of the line) fits the four. So the dose-response
   curve is anchored only at its two endpoints (S = 0 and S = full fold); I assumed the shift is
   linear in the dose *between* them, which is what makes the fraction table in §3.1 a proof
   rather than an illustration. That assumption is not itself measured.
3. **The dose-response was not rendered.** A partial fold cannot be measured in Google from here:
   the only Drive upload path available takes a public URL or a platform-staged file, and I have
   neither for a hand-built variant, and creating a release would write to the repository. So §3.1
   is a model applied to measured per-run dy, not a set of Google renders of intermediate doses.
4. **The threshold scope was not built.** No emitter was compiled; §3.2 is derived from the
   measured spacer declarations and from the byte-identity of the excluded documents. Its effect
   on the other 240 documents of the corpus (and on the other 20 of the arm's 30) is not measured.
5. **table-with-no-header-row's per-run attribution is unreliable** beyond the seven modal-shift
   runs: its HEAD render is displaced by up to 371.7 pt, and the check's nearest-distance
   assignment re-pairs its duplicate labels differently in the two renders. The aggregate counts
   (196 → 200) are solid; individual run attributions for that document are not.
6. **The att91 finding file is not in the repository** (the tag's tree differs from HEAD only in
   state files), so what the arm's "hairlines-only scope" was defined as, and whether the
   threshold scope in §3.2 would also avoid the `59_shape_anchor` blocker that killed attempt 90
   on 306_clinical_protocol_synopsis, is not established here. 306 is not among the 30 assets of
   the att91 arm, so it is already outside the arm's scope — but I did not measure it.

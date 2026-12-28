# 18_displacement — is there an untried, Google-safe next lever after attempts 49–54?

**Answer: no.** Both candidates the previous run named as "next" are refused, and they are refused for
different reasons: (a) is refuted by arithmetic and by a direct LibreOffice measurement made for this
note; (b) is untried but inert — it touches none of the 53 solo documents and spares neither of the two
documents that refuse the construct.

Everything below is read from `github.com/kavopdf/app` at HEAD `2a5f6c1` (clone at
`/scratch/work/app`), from `tools/p2w-bench/ATTEMPTS.json` key `18_displacement`, from the four named
FINDINGS files, and from two LibreOffice probes run on this pod (LibreOffice 7.4.7.2, DejaVuSerif,
scripts `/scratch/work/lo_probe.py`, `lo_probe2.py`; outputs quoted in §5). Nothing in the repository was
modified.

---

## 1. The record the question rests on

| attempt | construct | Google | LibreOffice | outcome |
|---|---|---|---|---|
| 49 | `AUTO_LINE_EM` 1.15 → 1.20 (`DocxWriter.java:322`) | 15 gained, 4 clean, 38 lost, 2 page-count refused, clean 30 → 14 | 60 check-instances lost | reverted |
| 50 | `autoLineEm(face)` per-face table at the four `spacing()` sites | 13 gained, 4 clean, 9 lost, 1 refused | clean 77 → 69 | reverted |
| 51 | same, DejaVuSerif 1.2002 as the only entry | 7 gained, 4 clean, 3 lost | clean 77 → 70 | reverted |
| 52 | size-keyed `autoLineEm(face,size)` — 1.2002 for DejaVuSerif at size ≥ 9.5 pt | 3 clean (310, 313, 321), 1 lost (312 +59_shape_anchor), 1 page-count refused (370) | 310/313/321 LOST 18_displacement, clean 77 → 74 | reverted |
| 53/54 | **box-exact**: `w:line = 20·1.2002·size`, `w:before = pitch − 1.2002·size`, **`w:lineRule="exact"`** | 3 clean (310, 313, 321), +2 gained (352, 371), +1 (405 46_text_crossing_rule), **1 lost (312 +59_shape_anchor)**, 0 page-count refused | **2 lost** (370 n_out 0→8 worst 4.92; 405 0→3 worst 5.40), clean 77 → 75 | reverted, `regress.py --check` REFUSED on 312 |

Attempt 53's own "Next" paragraph (`FINDINGS/29DEC-18_DISPLACEMENT-ATT53-BOX-EXACT-…-29DEC-fixer.md`)
names exactly the two candidates in the question:

> "What is left is the `0.2 * box` LO baseline term. A construct that keeps LO's baseline where the auto
> construct put it — an ascent-box form of the same idea, or an exact box whose `LINE_BASE` factor the
> engine corrects for in `w:before` while Google's advance is held by something other than `w:before` —
> is the next arm, not another dose of this one."

and `HANDOFF.json` (29 Dec) records the same: "NEXT: an ascent-box form of the same idea, or a scope that
keeps 24 pt text out."

Two further attempts inside 53 already closed adjacent variants and must not be re-proposed:

* `w:line += 0.25·r_g·size` "to put LO's baseline back" → LO then fails **23_line_pitch** on all three
  (313 18.5 → 21.5, 370 18.3 → 18.7, 405 120.0 → 127.4).
* `lineRule="atLeast"` with the same numbers → "measured the same in LO (370 n_out 8 worst 4.22; 405 3
  worst 5.20; 313/310/321/312 pass)".

---

## 2. Candidate (a) — the "ascent-box" form under `lineRule="exact"`

### Is it already tried?

**Not as bytes.** No attempt writes an ascent-derived `w:line` under `lineRule="exact"`. The *auto-rule*
ascent box does exist in the engine and has been measured, but only inside the one-sheet form scope:
`WIDGET_BOX_EM` (`DocxWriter.java:542`, default `0.905`), `AUTO_ASCENT_EM` (`:539`), the `if (widgetAuto())`
branch of `spacing()` at `DocxWriter.java:416–448`, whose own comment states the two-reader result:

> "Taking the full 1.15 em out (attempt 4) is exact for Google and moves LibreOffice's baselines DOWN by
> (1.15 − 0.905) em = 3.7 pt on a 15 pt line … Taking only the ascent (0.905) is exact for LibreOffice
> and leaves Google's advance loose by 0.245 em a line — 18_displacement on the same document (5 runs
> out, worst 3.87 pt)."

That is the same obstruction in the other rule. So the construct is *named and half-built* for `auto`;
the `exact` form is new, and it fails on arithmetic before it needs a build.

### What it would write

For a 10 pt DejaVuSerif paragraph on a 15.00 pt pitch (the `313_power_of_attorney` numbers), in the auto
branch of `DocxWriter.spacing()` (`app/src/main/java/com/kavopdf/app/engine/DocxWriter.java:390–484`,
`boxTw` at `:390`, `b` at `:450`, the return at `:482–484`):

```
HEAD (auto, today)      <w:spacing w:beforeAutospacing="0" w:afterAutospacing="0"
                         w:before="70" w:after="0" w:line="240" w:lineRule="auto"/>
attempt 53 (box-exact)  … w:before="60" w:after="0" w:line="240" w:lineRule="exact"/>
candidate (a)           … w:before="60" w:after="0" w:line="232" w:lineRule="exact"/>
                         (w:line = 20 · (asc_LO/0.8) · size = 20 · 1.25 · 0.930 · 10 = 232 tw)
```

i.e. `w:line = round(20 · (AUTO_ASCENT_EM / LINE_BASE) · size)` with `w:before` left at
`pitch − r_g·size` so Google's advance stays pinned.

### Why it cannot work — the two-parameter argument

Under `lineRule="exact"` the two readers separate exactly as attempt 53 measured them:

| | advance | first-line baseline (below paragraph top) |
|---|---|---|
| Google (ignores `w:line`, lays its own box `r_g·size`) | `before + r_g·size` | `before + a_g·size` |
| LibreOffice (honours `w:line` as twips) | `before + h` | `before + 0.8·h` (`LINE_BASE = 0.8`, `DocxWriter.java:530`) |

`spacing()` has exactly two free parameters (`before`, `h`) and the two advance identities consume both:
Google's advance = pitch ⇒ `before = pitch − r_g·size`; LO's advance = pitch ⇒ `h = r_g·size`. There is no
third parameter, so the baseline term `0.8·h − a_g·size` is **forced**, not chosen. Choosing the ascent
for `h` instead (`h = 1.25·a_LO·size`) breaks LO's advance by
`r_g − 1.25·a_LO = 1.2002 − 1.1625 = 0.0377 em` per line.

Measured on this pod (§5, arm D): `w:line = 232`, `before = 60` exact at 10 pt gives LO a pitch of
**14.6 pt against a 15.0 pt drawn pitch — −0.4 pt a line, −12 pt by line 30**. That is precisely the
23_line_pitch failure attempt 53 already measured for the `+0.25·r_g·size` rescue.

The symmetric pinning (give LO its ascent box and let Google float) leaves Google loose by
`r_g − 1.25·a_LO = 0.0377 em` a line — better than HEAD's 0.0502 em, still a ramp, still failing
18_displacement on exactly the documents the class is about.

### And the premise is wrong anyway

The candidate assumes the LO cost of attempt 53 is the `0.2 · box` baseline term. **It is not.** A direct
LibreOffice probe (§5) shows the first-line baseline moves by **0.2 pt at 10 pt** and **0.5 pt at 24 pt**
between HEAD's auto construct and the box-exact construct — not 2.4 pt and not 5.4 pt. The finding's
arithmetic compared `0.8·box` against the **full** box (`0.8·1.2002 = 0.96 em`) instead of against the
ascent LibreOffice actually puts a baseline at in its auto box, which this pod measures at **0.930 em**
(DejaVuSerif: hhea ascender 1901/2048 = 0.9282). The gap is `0.96 − 0.930 = 0.030 em = 0.2 pt at 10 pt`.

So there is no `0.2·box` term to correct, and correcting it would not have addressed the LO losses
anyway: the LO delta of the construct is the **pitch** term, `−0.0141 em` per line (LO's own box 1.1641 em
vs the engine's `AUTO_LINE_EM` 1.15), which accumulates with line depth: predicted shift at line *k* =
`−(0.0202 + 0.0141·k)·size`. That reproduces 405's recorded worst 5.40 pt at *k* ≈ 14 and 370's 4.92 pt at
*k* ≈ 32.

---

## 3. Candidate (b) — a scope that excludes large text (≥ 24 pt)

### Is it already tried?

**Not as an upper bound.** The only size key in the record is attempt 52's **lower** bound:

> "`autoLineEm(face,size) = 1.2002` when face startsWith "DejaVuSerif" and `size >= 9.5 pt`, `= 1.15`
> otherwise"

and its finding already states the size axis is closed as a rescue: "**Do not build another size-keyed
dose of this arm.** The size axis is refuted as a rescue: it fixed 303/315 and left 312, 370 and the whole
LibreOffice leg standing."

### What it would write

In the auto branch of `DocxWriter.spacing()` (`:390`), the same gate attempt 52 used, plus an upper bound
— i.e. the face/size predicate becomes `size >= 9.5f && size < 24f` before `boxTw`/`b`/`lineRule` are
switched to the box-exact form, so a paragraph whose tallest run is ≥ 24 pt keeps HEAD's
`w:before = pitch − 1.15·size, w:line="240" lineRule="auto"`.

### Why it cannot clear anything

Measured this run from `benchmarks/gverify/*.json` (the 53 records whose `failed == ["18_displacement"]`,
1626 `out_runs` in total):

* the failing run sizes run **5.5 → 22.0 pt**; only **two** of the 53 documents carry any out-run at or
  above 18 pt (`report-2col-table-spanning-both-columns` at 20.0, `annual-review-2col-uneven-columns` at
  22.0) and **none carries one at ≥ 24 pt**;
* the three documents the construct cleared (310, 313, 321) and the two it gained (352, 371) fail at
  **9.0–10.0 pt**;
* the Google loss 312 fails at **9.5 pt (14 runs) and 13.0 pt (1 run)** — both under 24 pt;
* the LO losses are 370 (out-runs at **10.5 pt ×9 and 8.5 pt ×17**) and 405 (**6.5–7.5 pt** in Google;
  the 24 pt "G" runs are the LO side of that document, and 405 is not one of the 53 — it fails five
  checks).

So a ≥ 24 pt exclusion removes the LO loss on 405 and **nothing else**: 312 keeps its 59_shape_anchor
loss (9.5/13 pt), 370 keeps its LO 18_displacement loss (10.5 pt), and the class's own failing runs are
all under the cut. `regress.py --check` would still REFUSE.

---

## 4. The general obstruction (why no spacing construct is left)

Write the two readers' laws (both measured, `DocxWriter.java:258–266` and §5):

* `lineRule="auto"`, `w:line = L`: Google advances `before + (L/240)·r_g·size`; LO advances
  `before + (L/240)·r_lo·size` (`r_g = 1.2002`, `r_lo = 1.1641` on DejaVuSerif — they differ).
  Setting both advances to the pitch forces `L = 0`.
* `lineRule="exact"`, `w:line = h`: Google advances `before + r_g·size` (it ignores `w:line`);
  LO advances `before + h`. Both equal the pitch forces `h = r_g·size` — which is exactly attempt 53.
* `lineRule="atLeast"`: measured the same in LO as `exact` (attempt 53).

Under `auto` the baseline difference between the two readers is `(a_g − a_LO)·size`, which no value of
`before` or `L` can touch; under `exact` it is `(0.8·r_g − a_g)·size`, which is forced once the advances
are pinned. **One `w:spacing` element carries one `w:before` and one `w:line`; the two readers disagree
about both the box and the ascent, so no single pair can put both readers on the same pitch and the same
baseline.** That is the same wall the 20 Dec finding stated ("no such attribute has been measured yet")
and nothing in attempts 49–54 has crossed it.

The other construct families are closed on the record (`FINDINGS/28DEC-AGENT-18_DISPLACEMENT-NO-UNTRIED-
GOOGLE-SAFE-LEVER-ON-THE-53-SOLO-DOCS-28DEC-agent.md`, §3 table): `w:position`, `w:framePr`,
`wp:anchor`, `w:drawing`, letter-spacing and `w:jc=distribute` are on `google_safe.py`'s IGNORED list;
`w:trHeight` and `w:tcMar` and `w:vAlign` are Google-inert (measured); `docGrid` `linePitch` was removed
with no change (ATTEMPTS.json); the paragraph-mark `w:sz` and a 1 pt empty run are inert in Google (74
paragraphs, 0.0 pt of movement); `w:vanish` removes the advance too.

---

## 5. The measurements behind §2 (run this session, LibreOffice 7.4.7.2, DejaVuSerif, zero margins)

Six-paragraph probe documents, DejaVuSerif, pitch = 1.5 em, converted with `soffice --headless`,
baselines read with PyMuPDF. "from margin" is the first baseline's distance below the 72 pt top margin.

| size | construct | `before` tw | `w:line` | first baseline | pitch |
|---:|---|---:|---:|---:|---|
| 10.0 | HEAD auto (`before = pitch − 1.15·size`) | 70 | 240 auto | 12.801 pt | 15.2, 15.1, 15.2 |
| 10.0 | box-exact (attempt 53) | 60 | 240 **exact** | **12.601 pt** (−0.20) | 15.0, 15.0, 15.0 |
| 10.0 | ascent-box exact, `before` pinned by Google | 60 | 232 exact | 12.301 pt | **14.6** (drawn 15.0) |
| 24.0 | HEAD auto | 168 | 240 auto | 30.701 pt | 36.4, 36.3, 36.4 |
| 24.0 | box-exact | 144 | 576 exact | **30.201 pt** (−0.50) | 36.0, 36.0, 36.0 |
| 24.0 | ascent-box exact, Google-pinned | 144 | 558 exact | 29.501 pt | **35.1** (drawn 36.0) |
| 7.0 / 7.5 / 8.5 / 9.5 / 10.5 | HEAD auto vs box-exact | — | — | −0.10 to −0.20 pt | auto 10.6/11.4/12.9/14.4/15.9 vs exact 10.5/11.2/12.8/14.2/15.8 |

Two facts fall out, and both are new to the record:

1. **LO's `lineRule="exact"` baseline sits at `0.8 · box` from the box top — confirmed** (10 pt box 12.0
   pt → baseline 9.601 pt below box top; 24 pt box 28.8 pt → 23.04 pt). `LINE_BASE = 0.8` is right.
2. **LO's `auto` baseline sits at `0.930 · size` from the box top**, not at the box bottom. Hence the
   box-exact construct's first-line cost in LO is **0.2 pt at 10 pt and 0.5 pt at 24 pt**, an order of
   magnitude below the `0.2·box` the finding attributes to it. The LO loss in attempt 53 is the *pitch*
   term (`−0.0141 em/line`, accumulating with depth), not a box term.

---

## 6. Bottom line, and the single most testable next arm

**No untried, Google-safe construct clears 18_displacement on the 53 solo documents without losing a
check on some document.** The class has been attempted 54 times; attempts 49–54 closed the last three
construct families that could move a flow line's vertical placement (per-face box, size-keyed box,
box-exact). Attempt 53 is the high-water mark — Google clean 30 → 33, 6 check-instances gained, 0
page-count refused — and it is refused by **one Google check on one document** (312 +59_shape_anchor)
and **two LO checks** (370, 405). Both named candidates are refused above; (a) by arithmetic and by
measurement, (b) by census.

**The single most testable next arm** is not a construct — it is the one measurement that would either
reopen attempt 53 or close it for good, because the record's stated reason for the LO leg does not
survive a probe:

> **ATTEMPT 55 (measurement, 2 documents, no engine change):** take `370_offer_letter` and
> `405_sheet_music_lyrics`, write attempt 53's box-exact bytes on their moved paragraphs as a byte arm
> (`before = pitch − 1.2002·size`, `w:line = 20·1.2002·size`, `lineRule="exact"`), and measure in
> LibreOffice, per line, (i) the pitch HEAD lays and (ii) the pitch the box-exact bytes lay, against the
> source PDF's baseline gaps.
> *Prediction from §5:* HEAD's LO pitch is `drawn + 0.0141 em` per line (LO box 1.1641 vs
> `AUTO_LINE_EM` 1.15) and the box-exact pitch is the drawn pitch exactly, so the construct should move
> LO **towards** the source, not away — in which case the recorded LO losses come from a paragraph where
> the engine's solved pitch is not the source gap, and a per-paragraph gate on *that* (`|pitch − source
> gap| > 0.05 pt`) is a real, untried, Google-safe scope.
> *If instead HEAD's LO pitch already equals the source gap on those two documents*, the box-exact
> construct is finally and completely closed, and the class has no lever left at all.

A 24 pt scope is **not** that arm (see §3), and neither is any ascent-box variant (see §2).

---

## 7. What I could not check

* The corpus `.docx` (`/scratch/work/p2w/out`) is not in the repository, so the paragraph-level sizes and
  faces of 312, 370 and 405 are taken from the FINDINGS and from the `out_runs` sizes in
  `benchmarks/gverify/*.json`, not re-read from the documents.
* No Google Docs render was possible here, so `a_g` (where Google puts the baseline inside its own box
  for DejaVuSerif) is not measured; the §2 argument does not depend on it — it holds for any `a_g`.
* The cause of 312's `59_shape_anchor` loss is quoted from the attempt-52 finding ("a run inside an
  enclosing box moved >3 pt relative to the box"); the finding does not say whether that box is a table
  cell or a text box, so a "not inside a text box" scope cannot be evaluated from the record.

## Open questions

* Whether Google's ascent fraction `a_g` for DejaVuSerif is 0.96 em (in which case the box-exact
  construct's baseline term vanishes on Google's side and only the pitch term remains) — this needs one
  Google render, not available in this sandbox.
* Whether the paragraphs that moved on 312 are inside `w:txbxContent` / an anchored frame, which would
  make a "flow paragraphs only" scope a candidate; the corpus is not in the repository.

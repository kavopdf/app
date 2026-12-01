# P2W Fixer - Run Report

**01 Dec 2026 · slot 14:39 → running IST · 1 min**

> No engine change was kept this run. Three hypotheses were built and measured in Google, all three
> refuted, and the refutations are the deliverable.

## Progress

| Check-instances passing | **5718** of 6059 (94.4%) on 140 documents |
| Check-instances still failing | **341** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **60** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| Document-moves this run | **0** — 1 attempt, 0 kept |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.12%** — mean 6.15 → 7.20 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| **Fixed - Google, every applicable check** | **41** of the **140** re-measured on this engine - **66** of the 206 scored are still on an older engine |
| Not scored - page count did not match | **8** of the 214 gverify saw |
| Moved but still open | **30** |
| Classes solved | 0 of 36 clear |
| Working on | `18_displacement` — chosen on leverage, not on a suggestion |

## The class, and why this one

`classpick.py --leverage` puts `18_displacement` at **48.3 CLEAN documents**, four times the next check.
20 documents fail it and nothing else. `classpick.py` itself suggests `25_invisible_text` (worth 0.9);
that suggestion is about an open *lead*, not about leverage, and 0.9 documents does not justify a slot
when 48.3 is on the table. The choice is mine and this is the reason.

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 14:10 | **lead** | 0 | `PdfToWord:9533` `rowTopPt = rowEdge[0] - 0.8f*lastPitch` — the previous run's named next attempt. **Refuted byte-identically**: instrumented, the whitespace candidate is discarded by the overlap dedup and the ruled pass ships the table, so the emitted `.docx` is 0 bytes different under 0.8f and 1.0f. |
| 14:50 | **lead** | 0 | engine `FOOT_ROOM_MIN_TW` 100 → 60, which admits `ROW_RUNG_UNDER_TW` on all 25 rows of `341_shipping_manifest` (trHeight 260 → 250). Measured in Google: **identical page**. span 26.50, median +1.03, worst run +20.03, fit `+4.40+0.0361y` against base `+4.38+0.0360y`; bottom-of-page 7.69 → 8.19, i.e. worse. |
| 15:05 | **lead** | 0 | cell `w:before` 165 → 0 and `w:line` 9 → 252 exact. The render moved (median +1.03 → -1.55, the `+20.03` cluster became `-20.05`) but the **slope did not**: `+0.0362y`. The row pitch is not the paragraph's before+line either. |
| 15:12 | **lead** | 0 | table borders `single sz=3` → `nil`. The table's geometry collapsed (`59_shape_anchor` 302 → 50) — a probe that is inconclusive about the border, and recorded as such. |

## What this run actually found

**The `18_displacement` class is two populations, and only one of them is an engine error.**

`18disp_rank1.py` compares the engine's own `.docx` cell positions against the **source PDF**. On
**11 of the 20 solo-18 documents the engine is exact to 0.01 pt** — `306`, `320`, `325`, `341`, `342`,
`landscape-page-inside-portrait-document`, `marksheet-university-consolidated`,
`table-inside-two-column-page`, `table-with-no-header-row`, `two-tables-stacked-with-no-gap`, `303`.
For those eleven, no engine placement change can help: the engine already agrees with the page, and
what moves the text is what Google does with the construct. The six with `med|dy|` of 1.7–3.2 pt are a
real placement error and a different problem. Every previous run treated the class as one thing.

**On `341`, the displacement is `+0.50 pt per table row, exactly.** Bucketing the real Google export's
per-run dy by source `y`, `min == max` in every row — all twelve runs of a row carry the same dy to two
decimals — and the step between consecutive rows is exactly `+0.50 pt` in all 25 rows. The fit's
`+4.38` intercept is an artefact of a slope crossing zero mid-page; the constant term at the table's
first row is `-4.61 pt` and has the opposite sign. Two terms, two sizes, and a lever aimed at one
cannot touch the other — which is the mechanism behind the dither's "moved 0 of 13".

**And the rung cannot reach it, because the declaration is a floor.** The rows are
`<w:trHeight w:val="260" w:hRule="atLeast"/>`. Google lays a row at `max(declared, its own content
height)`, and its content height here is 13.5 pt against a 13.0 pt floor. Lowering the floor to 12.5
cannot lower a row that is already taller than either number. That is why probe A is a no-op, and it
is not one document's problem: **every `pitchBinds` row that Google lays from its content is
unreachable by the only row-height lever the engine has.**

## What is left for the next run, and it is cheap

`probe-docx.sh` scores a locally built `.docx` in Google in **25–36 s**. Three row-height hypotheses
were tested in 25 minutes this slot. The one axis not yet tested is the row's own **rule width**:
`tblBorders` is `sz="3"` (0.375 pt) on all six sides. Probe C removed the strokes and the layout
collapsed, so the clean test is `sz="3"` → `sz="1"` and → `sz="6"`: if the 0.50 pt step scales with
`sz`, the rule is the term and the correction belongs in the row's declaration rather than in
`w:trHeight`.

## The gates

| | |
|:--|:--|
| `regress.py --check` | **PASS** — docx: no document got worse; txt: none worse than baseline; google-safe: no construct Google ignores has spread |
| `measure_gate.py` | PASS, same engine, `app/` clean — the `FOOT_ROOM_MIN_TW` change was reverted before anything was written |
| Google leg of the gate | **BLIND** — no Google result is newer than the newest `.java`, so the PASS covers the LibreOffice leg only. Stated because the gate said it. |

## The txt

| | |
|:--|:--|
| Measured | **3.2 h ago** |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **210** (98.1%) |
| Failing at least one check | **4** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 3 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dB-05` | is the `0.8f` rowTopPt lead real, which pass builds `341`'s table, before/after in Google | 14:03 | yes | **23 min** |

**It blocked the turn, and that is now measured for the third time.** `delegate_task` with
`background=true` on a scheduled run returned synchronously after **1381 s**; the platform has no later
turn for a sub-agent to answer in. One agent was deployed, not two, and it consumed a quarter of the slot. Its
answer was worth it — it refuted the previous run's named next attempt — but the brief's requirement of a pair inside the first ten minutes costs 23 minutes here and cannot be paid twice.

## Two blockers that changed

- **`2026-11-28 12:15`, "no engine change can be measured in Google in the slot it is built"** — this
  run measured three engine-side and docx-side changes in Google inside one slot. `probe-docx.sh`
  publishes to a public branch and Drive fetches the raw URL; there is no `s3key` in the path. The
  blocker is stale and should be closed, not re-parked. The one thing it does not do is delete the
  probe Doc — it keeps it, by design, so the folder grows by one Doc per probe.
- **`2026-12-01 13:39`, "delegate_task blocks a scheduled run"** — re-measured, still true, 1381 s.

## Timing

| | |
|:--|:--|
| Slot window | 14:39 → running · 1 min |
| Wall clock | 92 min, 14:03 → 15:35 |
| Tool beats | 12 |
| Silences over 2 min | 0 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |

### Where the time went

| Phase | Time | |
|:--|--:|:--|
| report - the report and the chain | **1 min** | `######################` |

## Next run

Read `FINDINGS/18-displacement-STEP-IS-0.50PT-PER-ROW-EXACT-01DEC-fixer.md` first — it carries the
step-scan, the three probe results and the refutation of `0.8f`, so none of them needs rebuilding.
Then: the border **width** probe (`sz="3"` → `sz="1"`, `sz="3"` → `sz="6"`) on `341`, in Google, with
`probe-docx.sh` — 30 s each. If the step scales with `sz`, the row-height term is the rule and the
engine has a lever it does not know it has. If it does not scale, the remaining question is what
Google uses to lay a table row at all, and that is a question about the renderer, not the engine, and
belongs in `FINDINGS/` as one.

Also: `341` is 46/47 and one check from CLEAN. Its worst run is `+20.03 pt` against a `2.17 pt`
tolerance on three runs at the top of the page ('Machine parts', 'INNSA', 'LKCMB'). That cluster is
not the row step — it flipped to `-20.05` when the cell's `w:before` went to 0 — and it alone is
enough to fail the document however the step is fixed.

# The score pass is ~10 minutes, not 43 - and soffice, not the clock, is what starves it

**30 Nov 2026, fixer slot 01:24 IST.** Class considered: `18_displacement` (26 documents fail it alone).
No engine change was landed, because the arithmetic the last two runs used to refuse the change does not
survive measurement. That arithmetic is what this slot refutes.

## What the last report said, and why it was wrong

> "`corpus-slice.py` keys each document on *(engine fingerprint, pdf content hash)*, so one engine edit
> makes all 214 documents stale ... Re-converting them cost 440 s measured this slot. Then
> `score-slice.py --status` reads `scored 0/213, 213 to go`, and a full score pass is ~43 minutes."

Both halves of that are cold-pod numbers, and the second one is not a rate at all - it is the *shape* of
a pass that had already spent its budget on conversion. Measured this slot on the same pod:

| Leg | Last report | Measured here | How |
|:--|--:|--:|:--|
| Convert 214 PDFs, cache warm | 440 s | **64 s** | `corpus-convert.py --ensure -j 2 -q` → `214 converted in 1.0 min (2 workers) - cached for engine f4ce54f257d15f1c` |
| Score, corpus warm | "~43 minutes" | **2.8 s/document** (79 of 213 in 220 s of measurement) | `benchmarks/p2w.py --budget 250` → `corpus 214/214  docx 214/214  measured 79/213  remaining 134` |
| Full score pass, extrapolated | 43 min | **~10 min** | 213 × 2.8 s |

`--ensure` is incremental: it converted the 31 documents that were missing and left the 183 that were
already current. The 440 s figure was a *cold* pod converting from nothing. An engine edit does not make
that cost repeat either - `--ensure` rebuilds only what the engine hash invalidates, and the second call
above is the proof: 183 cached, 31 converted, 64 s.

**Consequence for the next run: a full re-measure after an engine change is ~15-20 min (64 s convert +
~10 min score + soffice retries), not 50.** `18_displacement` is affordable. It was refused on a number
that no longer holds.

## What actually starves the pass: soffice

The pass did not stop because the clock ran out on useful work. It stopped because batches of twelve
documents produced no render at all:

```
[20:30:29] soffice gave no render in 1s for: 407_id_card_front_back.docx, 40_devanagari_shaping_font.docx,
           410_form_xobject_reused.docx, 411_nested_xobject_transforms.docx, ...
[20:30:29] prerender: 12 of 12 produced nothing in the batch - retrying one at a time
[20:30:29] prerender: 1s of budget left - not launching the rest; nothing recorded against them
```

`chunk 8` and `chunk 9` both report `measured 79 of 273` - two consecutive chunks advanced the count by
zero. Those twelve documents cost 12 one-second timeouts and then their whole batch was abandoned. This is
the reason a warm pass measures 79 and not 200, and it is the reason the *next* run's pass will also
measure 79 unless it is dealt with. It is not a budget problem and no `--budget` value fixes it.

The pattern is that the failures are consecutive and alphabetical (`407`, `40`, `410`, `411`, `413`, `414`,
`415`, then `46`, `47`, `48`, `49`, `50`) - i.e. batch-cohort, not document-specific. A single soffice
process that dies poisons its whole batch. `prerender()` already retries one at a time, but only after the
batch has burned its timeout, and by then the budget is gone.

**Not measured, and therefore not claimed:** whether a *fresh* soffice per document, or a longer first
timeout, clears it. That is the first thing the next run should try, because it is worth up to 134
unscored documents per pass and it costs one edit to `prerender()`.

## The p2w.py pre-step can still eat the whole budget - latent, not fixed

`benchmarks/p2w.py:1956` sets `end=time.time()+a.budget`; `:1985-1991` then runs
`corpus-convert.py --ensure` with `timeout=2700`, which is not bounded by `end`. On a cold pod the
pre-step converts all 214 at ~11 s/document and the call is killed at the 290-300 s ceiling inside it.
Control then reaches `_conv_end = _now + max(0, end-_now)*CONVERT_SHARE == _now` (`:1993`) and `run()`
breaks on its first chunk (`:1720`), so every document is skipped and the pass prints an honest-looking
`measured 0/N` - the `0 of 213` that three runs reported.

The one-line fix is `timeout=max(30, int((end - time.time()) * CONVERT_SHARE))` at `:1991`.

**Not landed, and the reason is honest: it is unmeasurable on this pod.** `--ensure` returned
`could not be prepared (2)` in ~0 s on the first call of this slot, so the pre-step spent no budget and
the before-run measured 12 documents instead of 0. A change whose effect cannot be shown to differ from
its absence does not get committed here; it goes in FINDINGS, which is this file. Once the soffice
problem above is cleared, this becomes worth landing - it is the difference between a silent `0 of 213`
and a pass that reports why it measured nothing.

## What this slot did not do

No engine change, no document moved. The slot went to establishing that the reason the change was refused
is not true, and to finding the thing that is actually in the way. Both are in this file with the commands
that produced them.

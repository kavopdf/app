# 18_displacement, attempt 102 (31 Dec 2026) — the face box gated by pitch-exactness: 1 gained, 1 lost, reverted

**One line.** Attempts 97/98 widened the attempt-95 face box (`autoBoxFaceEm`) from the table-cell
scope to every paragraph and cost 4 then 3 clean documents; the 31 Dec finding
`18_dB-98-GAIN-LOSS-PREDICATE-31DEC-agent.md` said the discriminating variable is not the box but
whether the engine's own pitch model (`beforeTw + lineTw`) equals the pitch the page drew. This run
gated the face box on exactly that, measured all 70 documents it moved in Google, and it is **net
zero: 61_two_col_abstract_spanning CLEAN, 70_magazine_drop_cap_photo_caption LOST CLEAN** — reverted.

## The change (reverted)

`DocxWriter.flowFromBox`, after `beforeTw = fit[0]; lineTw = fit[1];`:

```java
final boolean pitchExact = pitch > 0f
        && Math.abs((long) beforeTw + lineTw - Math.round(pitch * TWIPS_PER_PT)) <= 2L;
```

and the spacing call passes the face box where `ctx.inColumn || pitchExact`
(`(ctx.inColumn || pitchExact) ? autoBoxFaceEm(p, b.size) : 0f`). Engine `5eb6ba511a2208ab`.

## Measurement

244 of 244 converted (engine `5eb6ba511a2208ab`), **70 of 244 `word/document.xml` moved**, all 70
rendered through Google (release `p2w-att102-pitchexact-31dec`, suffix `att102pitchexact`,
`gcheck.py`, two calls: 53 + 17).

| | before | after |
|---|---:|---:|
| clean, every check, Google | 45 | **45** |
| Google page-count refused | 0 | 0 |
| documents moved | — | 70 |
| became CLEAN | — | **1** (`61_two_col_abstract_spanning`) |
| LOST CLEAN | — | **1** (`70_magazine_drop_cap_photo_caption`) |
| checks gained / lost | — | 0 / 1 (`balance-sheet-and-profit-loss` 46/47 -> 45/47) |

`regress.py --check` refuses a document that got worse, so the arm was reverted: `DocxWriter.java`
and both stores restored from git, engine `7e2fef3ec862abd5` rebuilt, 244/244 reconverted,
`gverify.py --report` reads 244 verified / 45 clean / 0 refused again.

## What it proves

* The pitch-exact gate is **not** the discriminator either. It cut the blast radius from 84
  (attempt 97) and 125 (attempt 98) to 70 and the losses from 4 and 3 to 1 — but the one document it
  still costs, `70_magazine_drop_cap_photo_caption`, is the drop-cap document (a 34 pt first letter
  above 9 pt body) whose paragraphs satisfy the pitch-exact test and are still moved the wrong way.
* So the next scope, if this arm is taken again, must exclude a document whose tallest run is far
  above its body size — the same `WIDE_MAX_PT = 18` cap the box-exact arm already carries
  (`boxExactWideOnly && size > WIDE_MAX_PT`), applied at the DOCUMENT level (a document whose tallest
  run is > 18 pt keeps HEAD's bytes). 61's tallest run is 13 pt; 70's is 34 pt. Not tried this run.

## Numbers left

Google clean **45 of 244**; LibreOffice **79 of 244**; refused **0 / 0**; .txt 243 of 244.
Attempt recorded on `18_displacement` as **reverted**, 70 of 244 moved, 1 completed (clean),
1 lost clean.

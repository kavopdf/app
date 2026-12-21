# 18_DISPLACEMENT IS 47 DOCUMENTS AND 74 % OF THEM ARE A TABLE ROW HEIGHT

**21 Dec 2026 · fixer · read-only measurement, no engine change, nothing built.**

This is the number behind the goal. Read from `benchmarks/gverify/*.json`, 244 verdicts, this run.

## The gap, in one table

| | |
|---|---:|
| documents clean in Google today | 21 |
| documents failing **exactly one** check, and it is `18_displacement` | **47** |
| documents failing `18_displacement` at all | 157 |
| **so `18_displacement` alone is 21 -> 68 clean** | |

No other single check is worth more than a handful. `04_chars_missing` is 61 documents but not one of
them fails *only* `04` — this run checked, and the answer is zero.

## What the 47 look like, measured

`/scratch/output/18dis-one-check-47.csv` — one row per document, `med_dy`, `worst_dy`, `med_dx`,
`n_out`, `runs_matched`, `bad_pages`, `pages`, `dy_spread`, `constant`.

| | |
|---|---:|
| `med_dy` minimum / median / maximum | **-11.10 / +10.10 / +33.10 pt** |
| `med_dy` positive (page laid too LOW) | **40** |
| `med_dy` negative (page laid too HIGH) | **6** |
| `med_dy` within +-0.5 pt | 1 |
| `worst_dy` median / maximum | 23.60 / 536.80 pt |
| documents whose out-runs are within 1.5 pt of each other (a uniform shift) | **2 of 47** |
| `n_out` median | 43 |
| carry `<w:tbl>` in the emitted `.docx` | **35 of 47** |
| carry `<w:trHeight>` | **35 of 47** |
| carry `wps:txbx` (an anchored text box) | **0 of 47** |

**Two things follow, and neither is a guess.**

1. **The class is not a staircase.** Only 2 of 47 have out-runs within 1.5 pt of each other, so this
   is not "everything on the page moved by the same amount" and it is not a single displaced outlier
   either. `med_dy` +10.10 with `worst_dy` 23.60 is a page whose ink accumulates downward.
2. **74 % of the class is a table.** 35 of 47 carry a table AND a declared `w:trHeight`; **not one**
   carries an anchored text box. So the `04_chars_missing` construct this pipeline spent three
   attempts on (the `wps:txbx`) is **not** in this set at all, and the row-height mechanism this
   run's attempt 4 measured is in 35 of the 47.

That is the arithmetic of why attempt 4 was worth a slot even though it was reverted: the change it
tested sits on **35 of the 47 documents that are one check from clean**.

## What this does NOT say

It does not say the rung is the fix. Attempt 4 measured that withholding the rung takes
`14_stamp_chars_positioned_td` from 6.84 to 4.21 in LibreOffice and 17.25 to 18.00 pt in Google, and
that no form of it lands because the rung is a Google repair that is a LibreOffice cost
(`FINDINGS/21DEC-THE-RUNG-IS-A-PER-RENDERER-TRADE-AND-NO-FORM-OF-IT-LANDS-21DEC-fixer.md`).

What it says is that the next run's search space for 35 of the 47 is **the row height and nothing
else**, and that the discriminator it needs is a page pitch measured rather than estimated —
`pitchTwHere` is the whole uncertainty, and it is the one quantity attempt 4 could not pin.

## How to reproduce, one command

```
python3 - <<'EOF'
import json,glob,statistics
rows=[json.load(open(p)) for p in glob.glob('benchmarks/gverify/*.json')]
one=[d for d in rows if d.get('status')=='ok' and d.get('failed')==['18_displacement']]
print(len(one), statistics.median([d['displacement']['med_dy'] for d in one]))
EOF
```

## Numbers this finding is written against

| | |
|---|---:|
| Google clean, all checks | 21 of 244 |
| LibreOffice clean, all checks | 70 of 244 |
| Google refused (page count) | 0 of 243 |
| LibreOffice refused (page count) | 0 of 244 |
| Pending | 183 |
| Debt frozen | 170 |
| Engine in the tree | `52aee07e3fb0f26f` |

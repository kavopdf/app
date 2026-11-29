# Google draws every `atLeast` row 15 twips longer than declared — two documents clean, one wrecked

**30 Nov 2026, 02:30 IST. Fixer run, attempts 3 and 4.** This is the run's best measurement and its
clearest warning, and they are the same fact.

## The construct

`303_discharge_summary` is 46/47 at HEAD, failing only `18_displacement`. Its medication table is five
rows of `<w:trHeight w:val="300" w:hRule="atLeast"/>` (300 twips = 15 pt), each cell paragraph carrying
`w:before="209"` + `w:line="11" exact`. The per-row dy is a perfect arithmetic progression:

    y -83.15   +0.03     Tab. Prednisolone
    y -98.15   -0.72     Tab. Azithromycin
    y -113.15  -1.47     Tab. Montelukast
    y -128.15  -2.22     Formoterol + Budesonide
    y -143.15  -2.97     header row  <- the 4 runs that fail

**-0.75 pt per row, five rows, 15 pt pitch.** The render's pitch is 15.75 pt against a declared 15.00:
Google draws each row **15 twips longer than the declaration**.

## `hRule` is not the knob — the instrument says so itself

Changing all five rows to `hRule="exact"` changed **nothing at all**. Not "a little" — the check's own
numbers are byte-identical:

| variant | Google | med_dy | worst_dy |
|---|---|---:|---:|
| HEAD (`atLeast` 300) | 46/47 | +0.9 | +3.1 |
| `hRule="exact"` 300 | 46/47 | +0.9 | +3.1 |

Google ignores `hRule` here. It is the declared **value** that is read, and it is read 15 twips long.

## The correction that works

`w:val` 300 → **285** on the five rows, nothing else:

| variant | Google | med_dy | worst_dy | bad_pages |
|---|---|---:|---:|---|
| HEAD | 46/47 | +0.9 | +3.1 | [0] |
| 285 twips | **47/47 PASS** | -0.9 | +1.6 | [] |

`303_discharge_summary` is **clean in Google on this engine** with a 15-twip change per row.

## And the same change wrecks a different document

The obvious next move is "subtract 15 from every `atLeast` row". Two more documents were measured
against exactly that rule, same engine, same 15 twips, whole file:

| document | rows patched | before | after |
|---|---:|---|---|
| `342_packing_list` | 5 | 46/47, med +0.4, worst +3.0 | **47/47 PASS**, med -1.1, worst +1.7 |
| `341_shipping_manifest` | 25 | 46/47, med +2.4, worst **+21.4** | 46/47, med -5.7, worst **+239.1** |

`342_packing_list` becomes clean. `341_shipping_manifest` goes from a 21 pt worst offset to a **239 pt**
one — the 25 rows compound to 375 twips and something in the flow is anchored at its bottom, so the
correction does not shrink the error, it moves the whole table.

**This is why the rule cannot be landed as written.** Two documents clean and one destroyed by the same
constant is exactly what `regress.py --check` exists to refuse, and it is the answer to "why not just
ship it".

## What is now known, and what the next run should do

1. **The reserve is real and it is 15 twips** — measured three times, on three documents, two of which
   it fixes exactly.
2. **It is not universal in sign.** `341_shipping_manifest` compounds it into a 239 pt error. The rule
   needs a condition, and the two candidates the measurements point at are:
   - **the table's anchor.** The 303 table is bottom-anchored (every row read the same dy once the
     pitch was right — the last row did not move at all), and so is the brochure's sidebar. On a
     bottom-anchored flow a pitch correction moves every row above the anchor, so the correction's sign
     is inverted. 341's flow is evidently the same shape and 25 rows is enough to run away.
   - **row count.** 5 rows corrected, 25 rows destroyed. A cap is a fit, not a rule, and should be
     measured on a fourth document before it is written down.
3. **Do not land the constant.** Land `w:val = rowHeightTw - 15` only behind a measured condition, and
   the full corpus is the only way to find out whether the condition is right — 214 documents, ~10 min
   of score at the 2.8 s/doc the 01:24 relay measured.

## Evidence

    probe-docx.sh 303_discharge_summary                                    # 46/47
    probe-docx.sh 303_discharge_summary --docx /scratch/work/303_ab.docx    # hRule=exact, 46/47
    probe-docx.sh 303_discharge_summary --docx /scratch/work/303_ab2.docx   # 285 twips, 47/47
    probe-docx.sh 342_packing_list                                          # 46/47
    probe-docx.sh 342_packing_list --docx /scratch/work/342_packing_list_ab.docx    # 47/47
    probe-docx.sh 341_shipping_manifest                                     # 46/47, worst +21.4
    probe-docx.sh 341_shipping_manifest --docx /scratch/work/341_shipping_manifest_ab.docx  # worst +239.1

Engine site: `DocxWriter.java:6687-6688` writes the `atLeast` row; layout tables already write
`exact` at `:2296-2301`, which is why this is the data-row path only. Every Drive Doc is kept in the
verify subfolder under its content hash; nothing was deleted.

# 18_displacement: the w:trHeight bucket snap cleans THREE documents in Google and costs ONE

**04 Dec 2026, fixer run 17:54 IST.** Every number below is a PDF Google Docs exported and scored by
`verify_google.py`. No LibreOffice number is used anywhere in this file.

## What was measured

The engine declares a table row's height in twips. Google does not lay that value; it lays a
**staircase**, and the staircase is `laid_pt = (round(declared_pt / 0.75) + 1) * 0.75`, i.e. one 0.75 pt
bucket above the declaration. So a row declared at the page's own pitch is laid one pixel too tall, and
every row below it inherits the excess.

`DocxWriter` already has `ROW_RUNG_UNDER_TW = 10` and a `footRoom` test that refuses the rung when the
row's text leaves less than an absolute 5 pt (`FOOT_ROOM_MIN_TW = 100`) below it. On `303_discharge_summary`
the page itself leaves 4.11 pt under its own baseline, so the honest rung is refused by 0.89 pt.

The patch (agent `18_displacement`/B, this run) adds a second way to take the rung:

```java
if (!footRoom && pitchTwHere > 0
        && laidTw(rowHeightTw - ROW_RUNG_UNDER_TW) <= pitchTwHere
        && (lowest - topPtHere) <= pitchTwHere / (float) TWIPS_PER_PT) {
    footRoom = true;
    rungToPitch = true;
}
```

and a `!rungToPitch` guard on the deficit-fill rule further down, because where the rung has already put
the laid height on the pitch, filling the cell only pushes the text down inside a row that is now the
right height.

## Blast radius — measured, not predicted

Seven documents converted with the patched engine and with the unpatched engine on the same tree
(`74a5f3e1`), `word/document.xml` diffed and `.txt` byte-compared:

| document | XML chars differing | .txt |
|---|---:|---|
| `303_discharge_summary` | 12 | identical |
| `325_demat_holdings_statement` | 18 | identical |
| `71_invoice_space_aligned_no_rules` | 118 | identical |
| `72_bank_statement_no_rules_right_amounts` | 12 | identical |
| `price-list-2col-dense-right-aligned` | 14 | identical |
| `306_clinical_protocol_synopsis` (control) | **0** | identical |
| `340_bill_of_lading` (control) | **0** | identical |

Five documents change, two are byte-identical, and the `.txt` leg does not move on any of the seven.
This is the tightest blast radius any engine change in this tree has had.

## Google result, before and after

| document | before | after | verdict |
|---|---|---|---|
| `303_discharge_summary` | 46/47, failing `18_displacement` | **47/47 PASS**, share@5px 1.33 % | **CLEAN** |
| `325_demat_holdings_statement` | 46/47, failing `18_displacement` | **47/47 PASS**, share@5px 0.01 % | **CLEAN** |
| `71_invoice_space_aligned_no_rules` | 41/42, failing `18_displacement` | **42/42 PASS**, share@5px 1.79 % | **CLEAN** |
| `72_bank_statement_no_rules_right_amounts` | 41/42 FAIL, share@5px **3.18 %** | 41/42 FAIL, share@5px **7.37 %** | **WORSE** |
| `price-list-2col-dense-right-aligned` | 41/42 FAIL, share@5px **52.55 %** | 41/42 FAIL, share@5px **44.66 %** | better, not clean |

Three documents move to clean in the renderer the user opens. `325` at 0.01 % share@5px is effectively
pixel-identical to its source.

## Why it is NOT committed

`72_bank_statement_no_rules_right_amounts` gets **worse in Google** — share@5px 3.18 % → 7.37 % — with its
check count unchanged at 41/42. Non-negotiable 3 forbids that, and `regress.py --check` refuses a Google
regression, so the patch cannot be landed in this form.

**The regression is not the guard, and not entirely the rung.** A variant with the `!rungToPitch` guard
removed was built and measured:

| `72` variant | share@5px | checks |
|---|---:|---|
| unpatched | 3.18 % | 41/42 |
| rung only, no `!rungToPitch` guard | 5.47 % | 41/42 |
| full patch (rung + guard) | 7.37 % | 41/42 |

The guard accounts for 1.90 points of the 4.19-point regression and the rung itself for 2.29. And the
guard is **necessary**: without it `303_discharge_summary` falls to 44/47 (it loses `18_displacement` plus
two more). So neither hunk can simply be dropped — the full patch is the best form of this idea and it
still costs one document.

## The distinguishing property, and the next run's one job

`71` and `72` are the *same* change — `360 → 350` — and they land on opposite sides:

* `71`: **10 rows** pitch-bound, all take the rung → 42/42 PASS.
* `72`: **1 row** of 41 pitch-bound, one row takes the rung → worse.

The construct is therefore **table-level, not row-level**: a table whose rows are systematically declared
one bucket too tall. Where only one row qualifies, that row is an outlier, and moving it alone shifts the
remainder under it with nothing to compensate.

**The fix is a pre-pass, not a per-row test.** Count the pitch-bound rows in the table before the row loop
and take the pitch rung only when the table has more than one — or, more precisely, when the qualifying
rows are the majority of the pitch-bound rows. Predicted effect on the five documents: `303`, `325`, `71`
unchanged (all their rows qualify), `72` and `price-list` unchanged (1 row each → excluded). That is
**+3 clean, 0 regressions**, which is the only shape non-negotiable 3 accepts.

## What this closes and what it does not

* It **refutes** the reading that `18_displacement` is unreachable: three documents go to full pass on one
  bounded engine change, which is the first time this class has produced a clean document in 200+ attempts.
* It **confirms** the two-construct model's first construct for this population: these five documents are
  single-page and contain no page break at all (`303` has zero `w:type="page"`, zero
  `lastRenderedPageBreak`, one `sectPr`), so the `w:before`-after-a-page-break mechanism named in
  `FIXER-BRIEF.md` touches **none** of the 24 one-check `18_displacement` documents. That mechanism is
  real but is not this population's cause.
* It does **not** close the class: 19 of the 24 are byte-identical under this patch and need their own
  sub-construct.

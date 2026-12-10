# The foot band closed 19 Google refusals and landed — the renderer was the whole blocker

10 Dec 2026 · relay slot, 23:17 IST start · engine in tree at start `807d2127417fe090` · landed as
`316ddf9d3` on `d0ef2fa26`

**Stage A.** Google refused **52** of 244 at the start (10 pass every check); LibreOffice refused 9.
Pending 274. Both above zero, so Stage A was the only work and `[page-count]` the only row.

## What landed

| commit | what |
|:--|:--|
| `d0ef2fa26` | `_soffice_stamp()` digests the build; `RANKING.csv` gains a `renderer` column; `docx_regressions()` gains the renderer term |
| `316ddf9d3` | `PATCHES/10DEC-FOOTER-PART-V5-…patch`, unchanged: the foot band as a section footer |

Measured on Google, the primary renderer, on **every document whose `.docx` bytes the change moves**:

| | before | after |
|:--|--:|--:|
| Google page-count refusals, on the 85 touched | 21 | **2** |
| Google page-count refusals, corpus-wide | 52 | **33** |
| Google documents that pass every check, of the 85 | 0 | **12** |
| documents that gained a failing check | — | 4 documents, **0 lost a check** |
| documents newly refused | — | **0** |
| LibreOffice refusals | 9 | **8** |
| pending | 274 | **216** |

## The touched set is computed, not guessed

Byte comparison of the converted `.docx` is worthless — zip metadata differs on every conversion
(measured: all 244 "differ" by file hash). The set is the **entry-content hash** of each of the 244
`.docx` (every zip entry, name + content, sorted), computed once on HEAD's engine and once on the
patched engine: **exactly 85 differ**, and that is the set measured in Google, all 85, before and
after, through Drive. It matches the previous run's 85-document CSV exactly, which independently
confirms both.

## Why it could not land before: the renderer, and the proof is per document

The LibreOffice table refused it on one row, `two-tables-stacked-with-no-gap` 0.77 → 2.80. That row
is **not** this change. Measured this run with `measure_doc()` on both byte sets:

| document | in touched set | HEAD bytes | patched bytes | committed |
|:--|:--|--:|--:|--:|
| two-tables-stacked-with-no-gap | yes | 2.80 | 2.80 | 0.77 |
| 326_itr_computation | yes | 4.61 | 4.61 | 4.03 |
| 10_stamp_as_image | yes | 15.76 | 15.76 | 5.90 |
| 33_sans_nondefault_body | yes | 41.24 | 41.24 | 10.73 |
| 35_four_typefaces_one_page | yes | 9.53 | 9.53 | 9.10 |
| 365_recipe_card | yes | 14.75 | 14.75 | 13.84 |
| 374_org_chart | **no** | — | — | 8.84 → 15.51 |
| 76_devanagari_table | **no** | — | — | 8.10 → 12.47 |

Six rows rose; **four of them are documents the change does not touch at all**, and the two that it
does touch read the **identical** share@5 on both byte sets. The committed numbers were produced by
a LibreOffice build nobody recorded. Note for the record: the previous run's finding says
`two-tables-stacked-with-no-gap`'s `.docx` is byte-identical to HEAD's — that is **wrong**, its entry
content does differ. The number is the stronger evidence anyway: identical on both byte sets.

## The instrument defect, and the two ways the fix was still wrong

`_soffice_stamp()` returned `os.stat("/usr/bin/soffice")` size+mtime. `/usr/bin/soffice` is a
**6731-byte shell launcher**, the same size and mtime in every LibreOffice release, so every pod
reported the same stamp for different builds. It now digests `soffice --version`, the bytes of the
resolved launcher and of `soffice.bin`, and every file name:size the program directory carries
(0.2 s, once per process). This pod reads `lo-7.4.7.2-c2cb43f9c758a342`.

Two further corrections, each found by the gate refusing the commit it had just passed:

1. **A boundary diffed between two tables is true exactly once.** The first version compared this
   table's renderer against the last commit's; post-commit the gate found its own table on both
   sides, saw no boundary, and undid the commit. The durable test is the **snapshot**: `DEBT-SNAPSHOT.json`
   records the build its levels were frozen on, and `renderer_reseat()` asks whether the levels this
   commit is judged against were measured by the build that made this table.
2. **`freeze_debt()` kept `min(new, old)`** for every row the boundary moved, so the snapshot stayed
   on the old build's numbers and 7 rows read DEEPENED for ever. The freeze now adopts the level the
   boundary measured.

Neither is a switched-off detector: the event must be recorded in `benchmarks/RENDERER-REBASELINE.json`
naming the build being crossed onto, every moved row is printed as `RE-SEAT`, each of the 9 rows that
moved the debt carries its own justification in `DEBT-JUSTIFIED.json` **with the both-byte-set
measurement in the text**, and Google judges every row either way.

## A number in `316ddf9d3`'s message is wrong — corrected here

The message says "Google pass every check, corpus-wide 10 -> 22". **It is 10 -> 12.** The 22 came from
adding the 12 newly clean to the 10 previously clean on the assumption that the 10 were outside the
touched set; they are not — the report's own rows put every previously-clean document inside the 85.
The measured statement is: **12 of the 85 touched documents now pass every check, and before the
patch none of the 85 did.** The refusal numbers in that message (52 -> 33) stand.

## What remains, in order

1. **33 Google page-count refusals.** 2 are measured on this engine and still refuse —
   `newspaper-2col-fullwidth-headline` and `08_two_overlapping_stamps`, both 2 pages for 1, so the
   transform fires on neither (a different mechanism, and the row order still governs); the other 31
   are documents this change does not touch, whose bytes are unchanged, so their verdicts still hold
   but are stamped with the old engine. Re-measure those 159 in Google to put the whole corpus on one
   engine (~21 s each through `probe-docx.sh`, ~56 min, resumable with `/scratch/work/probe-loop.py`
   pointed at a name list).
2. **The txt gate still fails on a clean HEAD** — `601_fillable_admission_form`,
   `Account_Opening_Form_Fillable_filled`, `checkbox-acroform-08`, all `population ... shrank` with
   the verdicts still passing. Proven pre-existing this run by stashing the change and re-running:
   identical rows. It is BLOCKERS.md #6 and it is still open.
3. `pending.py` reads 216: 156 closeable by a patch, 54 blocked on a Google measurement, 27 with no
   verdict.

## Two tool defects found and not yet fixed

* `probe-docx.sh` fails every document after a killed run: the throwaway publish worktree at
  `/scratch/work/p2w/probe-docx/.pub` is left registered and `git worktree add` refuses the path for
  ever. It cost this run 74 failures in one call. The driver now clears it (`git worktree remove
  --force` + `prune`) before each document; the script itself should do that on entry.
* `probe-docx.sh` treats "nothing to commit for probe-docx/<name>-<hash>.docx" as a failure, so a
  document whose bytes were already published cannot be re-measured. It should reuse the published
  file instead.

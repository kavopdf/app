# The restamp is 15 minutes, not 25. The guarded patch buys 2 documents and adds 30 failing check-instances.

**30 Nov 2026, fixer slot 20:02-21:32. Engine measured: `072b500a4f61de28` (HEAD + `ROW-BORDER-PAIR-GUARDED-30NOV.patch`,
DocxWriter.java only, 80 insertions).**

## 1. The blocker was never the restamp. It is the gate's third leg.

The previous run left `ROW-BORDER-PAIR-GUARDED-30NOV.patch` on the shelf because "landing costs 214 Google renders,
not 129" and it had 25 minutes left. **The 214 renders cost 13 minutes 50 seconds of wall clock**, measured this run:

| step | what | wall |
|:--|:--|--:|
| publish 214 `.docx` as release assets (`gh release create`) | 214 files, 8 KB each | **49 s** |
| `GOOGLEDRIVE_UPLOAD_FROM_URL` + convert to a Google Doc, 214 concurrent | 214/214 ok | **229 s** |
| export to PDF, first 107 | 107/107 ok | **104 s** |
| export to PDF, second 107 | 107/107 ok | **85 s** |
| total Drive round trip | | **7 min 47 s** |

`gh-to-drive.py`'s route works exactly as its docstring claims, and it is far faster than the blocker note assumed:
**1.05 s/document** for upload+convert (12 documents in 12.6 s at 12 concurrent), so the 214 is bounded by the release
publish and the export, not by the upload. There is no `s3key` problem on this path and no probe-branch problem.

Local scoring (`gvbatch.py --jobs 8`) is the slow half: **~4.0 s/document**, 214 documents in about 19 minutes across
five slices. **The whole restamp is ~27 minutes of wall clock**, and 21 of those are CPU on this pod, not API.

## 2. What the patch actually does, on the whole corpus, in Google

| | before `f4ce54f257d15f1c` | after `072b500a4f61de28` |
|:--|--:|--:|
| documents clean, every applicable check | **48** | **50** |
| documents that left the clean set | - | **0** |
| failing check-instances | **515** | **545** |

The two documents that became clean are the two the 30 Nov A/B predicted, to the check:

* `303_discharge_summary` 46/47 -> **47/47**
* `342_packing_list` 46/47 -> **47/47**

**And it is not free.** 30 more check-instances fail on the new engine, and they are not noise in a reshuffle - five
documents newly fail a check they passed, twice over:

| check | before | after |
|:--|--:|--:|
| `01_page_count` | 0 | **5** |
| `55_orientation_mix` | 0 | **5** |
| `32_stroke_lines` | 4 | 9 |
| `04_chars_missing` | 54 | 57 |
| `60_text_column_right_edge` | 48 | 51 |
| `45_char_accuracy` | 33 | 36 |
| `17_matched_runs` | 26 | 29 |
| `13_text_colours`, `26_text_overlap`, `27_text_off_page`, `44_header_footer`, `63_table_rows` | | +1 each |
| `43_within_10pt_x` | 13 | 12 |
| `14_filled_shapes` | 1 | 0 |

`01_page_count` and `55_orientation_mix` going 0 -> 5 is the finding that matters. **A patch that adds five pages to
five documents and flips five documents' orientation mix is a patch that moved a row border into a pagination
boundary.** Two clean documents do not pay for that, and it is exactly what "no document gets worse" is meant to
catch. `regress.py --check`'s docx content leg PASSED on this engine ("no document got worse, and no new one joined
the debt") because that leg reads `benchmarks/RANKING.csv`, the **LibreOffice** table - it does not read the Google
store at all. So the gate as it stands cannot see this. That is a gate defect, not a patch defect, and it is worth
more than the two documents.

## 3. The gate could not be satisfied, and the reason is one empty directory

`regress.py --check` on the patched tree refused on the stamp, as expected:

```
ENGINE CHANGED (docx): table measured on f4ce54f257d15f1c, the tree is 072b500a4f61de28
ENGINE CHANGED (txt):  table measured on 94a1bbbf417eb7d0, the tree is f040162ec897c9ce
docx: no document got worse, and no new one joined the debt
```

`regress.py --stamp` refuses until the table was measured on this engine. **The producer of that table exists now and
its name is `rank.py`** - the 29 Nov blocker said "either the script that writes benchmarks/RANKING.csv ... or a
ruling", and the script was written. It runs in 1.3 s and refuses in one line:

```
rank.py: engine docx 072b500a4f61de28, expecting 212 document(s), 1 exempt
REFUSED: no per-document measurement in /scratch/work/p2w/dist2 - nothing has been measured on this tree
         run: python3 benchmarks/p2w.py --budget 250 (repeat until it prints measured N/N, remaining 0)
```

`/scratch/work/p2w/dist2` is **empty** on a fix pod. `benchmarks/p2w.py` fills it with LibreOffice renders of the
converted corpus and `rank.py` scores those. That is a third full-corpus pass (~20-30 min) on top of the Google one,
inside a 90-minute slot that also has to build and convert. **The gate's third leg has a producer and still no
producer a fix slot can afford** - which is a different, and much narrower, blocker than the one recorded on 29 Nov.

**What would settle it:** either `p2w.py --budget` is folded into `corpus-slice.py` so the LibreOffice table is built
alongside the conversion it already does (one pass, not two), or the ruling the 29 Nov row asks for is made - the docx
stamp is earned from the converted corpus plus the two content legs, and the Google store is the measurement of record.

## 4. What was reverted, and why

The engine change was reverted and the verdict store restored to `f4ce54f257d15f1c` before the slot ended. Not because
the patch is unproven - it is now proven on 209 documents in Google - but because **it adds 30 failing check-instances,
five of them on checks that were at zero**, and no gate in this repository can price that. A tree left dirty with a
store stamped by an engine the tree does not contain is worse than either outcome.

**Next run should not re-measure the restamp rate. It is measured: 27 minutes.** It should find out what
`ROW-BORDER-PAIR-GUARDED-30NOV.patch` does to the pagination of the five documents that newly fail `01_page_count`,
because that is the only thing between this patch and a commit.

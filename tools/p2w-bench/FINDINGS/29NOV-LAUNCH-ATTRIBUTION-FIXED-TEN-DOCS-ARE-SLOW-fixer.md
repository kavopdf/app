# A launch that never ran is no longer charged to the document - and the ten documents are slow, not fast

**29 Nov 2026 · relay fixer slot 21:11 IST · instrument only, no engine change, 0 documents moved**

## What I believed

The 19:22 finding measured the ten documents that stop `rank.py` from publishing and concluded they
"render in 7-9 s by hand and 6 of 6 in one 9 s batch - the failure is the launch, not the paper", and
predicted that running `prerender()` with a forced fresh profile would produce 10 of 10 in under 15 s.

## What I measured

**Both halves of that are wrong on this pod, and the second half is wrong in the other direction.**

1. **The batch does not finish.** One plain `soffice --convert-to pdf` on the ten `.docx` (fresh
   profile, no warm launch, 200 s ceiling) **timed out at 200 s** with no exit. Ten documents in one
   launch is not 9 s here.
2. **Individually they are 13-65 s, and three exceed a minute.** `p2w.soffice_pdf` per document, each
   with its own deadline:

   | document | rendered in | PDF |
   |:--|--:|--:|
   | `041122-Account_Opening_Form` | > 60 s (no render in 60 s) | none |
   | `324_loan_amortisation_schedule` | > 60 s alone; 58 s in the earlier probe | 72 614 B |
   | `412_page_labels_roman` | 14.6 s | 23 520 B |
   | `Account_Opening_Form_Fillable_filled` | > 60 s (no render in 60 s) | none |
   | `Prakashan_Print_Fidelity_Handbook` | 34.6 s | 1 347 226 B |
   | `bank-statement-5-pages` | 17.8 s | 70 881 B |
   | `gst-invoice-multipage-item-table` | 17.0 s | 61 885 B |
   | `landscape-page-inside-portrait-document` | 13.2 s | 88 965 B |
   | `table-across-page-break-repeated-header` | 14.3 s | 63 715 B |
   | `very-long-single-column-table` | 15.9 s | 60 348 B |

   **The sum is ~300 s, so the ten do not fit in one `p2w.py --budget 250` call at all.** They fit
   across calls because each render is cached - which is exactly why the retire rule matters.

3. **A whole `prerender()` pass over the ten, 250 s, from a clean `pre/`: 3 of 10 rendered**, one
   document charged, six never given a launch because the budget was spent. Identical before and
   after the fix below, because that run's charge was a real one (17 s of conversion with 90 s
   granted, process exited, nothing written).

## What I changed, and the measurement that says it is right

`prerender()` charged a document when `time.time() - t_one >= SOFFICE_MIN_LAUNCH_S`, and `t_one` is
stamped **before** `soffice_pdf()` calls `_soffice_warm()`. Warm-up time, the profile sweep, and the
fresh-profile recursion therefore counted as the document's own time, so a conversion that was never
given a second could be charged a failure, and two of those retire it in `PRE/.soffice-fail` forever.

`benchmarks/p2w.py` now records, per output path, what the **conversion** was granted and how long it
actually ran (both measured after the warm-up, and the best attempt in a call decides rather than the
last), and `prerender()` charges only when both are at least `SOFFICE_MIN_LAUNCH_S`. Otherwise it
logs "that is the launch, not the document" and records nothing.

Deterministic probe, `probe_launch.py`, a stub in place of soffice that exits 0 and writes no PDF:

| scenario | before | after |
|:--|--:|--:|
| warm-up 9 s, conversion 2 s, budget 12 s (spent budget) | 0 charged | 0 charged |
| warm-up 2 s, conversion **0.2 s**, budget 30 s (launch never ran) | **1 charged** | **0** |
| warm-up 2 s, conversion **20 s**, budget 60 s (real no-render) | 1 charged | **1** (control) |

The middle row is the defect: the renderer never ran and the document paid for it. The third row is
the control: a conversion that really did run its window and wrote nothing is still charged, so the
ledger keeps its meaning.

## The gate could not run, and that is the next run's first job

`regress.py --check` does not finish: it calls `corpus-slice.py --budget 240`, and the corpus is 194
documents short on a cold pod, so the check sits inside a 40-minute corpus build. I batched its 214
`git show` calls into one `git cat-file --batch` (4 m 45 s → 16.5 s, verified against 8 sampled
blobs and against the 515 failing check-instances the report quotes), but the corpus build is the
real cost and it is outside that function.

**Measured, and it is the fix for the next run:** `ConvertAll` takes a directory of symlinked PDFs
and reuses one JVM - **10 documents in 90 s, 0 failed** - while `corpus-slice.py` pays a JVM start per
document. 194 documents at 9 s each is ~29 minutes of one `ConvertAll` and ~8 minutes across four
shards; the current slicer gets through 7 per 240 s slice. That, not another class, is what stands
between this repository and a gate that can be earned.

## What would prove this wrong

A `prerender()` call in which every charge at the retire branch is preceded by a launch that was
granted its full `PER_DOC` and ran for it. If those are the only charges that occur on a real corpus
pass, the attribution fix changes nothing in practice - it is then a guard against a case that has
not been observed since `SOFFICE_MIN_LAUNCH_S` landed, and the corpus-completion problem above is the
whole of the work.

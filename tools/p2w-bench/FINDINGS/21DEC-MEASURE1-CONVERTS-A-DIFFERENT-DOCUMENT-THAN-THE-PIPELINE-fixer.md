# RETRACTED, AND WHAT THE RETRACTION FOUND: `measure1.py` does not convert the document the pipeline converts

**Date.** 2026-12-21
**Status of the first finding in this file.** **RETRACTED.** The claim "RANKING.csv does not reproduce
for four of eight documents" is false, and this run made it and then disproved it. The section after
this one is the retraction; the section after *that* is what the disproof actually found, which is a
defect in a tool the pipeline uses for engine bisects.

---

## 1. The retraction, with the measurement that forced it

The first version of this file compared `RANKING.csv` against `measure1.py` and reported that four
documents did not reproduce, e.g. `322_mutual_fund_factsheet` 7.04 -> 0.00. That comparison was
invalid, and the check that invalidates it is this: **score the pipeline's own cached `.docx` with
the pipeline's own scoring function, and compare it to `RANKING.csv`.**

```
python3 -c "import sys; sys.path.insert(0,'benchmarks'); import p2w; \
            print(p2w.measure_doc('/scratch/work/p2w/corpus/322_mutual_fund_factsheet.pdf', \
                  p2w.DOCX+'/322_mutual_fund_factsheet.docx'))"
```

| document | RANKING.csv share5 | **cached `.docx`, `p2w.measure_doc`** | cached `word/document.xml` | manifest at HEAD |
|---|---|---|---|---|
| `322_mutual_fund_factsheet` | 7.04 | **7.04** | `9cff75fae04cc348` | `9cff75fae04cc348` |
| `600_reviewed_invoice_with_annotations` | 38.53 | **38.53** | `9b2893d1b5d7be93` | `9b2893d1b5d7be93` |
| `80_gstin_pan_cin_ifsc_table` | 5.41 | **5.41** | `14f2a3b99c28c8cb` | `14f2a3b99c28c8cb` |

`RANKING.csv` reproduces **exactly**, from the cached document, through the pipeline's own scoring
function. It is not stale. `pending.py` is not handing out clean documents. The `DOCX-HASHES.json`
correspondence table in §3b of the first version is withdrawn with it.

**The error was mine, and the control that caught it was the one I ran last, not first.** I had
already run the "rebuild HEAD and compare" control and concluded the win was stale-table noise. That
control was not enough, because both legs of it went through the same suspect tool. The control that
decides is the one that removes the suspect tool entirely - score the bytes the pipeline itself
holds. That check takes one command and should have been step one.

## 2. What the disproof actually found

The suspect tool is `tools/p2w-bench/measure1.py`, which converts the PDF with the engine as built
and then scores it. For `322_mutual_fund_factsheet`, on the engine in the tree, there are **three
different `word/document.xml` hashes** for what is supposed to be one document:

| producer | `word/document.xml` | share5 |
|---|---|---|
| the committed manifest (`DOCX-HASHES.json` at HEAD) and the pipeline's cache | `9cff75fae04cc348` | **7.04** |
| `measure1.py`, run 1 (this run, engine 252ba4ee) | `b8552d3b1cd408d3` | - |
| `measure1.py`, run 2 (this run, engine 52aee07e, HEAD) | `65580dffb2d741e2` | **0.00** |

So `measure1.py` emits a **different document** from the one the pipeline converts and scores, and
on this document that difference is worth **7.04 of share5** - the whole number. Its 0.00 is not a
better measurement of the same document; it is a measurement of a different one.

This matters beyond this run because `measure1.py` is the tool the pipeline uses to bisect the
engine history: its own header says it exists so a run can "convert one PDF with the tree as it
stands, score it against its source, print the number, and stop". Every bisect conclusion drawn
with it on a document whose conversion is sensitive is suspect, including the byte-manifest argument
in `FINDINGS/20DEC-ROW2-80_gstin_pan_cin_ifsc_table-...-agent.md`.

**Why the two paths differ is not established by this run, and I will not guess.** The candidates,
each a one-command check for the next run:

1. `measure1.py` symlinks only the PDF (and its `.ocr.json` sidecar) into its own input directory.
   `corpus-convert.py` may present a different directory, and if any engine path keys off the input
   directory name or its contents the output can differ. This is the same class of bug
   `measure1.py`'s own header records for the sidecar - it already found one instance of "this tool
   did not give the engine the same input the pipeline gives it".
2. `ConvertAll` may be non-deterministic per invocation (a timestamp, a generated id, or an
   iteration order inside `word/document.xml`).
3. `measure1.py` passes no layout flags unless `P2W_JAVA_OPTS` is set; `corpus-convert.py` passes
   the flags the cache is keyed on. `ENGINE-FLAGS.md` and `regress.py:132-157` both record that a
   flag is invisible to a sources-only fingerprint, so a flag difference would look exactly like
   this.

**The decisive test** is to convert the same PDF twice through `corpus-convert.py`'s own path and
diff the two `word/document.xml`; if they differ, it is (2) and the engine is non-deterministic. If
they agree, run `measure1.py` twice and diff against them, which separates (1) from (3). That is
cheap and it is the first thing the next run should do.

## 3. What this run's attempt-4 numbers are worth

Attempt 4 on `regression:80_gstin_pan_cin_ifsc_table` was measured with `measure1.py`, so its
per-document before/after figures inherit this defect and must be treated as **unverified**, not as
findings. What survives, because it does not depend on `measure1.py`:

* `80_gstin_pan_cin_ifsc_table`'s `word/document.xml` is `14f2a3b99c28c8cb` at HEAD and after the
  change, and it scores 5.41 both ways - so the row is unchanged by the arm. The arm is not this
  row's lever. That conclusion used the manifest and `p2w.measure_doc` on the cache, not
  `measure1.py`.
* `regress.py --check` prints PASS on the reverted tree, full corpus, both legs.

The 18-document blast radius and the "4 better / 2 worse" table in the attempt record are
`measure1.py` output and are marked unverified there.

## 4. One line

`RANKING.csv` is correct and reproduces exactly from the pipeline's cached `.docx`; `measure1.py`
emits a different document from the one the pipeline converts, worth 7.04 of share5 on
`322_mutual_fund_factsheet`, and it is the tool the pipeline bisects the engine with.

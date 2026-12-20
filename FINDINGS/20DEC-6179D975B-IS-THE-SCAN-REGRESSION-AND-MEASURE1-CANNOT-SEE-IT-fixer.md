# `6179d975b` is the commit that costs the four scans their 0.06-0.35 share5, and the construct is `<w:vanish/>`

**Measured 20 Dec 2026 by a sub-agent on this run's slot, two builds, four documents, each number
produced twice and byte-identical both times. Engine in the tree `52aee07e3fb0f26f`.**

## The answer

| document | committed `RANKING.csv` | parent of `6179d975b` | `6179d975b` | HEAD |
|---|---:|---:|---:|---:|
| `hand-note-ruled-01` | 13.88 | **13.88** | 14.23 (+0.35) | 14.23 |
| `scan-form-clean-05` | 1.06 | **1.06** | 1.39 (+0.33) | 1.39 |
| `scan-form-shadow-06` | 0.84 | **0.84** | 0.90 (+0.06) | 0.90 |
| `scan-tilted-08` | 0.17 | **0.17** | 0.23 (+0.06) | 0.23 |

The parent build reproduces the four committed rows **to the digit**. The rise happens at
`6179d975b` itself, and HEAD is identical to it, so nothing later moved them. That commit's own
message claims eight documents CLEAN and `regress.py --check` PASS with 8 of 244 `.docx` moved; the
four above are the ones it moved the other way, and the commit message does not mention them.

## The construct, and why it moves the ink

The only difference in the emitted `word/document.xml` between the two builds is the added
`<w:vanish/>` on the OCR transcript runs - counts per document 0 -> 6 / 21 / 6 / 14. Text content,
paragraph structure, page count and `median_pt` are unchanged. `p90_pt` and `max_pt` grow by 0.5-1.0 pt
(`scan-form-shadow-06` p90 8.64 -> 9.12, max 27.84 -> 28.80), so a small tail of the scan's ink crosses
the 5 pt threshold. **The transcript is hidden but its runs still occupy the layout**, and that is what
nudges the scan.

This is the `no construct Google ignores` rule read from the other side: `w:vanish` hides a run from
the reader and does not remove it from the flow. The fix is not to withdraw the transcript - it made
eight scans clean - but to take its layout cost out of the flow as well as its ink, or to land it
knowing these four. That is a design question for a run with a build in hand, and it is named here
rather than attempted at the end of a slot.

## The instrument defect this bisect found, which is worth more than the four scans

**`measure1.py` cannot answer an OCR question, and answers it wrongly.** It symlinks only the PDF into
its scratch input directory, while `ConvertAll.sidecarHook()` looks for `<name>.ocr.json` beside the
PDF; the real pipeline (`corpus-convert.py`) symlinks the sidecar in too. Without the sidecar the scan
converts with no text layer, so the commit's change is invisible:

    measure1.py, parent build    14.23 / 1.39 / 0.90 / 0.23
    measure1.py, 6179d975b build 14.23 / 1.39 / 0.90 / 0.23    <- "no difference, commit innocent"

That is a **false negative on every bisect that touches the eight image-only scans**. The table above
was produced the pipeline's way, with the sidecar present in the shard, and scored with
`benchmarks/p2w.py::measure_doc`. `measure1.py` should copy the sidecar when one exists; until it
does, no bisect of an OCR-related commit can be trusted to it.

## What would prove this wrong

Build `6179d975b^` and `6179d975b`, convert the four scans **with their `.ocr.json` sidecars present**,
and find either build giving the other build's numbers. Or find a second difference in the emitted
`word/document.xml` beyond the `<w:vanish/>` runs - the diff was checked line by line and there is none.

## Exact commands

    git worktree add --detach /scratch/work/W_parent 6179d975b^
    git worktree add --detach /scratch/work/W_commit 6179d975b
    # per worktree: javac stubs, then the engine + ConvertAll into out/, with libs copied in
    # then, per document: shard = symlink to <doc>.pdf + <doc>.ocr.json
    java -cp "out:libs/aar/classes.jar:libs/aar/assets:libs/bcprov.jar:libs/bcpkix.jar:libs/bcutil.jar" \
         ConvertAll <shard> <outdir>          # cwd tools/engine-verify
    # then benchmarks/p2w.py::measure_doc(<pdf>, <docx>) for the share5

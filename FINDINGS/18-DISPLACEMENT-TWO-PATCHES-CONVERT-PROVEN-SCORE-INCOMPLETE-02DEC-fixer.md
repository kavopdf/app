# Two Google-proven `18_displacement` patches reach the corpus output; the slot ended before the score

**02 Dec 2026 · fixer slot 02:18– IST · HEAD `ec2f2d29` · patched working tree engine `3ee9ea38920b2eca`**

Nothing was committed. The engine change is reverted and the tree is clean. What this run produced is a
**measurement that a twice-failing step now works**, and the exact remaining cost.

## 1. The two patches, both apply cleanly at HEAD

| patch | `git apply --check` | what it does | Google proof carried by the patch |
|:--|:--|:--|:--|
| `tools/p2w-bench/patches/18-displacement-PGMAR-TOP-GUARDED-AGAINST-DOUBLING-26NOV.patch` | **clean** | carries the page-top gap in `w:pgMar w:top` and subtracts it from each page-first paragraph's `w:before` | 412_page_labels_roman 40/42→**42/42**, 416_many_tiny_pages 40/42→**42/42**; LO 212/212 byte-identical |
| `tools/p2w-bench/patches/18-displacement-SINGLE-LINE-CELL-BOX-HALF-ROW-02DEC.patch` | **clean** | a single-line cell takes half the row as its `w:line` box | 74_balance_sheet 41/42→**42/42** in Google |

Both were applied together; `git diff --stat` = 160 insertions in `DocxWriter.java`, one file.

## 2. The 02 Dec "the build cannot see the working tree" finding does NOT reproduce on `corpus-convert.py`

`FINDINGS/CORPUS-BUILDS-FROM-COMMITTED-TREE-NOT-WORKING-TREE-02DEC-fixer.md` concluded that an
uncommitted `app/` change is converted by the old engine and stamped with the new id. On this run the
opposite is measured, and the reason is which tool was used:

    bash tools/p2w-bench/build-engine.sh        # compiles the WORKING TREE into tools/engine-verify/out (34 s)
    python3 tools/p2w-bench/corpus-convert.py --status
      engine : 3ee9ea38920b2eca                # the PATCHED working-tree fingerprint
    python3 tools/p2w-bench/corpus-convert.py --ensure -j 8 -q
      214 converted in 1.0 min (8 workers) - cached for engine 3ee9ea38920b2eca

`corpus-convert.py` runs from `WORK = tools/engine-verify` with classpath `out:...` — the same `out/`
that `build-engine.sh` writes from the working tree. There is no `git` copy in that path. The 02 Dec
finding's `/scratch/work/p2w/repo/...` copy belongs to a different driver (`p2w.py`/`corpus-slice.py`).

## 3. The proof that was missing last time — and it now passes

Last run's failure was 0 of 214 outputs naming the new font. This run asked the same question of the
new construct, before spending a score:

    python3 -c "... re.findall(r'w:pgMar[^/]*?w:top=\"(-?\d+)\"', document.xml) ..."
      docs with nonzero pgMar top: 208 of 214

    412_page_labels_roman              w:pgMar w:top="1227"
    416_many_tiny_pages                w:pgMar w:top="1790"
    74_balance_sheet_indented_subitems w:pgMar w:top="1190"

The patch is in the bytes. The six documents without it are the ones whose page-top gap is zero.

## 4. Where the slot ended, exactly

    scored 199 of 213   (score-slice.py, 4 slices, ~25 min at ~50 documents per 5-minute slice)
    rank.py             REFUSED: "measured 199 document(s), the corpus expects 212"

No stamp, therefore no commit: the gate would refuse an engine change whose table was not earned on it,
which is the rule this repository paid for on 01 Dec. Reverted.

## 5. The cost of the next run, measured

| step | measured this run |
|:--|:--|
| `build-engine.sh` | 34 s |
| `corpus-convert.py --ensure -j 8` | 63 s for 214 |
| `score-slice.py` | ~50 documents per 5 min → **~21 min for 213** |
| the pgMar grep that proves the build | 1 s |

So the whole landing sequence is about **25 minutes** of compute plus `rank.py` → `txt_rank.py` →
`regress.py --stamp` → commit. A slot that starts the build by minute 20 finishes with room to spare. The
25 minutes spent here on pod-prep and the two patch hunts is what ate it.

## What would overturn this

A run that applies the same two patches, rebuilds, greps `w:pgMar w:top` on 412/416/74 and gets **0** —
i.e. the 02 Dec finding reproducing. It did not happen once here, with the exact commands above.

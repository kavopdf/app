# 19 DEC (relay) — THE CORPUS CACHE IS NOT THE TREE'S BINARY, AND THE STALENESS GATE THAT SHOULD CATCH IT READS A CLOCK

**Stage A. Google 3 refused, LibreOffice 0 refused at the start of this run, per `gverify.py --report`.**
The only legal row is `[page-count]`. This run measured two things and changed two tools. No engine
change landed, because the arm was refuted and because the control it would be judged against turned
out not to be rebuildable.

## 1. What was measured, in the order it was measured

    gverify.py --report   -> 13 pass every check offered | 228 fail at least one | 3 refused (page count)
    pending.py            -> 201 rows; the gate says only 00_page_count may be taken
    the three refusals    -> 041122-Account_Opening_Form (renders 12, source 9)
                             Account_Opening_Form_Fillable_filled (12, 9)
                             Prakashan_Print_Fidelity_Handbook (11, 10)

Published this build's own bytes as release `relay19dec-r19b` and measured them with `gpage.py`
(suffix `r19b`, one Drive round trip per document): **12 / 12 / 11**. The store's numbers reproduce
from the cache. That is the control.

## 2. The defect: the same source, two different documents

A clean build of HEAD's source, converted by the same `ConvertAll` and the same JVM, emits different
bytes than the cache holds:

    document                                 cache (store measured these)   direct build
    041122-Account_Opening_Form              d12d7f1422ef  (Google 12)      50ae43c7cf52  (Google 14)
    Account_Opening_Form_Fillable_filled     393ddb21f00c  (Google 12)      fe6211aab22a  (Google 14)
    Prakashan_Print_Fidelity_Handbook        baecc2c84ceb  (Google 11)      4b53d82650a6  (Google 19)

The Google counts in the right-hand column are not a quotation: `arm-podhead-18dec-relay` is the
relay's own HEAD build, `gpage.py` measured it at 14 / 14 / 19 on two independent Drive names, and
this run reproduced the same 14 / 14 / 19 from release `arm19dec-nowrap` (whose assets were built by
this pod from HEAD's source). So two builds of one source disagree, and the store is measured on one
of them.

`cache-vs-build.py --all` puts a number on the spread: **187 of 244 cached `.docx` rebuild to the
bytes in the cache, 57 do not.** Its own instrument (`ConvertOne` against the cache) is now in
question too — see §4 — so 57 is a spread, not a verdict on 57 documents.

## 3. Why the gate never caught it: it reads mtimes, and a clone resets them

    build-engine.sh   skip the compile when `find app/src/main/java -name '*.java' -newer out/ConvertAll.class` is empty
    corpus-convert.py engine_classes_stale(): newest .java mtime < newest .class mtime

A fresh clone stamps every source with the time it was checked out. On a warm pod, classes left by the
previous run's ARM can be *newer* than that, so the sources read older than the classes, the compile is
skipped, and the corpus is converted by the arm's binary while `corpus-convert.py` writes the stamp for
THIS tree's source hash. The per-document cache keys (`.keys/<stem>.json`) record the same source hash,
so they cannot tell an arm's binary from HEAD's either — a `--force` conversion re-converts with the
same wrong classes and rewrites the same wrong bytes.

## 4. What was landed

**`tools/p2w-bench/build-engine.sh`** now decides staleness from a CONTENT fingerprint of the engine
sources (`app/src/main/java`, `ConvertAll.java`, `ConvertOne.java`, `stubs/`), written to
`out/.engine-src.fp` after a successful compile. Same fingerprint -> skip; different or missing ->
compile, whatever the mtimes say. Verified this run: first call compiles (7 s), second call skips, a
content edit compiles, the revert compiles again, a bare `touch` correctly skips.

**`tools/p2w-bench/corpus-convert.py`**: `ensure_engine_built()` no longer keeps its own mtime copy of
the same question — it calls `build-engine.sh` and trusts it. One question, one owner.

**An engine arm, measured and refuted.** `w:noWrap` on every table cell whose recorded text size is
below 2.5 pt — 92 such cells corpus-wide, all of them in the two Account forms. The premise was sound:
Google lays a 1 pt truncated copy in a 22.8 pt trailing column as 8-9 lines of 2.7 pt each, a
`cantSplit` row grows, and the FORM NO.60 table spills (rows 17-21 declared 29.1/41.0/41.0/40.8 pt, laid
52/73/58/57 pt). Measured on all three refused documents with `gpage.py` (suffix `anw1`): **14 / 14 / 19
before and after**. The construct changes the bytes and moves no page. Reverted; the engine is at HEAD.

## 5. What is NOT established, and must not be quoted as if it were

* **Which build the app ships.** `corpus-convert.py`'s own path (a shard of symlinks, `ConvertAll`,
  `cwd=tools/engine-verify`, `DEFAULT_CP`) produces the cache bytes; a direct `ConvertAll` on a
  directory of copies, and `ConvertOne`, produce the other set. Both were run this run, both with the
  same `out/` classes. The difference is NOT the symlink (tested), NOT `P2W_PROPS` (unset), and NOT the
  JDK (`java_bin()` resolves to `.p2w-jdk`). It is unresolved, and until it is resolved no page-count
  control is trustworthy: the two candidate controls are 12 and 14 pages for a 9-page source.
* **The clean count.** 13 of 244 pass every check offered. That is a fact about the cached bytes.
  Whether it is a fact about the tree's binary depends on §5's first bullet.
* **57 of 244.** `cache-vs-build.py` compares against the cache using `ConvertOne`, which calls
  `classifyHeadings` where `ConvertAll` may not, so some of the 57 may be the tool. It needs the same
  audit the cache needs.

## 6. What the next run should do first

1. Establish which conversion path the app's own build uses, and make `corpus-convert.py` use exactly
   that path. Until then every number in the store is about an unnamed binary.
2. Only then re-measure the three page-count refusals in Google. If the control is the 14/14/19 build,
   the surplus is 5/5/9 sheets and the arms that were "measured" against 12/12/11 were judged against a
   different document.
3. The FORM NO.60 mechanism in §4 is real and remains open: a 1 pt truncated copy in a 22.8 pt column,
   wrapped by Google, growing a `cantSplit` row. `w:noWrap` is refuted; the next form should be about
   the cell's CONTENT (why a truncated copy of the description is written into a rule sliver at all),
   not about its wrapping.

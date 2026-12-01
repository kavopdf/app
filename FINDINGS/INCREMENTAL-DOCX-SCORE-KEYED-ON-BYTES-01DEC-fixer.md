# The docx store is keyed on the document's bytes, not on the engine commit

**01 Dec 2026 · fixer run · `benchmarks/p2w.py` only, no change under `app/`**

## The wall this removes

Every engine change has cost a full re-measurement before it could be committed, whatever it changed:

- `benchmarks/p2w.py:1682` built its work list as *"the document has no `DIST/<doc>.json`"*;
- `benchmarks/p2w.py:1599-1602` answered an engine move with `rm -rf DOCX DIST PRE`.

Between them the store had exactly two states - **all 214 results destroyed, or all 214 trusted**. A one-line
change to one Java method that alters one document's bytes therefore cost 10 min of conversion plus the whole
score before `regress.py --check` would speak. That is most of a slot, and it is the recorded reason at least
five runs threw away measured, safe patches (`LAST-MESSAGE.md`, 30 Nov and 01 Dec).

## The change

A stored score is now keyed on **what it is a score of**, three inputs:

| input | how | why that quantity |
|:--|:--|:--|
| the `.docx` | sha256 over `(entry name, entry bytes)` for every zip part, sorted | a rebuild rewrites every zip entry's wall clock while the parts inside are byte-identical |
| the source PDF | sha256 of the file | `corpus-fetch.sh` re-unpacks with `unzip -o` |
| the instrument | sha256 of `p2w.py`'s own bytes + `INSTRUMENT_MODE` + the `soffice` size:mtime stamp | a change to `position()`/`invention()`/`COLOUR_TOL` is a different measurement of the same bytes, and every page is scored against a PDF that `soffice` made |

`_reusable(doc)` replaces "the file exists" in the work list and in the per-document skip; the engine-move
branch now logs instead of deleting. A result written before this change carries no key and is therefore not
reusable - the honest answer, and it costs one full pass, once.

`P2W_CHANGED_ONLY`'s manifest is no longer an input. `corpus-changed.py` hashes `word/document.xml` only,
while `DocxWriter.java:754-762` writes seven parts, so the manifest could report "unchanged" for a document
whose `styles.xml` moved - a filter that can only remove work, and can therefore skip a document that really
moved.

## Measured, before and after

**1. The instrument does not change the number.** The same 14 documents were scored by HEAD and by the patched
file, on the same converted corpus and the same engine `2d7332b4`:

| | HEAD | patched |
|:--|--:|--:|
| documents scored | 14 | 14 |
| `share5` differing | - | **0 of 14** |
| results carrying a key | 0 | 14 |

**2. A stale result is now re-measured, and a current one is not.** That is the behaviour `todo` gained; it is
the property the next section exercises end to end.

**3. `regress.py --check` PASS** with the patched file: no document worse in either format, no new construct
Google ignores, the table still matches this engine.

## What is NOT measured here

The end-to-end saving is exercised by the engine change committed alongside this file: the annotation patch
rebuilds all 214 `.docx`, and the score pass that follows reuses every document whose bytes did not move. The
count of documents re-scored in that pass is the measurement of the saving, and it is in this run's report.

## Falsifier

If a document whose `.docx` bytes are unchanged is re-measured, `_docx_key` is not stable across a rebuild and
the patch buys nothing. If a document whose `.docx` bytes changed is *reused*, the key is not being read and
the patch is dangerous - `RANKING.csv` would publish an old number under a new engine id. The second is
checked by diffing the per-document zip-entry hashes across the rebuild, and the score pass's own log line
("measured N of 213") is the first.

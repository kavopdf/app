# regress.py: the HEAD_STALE loop called two different rows the same thing, and the OWNERSHIP 4t allowance could never fire for a document a change moved

**29 Dec 2026 · fixer slot 16:19 IST · Stage D** (Stage C open: Google clean 36 of 244,
LibreOffice 77, refused 0/0 both; gate snapshot CLEAR).

## The defect

`docx_regressions()` builds `g_before` from HEAD's committed `benchmarks/gverify/*.json`, then
pops every `HEAD_STALE` row out of it:

    regress.py:1613  for _d in sorted(HEAD_STALE):
    regress.py:1618      g_before.pop(_d, None)

`HEAD_STALE` is filled at `regress.py:1018` by `_verdict_on_this_build(name, d)`, which compares the
stored record's `docxml` with the `word/document.xml` **this build** emits. So a row enters
`HEAD_STALE` whenever the document's bytes moved - i.e. for exactly the documents an engine change
alters.

And the LibreOffice allowance, the rule OWNERSHIP 4t states, reads:

    regress.py:1757  for _it in worse:
    regress.py:1758      _d, _b, _c = _it[0], _it[1], _it[2]
    regress.py:1759      if _c is None or _d not in g_after or _d not in g_before:
    regress.py:1760          _kept.append(_it); continue

A popped row is `not in g_before`, so it is refused unconditionally and the comparison at :1762
(`if g_after[_d] < g_before[_d]`) can never be reached for it. Measured 29 Dec: attempt 60 cleared
410/413/414 in Google (40->42, 41->42, 41->42) and their LibreOffice share@5 rose; the gate could
not read the Google gain it had itself measured, and the two rises had to be carried in
DEBT-JUSTIFIED.json instead.

## What the loop could not tell apart

`HEAD_STALE` is filled for two different rows:

1. the stored verdict was taken on the bytes **HEAD's own engine emitted**, and this change moved
   them. HEAD's record IS the before - the before/after comparison this gate exists to make.
2. the stored verdict was taken on bytes **no engine emitted** (the 20 Dec
   `table-across-page-break-repeated-header` row: docxml 20c50434 in HEAD, emitted by nothing).
   That row has no before.

`benchmarks/DOCX-HASHES.json` at HEAD is the last landed build's own manifest of
`word/document.xml` shas, and it separates them: a stored row whose `docxml` equals the manifest
entry is a (1) row.

## The change

`tools/p2w-bench/regress.py` only:

* new `HEAD_STALE_DOCXML` (filled beside `HEAD_STALE` at :1018) carrying the full stored docxml;
* new `_head_manifest_docxml()` - `git show HEAD:benchmarks/DOCX-HASHES.json`;
* the NO BASELINE loop keeps a (1) row in `g_before` and prints `docx: BASELINE ...`; a (2) row is
  popped exactly as before and still prints `docx: NO BASELINE ...`.

Not a loosening: keeping a (1) row turns ON clauses that were blind to it - `_gbad_all` now sees a
moved document that fails MORE Google checks, `_net` now counts its gain - and the allowance fires
only when the same document's Google failing count FELL. `HEAD_DISP` is untouched (the 22 Dec
displacement clause is unchanged).

## Measured

Probe: one corpus document (410_form_xobject_reused) copied to a temp `DOCX_OUT` with
`word/document.xml` byte-modified, then `docx_regressions()` called against it.

| build | line printed for 410 | 410 in `g_before` at the allowance |
|---|---|---|
| HEAD (unpatched) | `docx: NO BASELINE 410_form_xobject_reused ... which this build does not emit` | no |
| patched | `docx: BASELINE 410_form_xobject_reused HEAD verdict is on document.xml 2dc4916a ...` | yes |
| patched, manifest stubbed to a wrong sha | `docx: NO BASELINE ...` | no |

`regress.py --check` on the clean tree: **PASS** (nothing moved, so the new branch is inert today).
`txt-gate/regress-txt-gate.sh`: **GATE PASSED**.

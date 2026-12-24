# The verdict named the tree's bytes, not the arm's — fixed in `collect()`

**24 Dec 2026 · fixer slot 21:10 IST · Stage D (pipeline) · engine `f909929be1cbc03c` unchanged**

## The defect, and where the 24 Dec finding left it

`FINDINGS/24DEC-THE-DOWNWARD-AUTO-BOX-LOSES-18-AND-COLLECT-STAMPS-AN-ARM-WITH-THE-TREES-DOCXML-24DEC-fixer.md`
recorded that `gverify.collect()` stamps a record's `docxml` from the **tree build**
(`_docxml_sha(name)` → `/scratch/work/p2w/out/<name>.docx`) even when `gcheck.py --build-from` uploaded
an **arm** `.docx`. It measured the consequence: 54 arm records read as current, and
`gverify.py --report` printed **31 clean** where the tree's own bytes were **28**. That run wrote
"Not fixed this run. The fix is one line in `collect()`".

A second sub-agent audit of the two files this run found the hole is wider than one line — **six**
places, all confirmed by quoted line:

| # | where | what it did | line (HEAD `f909929b`) |
|---|---|---|---|
| 1 | `collect()` → `verify_google.py --docx` | handed the 42 checks the **tree** docx | `gverify.py:736` `docx = os.path.join(OUT, name + ".docx")` |
| 2 | `collect()` → `d["docxml"]` | `_docxml_sha(name)` — tree | `gverify.py:843` |
| 3 | `collect()` → `rec = {...}` via `_write()` | no `docxml`, so `_write` refilled it from OUT | `gverify.py:863`, `1019-1024` |
| 4 | `collect()` refusal branch `_rec` | same refill from OUT | `gverify.py:808-811` |
| 5 | `_docxml_sha(name)` | hardcoded OUT path, cache keyed on `name` only | `gverify.py:279` |
| 6 | `gcheck.measure()` | passed only the exported **PDF** path; `build_from` never forwarded | `gcheck.py:150` |

## The change

* `gverify._docxml_sha(name, path=None)` — `path` names the docx the verdict is about; the cache key is
  the path too, so a named path can never answer with OUT's hash. Default call is unchanged.
* `gverify.collect(name, url, docx=None, docxml=None)` — both default to the corpus build, so every
  non-arm caller behaves exactly as before. The `docx` given is the one passed to `verify_google.py`
  and the one whose `word/document.xml` hash is written into `d["docxml"]`, `rec["docxml"]` and the
  refusal `_rec["docxml"]`.
* `gcheck.measure()` passes `docx=<build_from>/<stem>.docx` when `--build-from` is set, and under
  `--allow-foreign` passes `docxml=` the full 64-char hash of the in-memory asset bytes (new
  `_docxml_full`; the existing `_docxml` truncates to 16 and must not be mixed with the store's form).

## Measured

A real arm docx was built for `401_trifold_brochure` (`MERIDIAN`→`MERIDIAX` in `word/document.xml`),
rendered to PDF by soffice, and handed to the patched `collect()` with `docx=` that file:

    arm  docxml 74c312d1325a295c
    tree docxml 793a17943731dfa6
    record written  docxml = 74c312d1325a295c   <- the ARM's hash (before the fix: 793a17943731dfa6)

The store records touched by that test were restored from git (`git checkout -- benchmarks/`); the
store is back to the HEAD bytes, **Google 28 clean of 244, LibreOffice 74 of 244, 0 refused on both**.

`regress.py --check` → **PASS**, no document worse, no new debt, google-safe clean. The engine is
untouched (no document byte moved), so no re-stamp is owed.

## What is NOT fixed here

`collect_lo()` still renders the tree docx and stamps no `docxml` at all, so an arm run's LibreOffice
half is still the tree's bytes. That is a separate edit with a store-behaviour change for every
non-arm run, so it is left for its own attempt. `engine` is still `_engine_now()` (the tree
fingerprint), which is right for a property arm built from this tree and unverified for anything else.

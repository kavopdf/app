# Is the Google verification store current for the tree (engine 2adf93eb9e144e04)?

**Verdict: current, not stale.** Current by the repo's own byte-proof rule; the 30-clean Google
number may be reported for this tree; `truth.py`'s WARNING is a false alarm. Read-only audit of
`kavopdf/app` (clone HEAD `3b0d175d`; `regress.engine_fingerprint("docx")` = `2adf93eb9e144e04`).

## 1. gverify.py's currency rule — `_record_current`, tools/p2w-bench/gverify.py:414

Docstring, gverify.py:416-420: "Two ways to be current, and both are a measurement rather than a
policy: * the record's engine is the engine in the tree (the original rule, unchanged), or * the
record carries the `word/document.xml` hash it was measured on and the document this build emits
hashes to the same value."

Code, gverify.py:447-452 / 507-508: `was = d.get("docxml")`; if `was`, then `now = _docxml_sha(name)`;
`if now == was: return True`; else `mf = _manifest_docxml(name)` / `if mf: return mf == was`; then
`return _same_engine(d.get("engine"), _engine_now())`; a record with no `docxml` takes that last line.

`_docxml_sha` (gverify.py:270-295) = sha256 of `word/document.xml` in the `.docx` this build emits;
with no local build it falls back to `_manifest_docxml` (gverify.py:367-391), the hash in committed
`benchmarks/DOCX-HASHES.json`, trusted only if its `at` is at or after the newest `app/src` commit
(gverify.py:384) or that commit rewrote it (`_engine_commit_recorded_manifest`, gverify.py:336-365).

`--report`, gverify.py:1622-1627: `current against the engine in the tree (%s): google %d of %d` …
`of those, carrying the engine stamp itself: google %d of %d … (the rest are current because their
word/document.xml is the hash this build emits - the same document, not the same code)`.
gverify.py:1662: `CLEAN on google %d measured on THIS engine + %d carried from older engines = %d`.

## 2. truth.py's rule — tools/p2w-bench/truth.py:322-331, 427-429

    # RULE 3 - a verdict from another engine is not a verdict about this one.
    stamps = collections.Counter((r.get("engine") or "").strip() for r in scored)
    engine = max(stamps, key=lambda k: stamps[k])          # modal engine
    current = [r for r in scored if (r.get("engine") or "").strip() == engine]
    other = len(scored) - len(current)
    if p.get("engine_matches_tree") is False:
        L.append("  WARNING    the tree builds %s - this store is from an older engine"
                 % p["tree_engine"])

truth.py never reads `docxml` (no occurrence in the file). Keying only on the engine stamp, modal
engine `dc5072e4` vs tree `2adf93eb` trips the WARNING even though every record's
`word/document.xml` hash is the one this tree emits.

## 3. Which is right under OWNERSHIP.md §4b — and may 30 be reported?

OWNERSHIP.md:111-113: "A number is only true for the engine it was measured on." OWNERSHIP.md:124-128:
"**AND CARRY THE VERDICTS FORWARD BEFORE YOU RE-MEASURE.** `grestamp.py --stamp` carries a Google or
LibreOffice verdict onto the engine in the tree on a byte proof: if this engine produces the same
`.docx` - every zip entry, by content, not by zip metadata - then the render that was measured is
the render this engine makes, and the verdict is true of this engine."

gverify.py is right: §4b defines currency as a byte proof about the `.docx`, not about the engine
hash, and a carried verdict "is true of this engine". truth.py's engine-only key is the coarser
proxy gverify.py:249-268 replaced ("the old key was only ever an approximation of exactly that fact").

Measured today (28 Dec 2026) on this clone:
- 244 store records in `benchmarks/gverify/*.json`; all 244 carry `docxml`.
- record `docxml` == HEAD's `benchmarks/DOCX-HASHES.json` entry: **244 of 244, 0 mismatch**.
- manifest `at` `2026-12-28T07:36:57`, engine `2adf93eb9e144e04` (`DOCX-CHANGED.json`); newest
  `app/src` commit `71701eaa` at `2026-12-28 00:34:34` — manifest newer, so trusted.
- `gverify._record_current` here: **244 current of 244** (3 by engine stamp, 241 by byte proof);
  30 clean (28 on `dc5072e4`, 2 on `04d72245`), all 30 byte-current.
- `truth.py` reproduces the stated output: `CLEAN IN GOOGLE: 30 of 244 scored`, split
  `dc5072e4 28 clean of 226` etc., and the WARNING.

So 30 is current for this tree under §4b's byte proof: those 30 documents' `word/document.xml` is
the hash `2adf93eb9e144e04` emits, so their Google verdicts are true of this engine. It must still
be labelled as gverify does — 0 measured on this engine's code, 30 carried by byte proof — not as
"30 measured on 2adf93eb". A run may report it; §4b's "do not report a clean count as current"
clause fires on an unmeasured tree, and this tree is measured on the bytes (`google 244 of 244`).

Caveat met while reproducing: on a `--depth 1` clone `_engine_commit_recorded_manifest()` is False
(`git diff-tree` without `--root` prints nothing for a root commit), so `_record_current` falls
back to the engine stamp and reads 3 of 244; after `git fetch --unshallow` it reads 244 of 244.
Shallow-clone artifact, not a store defect.

## 4. Is truth.py's WARNING a false alarm? Yes — and the fix

It prints "this store is from an older engine" against a store where 244 of 244 records carry the
`word/document.xml` hash this build emits. The number (30 of 244) describes byte-current documents;
the WARNING describes a currency state that does not exist — the fault gverify.py fixed for its own
label at gverify.py:1587-1612 ("Print the two counts, so the claim matches the count").

Minimal change that makes truth.py agree with gverify.py without weakening the rule:
1. In `answer()` (truth.py:322-331), classify each scored record with the same byte-proof predicate
   gverify uses: import and call `gverify._record_current(name, record)` (or replicate: current if
   `record["docxml"] == _manifest_docxml(name)` from HEAD's committed `DOCX-HASHES.json` under
   gverify's trust gate, else the engine rule; never assume currency when the hash is absent). No
   new, looser rule — the field and its trust gate already exist.
2. Keep the modal-engine split but label by evidence: "measured on this engine" vs "carried by
   byte proof (same `word/document.xml`)", as gverify.py:1624-1627 does.
3. Emit the WARNING only when the store is not current by either test (a record whose `docxml` is
   present and differs, or has none and whose engine is not the tree's); print a separate
   `bytes_match_tree` count beside `engine_matches_tree` instead of deriving currency from
   `engine == tree`.

Side note (not asked, same family): truth.py:374 / :441 keys "full set" on `total >= 47`, but the
30 clean records carry `total` 42 (22 records) and 41 (8) — so it prints "0 of the clean ones were
scored on all 47 checks" about the same 30 records gverify calls "30 pass every check offered".

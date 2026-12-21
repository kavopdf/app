# Audit: readers that take a document's name from a JSON field instead of the filename

**Repository:** PDF-to-Word conversion pipeline (`kavopdf/app`, cloned at `/scratch/work/CS`), revision
`f75cf19` ("report: 21 dec relay - stage B …"), single branch `main`.
**Stores audited:** `benchmarks/gverify/` (Google leg) and `benchmarks/gverify-lo/` (LibreOffice leg),
244 JSON rows each, one file per document named after the document.
**Nature of this audit:** read-only. No file under the repo was modified, nothing was committed, no
tool that writes into `benchmarks/` or `tools/p2w-bench/` was run. Every number below came from a
Python script that only opened files for reading (methods in §7).

---

## 1. Summary in one paragraph

The stores disagree about where a row's document name lives. `benchmarks/gverify/*.json` carries
`name` in **244 of 244** rows and carries `document` in **0**. `benchmarks/gverify-lo/*.json` carries
`document` in **244 of 244** rows and `name` in **0** — the key is absent, not merely blank. Every
reader that keys a LibreOffice row by `d.get("name")` therefore keys it by the empty string. One such
site survives in the tree and it is the one the user already hit: `report.py:2198`, which prints the
**LibreOffice clean count on the tree engine as 63 when the true figure is 70** (both numbers
reproduced below). The same pattern was fixed in `cronreport.py` on 17 Dec and is *already correct* in
`report.py:626`, which is why the defect looked repaired. The root cause is not the reader: it is the
LibreOffice writer, which stores a record that never carries `name` (§5).

---

## 2. Store population (whole store, not a sample)

Counted over every `*.json` in each directory; 244 files each, 0 unparseable.

| Store | rows | non-empty `name` | non-empty `document` | rows with neither | rows with `docxml` |
|---|---:|---:|---:|---:|---:|
| `benchmarks/gverify/` (Google) | 244 | **244** | **0** | 0 | 244 |
| `benchmarks/gverify-lo/` (LibreOffice) | 244 | **0** | **244** | 0 | **10** |

Two further facts that matter to the arithmetic:

* The field value always equals the filename stem — `name != basename` on **0** Google rows,
  `document != basename` on **0** LibreOffice rows. So the filename is a faithful substitute for the
  field everywhere; nothing is mis-keyed by using it.
* No row in either store is named with a leading dot (0 of 488), so the `startswith(".")` filters
  discussed below never fire on real data.

Full key census, which is what identifies the writers:

```
gverify-lo : checks 244, detail 244, document 244, docxml 10, engine 244, failed 244, ok 244,
             passed 244, render 244, render_file 244, source 244, source_file 244, total 244
gverify    : at 244, checks 155, checks_stamp 89, displacement 244, docxml 244, engine 244,
             failed 244, name 244, page_* (several), pages 244, passed 244, rc 244,
             restamp_* , status 244, total 244, want 244
```

The LibreOffice key set is exactly the record `verify_google.py` writes, plus `docxml` on 10 rows. It
contains **no `name`, no `status`, no `pages`, no `want`** — see §6 for the consequence.

A third store exists, `benchmarks/gverify-carrier-2008/` (16 rows, `name` in 16, `document` in 0), but
no reader in the tree opens it by field. No other directory under `benchmarks/` holds JSON rows.

---

## 3. Every site that reads a document name from a JSON field

`P` = is the field populated in the store that site reads. "Keys to" says what the name is used for:
a **built .docx** (the name is turned into `<out>/<name>.docx` and hashed), a **store row** (the name
becomes a dict key or a join key against the other store), or a **label** (printed, never compared).

| # | Site | Code | Field | Store read | P | Keys to | Number it corrupts |
|---|---|---|---|---|---|---|---|
| 1 | `tools/p2w-bench/report.py:2198` | `_record_current(str(_d.get("name") or ""), _d)` | `name` | `gverify-lo` | **NO 0/244** | built .docx (byte proof) | **LibreOffice clean-on-tree-engine count: prints 63, true 70.** Live defect. §4 |
| 2 | `tools/p2w-bench/report.py:2191` | `str(_d.get("name","")).startswith(".")` | `name` | `gverify-lo` | **NO 0/244** | label / skip filter | none measured — a dot-named file would no longer be skipped; 0 such files exist |
| 3 | `tools/p2w-bench/report.py:583` | `str(_d.get("name","")).startswith(".")` | `name` | `gverify` **and** `gverify-lo` | mixed (244/244 vs 0/244) | label / skip filter | none measured, same reason as #2 |
| 4 | `tools/p2w-bench/report.py:590,598` | `_sc_tree_doc(str(_d.get("name") or ""), _d)` | `name` | `gverify` only (guarded by `if _leg == "gverify"`) | **YES 244/244** | built .docx (byte proof) | none — correct today; would degrade silently if the guard were dropped |
| 5 | `tools/p2w-bench/report.py:626` | `str(_d.get("name") or _d.get("document") or "")` | `name` **or** `document` | both stores | YES (one field each) | built .docx | **none — this is the correct pattern** and is why the bug looked fixed |
| 6 | `tools/p2w-bench/gvrecord.py:26` | `rec.get("name") or rec.get("document") or ""` | `name`/`document` | whichever store the caller opens | returns `""` for any LO row | store row (dict key) | none today: its only consumer is `docs-rank.py:86` (and following), which opens `benchmarks/gverify` only; `ratchet_google.py:101` imports it but does not call it. **Latent**: `docs-rank.py` does `if not name: continue`, so any future LibreOffice caller would silently drop all 244 rows |
| 7 | `tools/p2w-bench/cronreport.py:142` | `_record_current(name or j.get("name") or "", j)` | `name` | both stores | fallback supplied | built .docx | **none — already fixed 17 Dec**; the caller at `cronreport.py:581` passes `os.path.basename(f)[:-5]`. This is the fix site #1 did not copy |
| 8 | `tools/p2w-bench/pending.py:832` | `r.get("name") or os.path.basename(f)[:-5]` | `name` | `gverify` | YES | store row | none — filename fallback present |
| 9 | `tools/p2w-bench/pending.py:867` | `r.get("name") or os.path.basename(f)[:-5]` | `name` | `gverify-lo` | NO 0/244 | store row | none — falls back to the filename correctly |
| 10 | `tools/p2w-bench/truth.py:301` | `r.get("_file") or r.get("name") or "(unnamed)"` | `name` | `gverify` | YES | label | none — `_file` (stamped from the filename at load, `truth.py:72`) is tried first |
| 11 | `tools/p2w-bench/charter.py:96` | `d.get("name") or d.get("document") or basename(f)[:-5]` | both | `gverify` | YES | store row | none — correct pattern |
| 12 | `tools/p2w-bench/classify_google.py:98,134,179,186` | `j.get("name") or basename(f)[:-5]` | `name` | both stores | fallback supplied | store row | none — correct pattern |
| 13 | `tools/p2w-bench/grestamp.py:160` | `r.get("name") or r.get("document") or f[:-5]` | both | either (`--store`) | fallback supplied | label / restamp | none — correct pattern |
| 14 | `tools/p2w-bench/ratchet_google.py:131` | `rec.get("name") or basename(path)[:-5]` | `name` | `gverify` | YES | store row | none |

### Sites that look like this defect and are not

These read a name, but from the filename or from a CSV column, so they are outside it. Listed so a
later reader does not re-audit them:

`gverify.py:1270,1351,1385` (`_f[:-5]`), `gverify.py:1257` (`done` names), `classpick.py:98` (`f[:-5]`),
`regress.py:1483,1545` (`_f[:-5]`), `google-needed.py:52` (`basename`), `skip.py:105` and `attempt.py:74`
(`fn[:-5]`), `stage.py:187` (file count), `health.py:406-418` (engine stamp only, no name),
`gstamp-docxml.py:73` (`name = f[:-5]`), `report.py:1153,1213,2157,2250` (`basename`/`_fn_h[:-5]`),
`pending.py:1016,1230,1848` (names from `RANKING.csv`'s `document` column, populated),
`benchmarks/gate.py:285,336` (CSV column), `record.py:497` (field **with** a filename fallback),
`tablegap-screen.py:297` (a `--csv` column named `name`, not a store row).

---

## 4. The one live defect: `report.py:2198`

### 4.1 What the code does

```python
# tools/p2w-bench/report.py, the "Clean count" table, lines 2188-2198
for _p in glob.glob(os.path.join(ROOT, "benchmarks", "gverify-lo", "*.json")):
    _d = json.load(open(_p, encoding="utf-8"))
    if str(_d.get("name", "")).startswith("."):      # 2191  -> "" for all 244 rows
        continue
    if _d.get("status") == "page_count_refused":
        _lo_ref += 1
        continue
    if not (_d.get("failed") or []):
        _lo_all += 1
        if _record_current(str(_d.get("name") or ""), _d):   # 2198  -> _record_current("", row)
            _lo_tree += 1
```

`_record_current("", row)` (defined `gverify.py:291`) has two ways to say "current": the row's
`engine` equals the tree's, or the row's `docxml` equals `_docxml_sha(name)`. With an empty name,
`_docxml_sha("")` looks for `<out>/.docx`, finds nothing and returns `None` (`gverify.py:270-289`), so
the byte branch is dead and **every row is judged on the engine stamp alone** — the weaker evidence the
function was explicitly changed on 19 Dec to stop relying on. The row's own `document` field, and the
filename, both hold the correct name; neither is consulted.

### 4.2 The arithmetic, reproduced

| Quantity | Value | How obtained |
|---|---:|---|
| LibreOffice rows scored (not refused) | 244 | script |
| LibreOffice **clean across all engines** (`failed` empty) | **70** | script |
| LibreOffice clean **and** `engine` == tree engine (`bd92cc904b0c3beb`) | **63** | script |
| Clean rows carrying `docxml` on an older engine (`7cef7b3b4a2da27c`) | **7** | script |
| Clean count as site #1 computes it, field keying (`name` → `""`) | **63** | script |
| Clean count with the filename, byte proof simulated present | **70** | script |
| `gverify.py --matrix` "pass every check offered", LO half (content-based, no name involved) | **70** | script |

So the printed line reads

> **Documents clean in LibreOffice** | **63** on the engine in the tree, **70** across all engines, 0 refused

and 63 is wrong: **70** documents pass every LibreOffice check they were offered. The gap is exactly
the seven documents whose bytes the build did not change when the engine moved, so their verdicts are
still true:

```
310_court_judgment          docxml 810dd79176d1…  engine 7cef7b3b4a2da27c
313_power_of_attorney       docxml 688c0c6a9bec…  engine 7cef7b3b4a2da27c
321_auditors_report         docxml 8b73ccbcff2c…  engine 7cef7b3b4a2da27c
410_form_xobject_reused     docxml e14b44504d11…  engine 7cef7b3b4a2da27c
413_tagged_pdf_actualtext   docxml a6bb26c527e5…  engine 7cef7b3b4a2da27c
414_transparency_softmask   docxml 4293d5b0277a…  engine 7cef7b3b4a2da27c
415_inline_images           docxml e553e5020504…  engine 7cef7b3b4a2da27c
```

### 4.3 The pod caveat — read this before quoting 63 or 70

The byte branch needs the built `.docx` tree at `/scratch/work/p2w/out`. **This audit pod does not hold
it** (`os.path.isdir` is False), so `_docxml_sha` returns `None` for every name and *both* keyings
return 63 here. That is why the numbers above are reported as they are:

* **63** is measured directly, on this pod, from the real rows — it is what the buggy line prints
  whenever the store is read (the engine-stamp count).
* **70** is measured directly as the content-based clean count (`failed == []`, 244 rows), and is
  corroborated independently by `gverify.py --matrix`'s own content-based count of the same store.
* The claim that the *fixed* line prints 70 rather than 63 was verified by **simulation**: with
  `_docxml_sha` replaced by a lookup returning each row's recorded `docxml` (i.e. assuming the build
  emits the bytes the row names — the assumption the byte test is built on), filename keying yields
  **70** and field keying still yields **63**. So the difference between the two keyings is real and
  is confined to those 7 rows.
* Whether those 7 recorded hashes equal what the user's build emits is **not determined here** (no
  build tree on this pod). The user's own measured true figure of 70 implies they do.

`report.py --report` was **not executed** — it is a reporting tool that writes files, and this audit is
read-only. The 63/70 above is the same arithmetic computed directly over the same store.

### 4.4 Why the same mistake also under-counts the rest of the LibreOffice half

Only **10 of 244** LibreOffice rows carry `docxml` at all, against **244 of 244** Google rows. So even
with the name fixed, the byte proof can only be applied to 10 rows; the other 234 can only ever be
judged on the engine stamp. Site #1 therefore has a *second*, independent under-count baked into the
store — fixing the reader recovers 7 rows today; stamping `docxml` on the LibreOffice half
(`gstamp-docxml.py --store lo`, which needs a build) is what would make the rest recoverable.

---

## 5. Root cause: the writer that never stamps `name`

The LibreOffice row is **not built by the LibreOffice code**. `gverify.collect_lo()` runs the Google
verifier and lets it write the store file directly:

```python
# tools/p2w-bench/gverify.py, collect_lo()
833:    out_json = os.path.join(LORES, name + ".json")          # LORES = benchmarks/gverify-lo
...
889:    subprocess.run([sys.executable, os.path.join(HERE, "verify_google.py"),
890:                    src, pdf, "--docx", docx, "--json", out_json],
```

and `verify_google.py` writes the record with `document` but **never with `name`**:

```python
# tools/p2w-bench/verify_google.py
7077:            res["document"] = os.path.splitext(os.path.basename(src))[0]
7078:            res["source_file"] = src
7079:            res["render_file"] = gd
7080:            json.dump(res, f, indent=2)
```

**The root-cause line is `tools/p2w-bench/verify_google.py:7077`** — it stamps `document` and omits
`name`, and the only path that **creates** a `benchmarks/gverify-lo/*.json` row accepts that record unchanged (`gstamp-docxml.py --store lo` later mutates `docxml` on existing rows; it does not create them and does not add a name).
`collect_lo` adds only `status`/`pages`/`want` on a refusal and returns; it never adds an identity key.

The Google half does not have the bug because `gverify.py` re-wraps the verifier's output in a record
that does carry the name and writes it itself:

```python
776:    rec = {"name": name, "status": "ok", "rc": r.returncode, ...}   # also 721 for a refusal
...
921:    def _write(name, rec):            # -> benchmarks/gverify/<name>.json
```

That asymmetry — one writer that names its rows, one that does not — is the whole defect. It is also
visible in the key census (§2): `gverify` has `name` and no `document`; `gverify-lo` has `document` and
no `name`. Each store's row was written by a different code path, and only one of them stamps a name.

---

## 6. A second, adjacent finding (same store, same read, different field)

While reading `benchmarks/gverify-lo/*.json` for the name audit, a related class of the same mistake
shows up and is worth recording, because it is the same failure mode — a reader trusting a field the
LibreOffice writer never writes:

* `pending.py:867` (`_lo_page_count_refused`) filters on `r.get("status") == "page_count_refused"` and
  reads `r.get("at")`, `r.get("pages")`, `r.get("want")`.
* `gverify.py:1387,1393` reads `_d.get("status")`, `_d.get("want")`, `_d.get("pages")` on the same store.
* `report.py:2193` likewise.

**`gverify-lo` contains `status` on 0 of 244 rows, `pages` on 0, `want` on 0, `at` on 0** (census, §2).
Those readers can therefore never see a LibreOffice refusal or a page number from this store, and they
return an empty list / a silent zero rather than an error. This is *not* the name-field defect and it
does not affect any number in §4 (0 LibreOffice rows are refused today, so the refusal counts are
correct by accident), but it will hide the first LibreOffice refusal that is ever recorded.
Not in scope to fix here; flagged because it is the same root cause: the LibreOffice writer's schema
diverged from the readers'.

---

## 7. What to fix, in what order

1. **`report.py:2198` — the live under-count (highest value, one line).** Give it the filename, as
   `report.py:626` already does and as `cronreport.py:581` was fixed to do:
   `if _record_current(os.path.basename(_p)[:-5], _d):`. Expected effect: the LibreOffice
   clean-on-tree-engine count moves 63 → 70 on a pod that holds the build, and stays 63 (correctly, no
   build to prove against) on a pod that does not.
2. **`verify_google.py:7077` — the root cause (one line).** Add
   `res["name"] = os.path.splitext(os.path.basename(src))[0]` beside `res["document"]`, so every row
   written through this function carries a name. Then stamp the 244 existing LibreOffice rows once
   (`gverify-lo` has no `name` anywhere), so no reader has to guess. Do not rebuild the corpus: the
   stamp is a metadata rewrite of the store, which is a separate, deliberate operation.
3. **`report.py:2191` and `report.py:583`** — the same `name`-only read in a skip filter. No number is
   wrong today (0 dot-named files), but the filter is dead for the LibreOffice half; use the filename
   there too, so a stray `._*.json` cannot enter the counts.
4. **`gvrecord.py:26`** — `doc_name()` returns `""` for every LibreOffice row. It is safe only because
   its current callers open the Google store. Either make it take the path as a second argument, or
   make it raise on `""`, so the next caller cannot silently drop 244 rows.
5. **`gverify-lo` `docxml` coverage (10 of 244)** — after 1 and 2, this is the binding constraint on the
   byte proof for the LibreOffice half. Run `gstamp-docxml.py --store lo --status` first to see what
   would be stamped; it needs the built `.docx` tree.
6. **§6 (schema divergence)** — teach the LibreOffice writer to stamp `status`/`pages`/`want`, or teach
   the three readers listed there to derive them from `checks.01_page_count`. Until then, the first
   LibreOffice refusal will be invisible.

---

## 8. Method, and what is not determined

**Method.** The repo was cloned read-only at `f75cf19`. Site discovery was a regex sweep over all 226
`.py` files under `tools/p2w-bench/` and `benchmarks/` for `.get("name")`, `["name"]`, `.get("document")`,
`.get("doc")`, plus a sweep for every reference to `gverify-lo` and every call to `_record_current` /
`_docxml_sha` (these are the two functions that turn a name into a built `.docx`). Each hit was read in
context and classified as *filename-keyed*, *field-keyed*, or *field-keyed with a filename fallback*.
Population counts and all arithmetic came from a script that only opens JSON files for reading and
imports `gverify` for its own `_engine_now`, `_same_engine`, `_record_current` and `_docxml_sha`
(so the audit uses the pipeline's definitions, not re-implementations of them).

**Not determined, and why:**

* *The exact string `report.py --report` printed on the user's pod before the fix.* Not run here — the
  tool writes files and this audit is read-only. The 63 it printed is reproduced by the same arithmetic
  on the same store.
* *Whether the 7 recorded `docxml` hashes equal the bytes the user's build emits.* Not determinable on
  this pod: `/scratch/work/p2w/out` does not exist, so no `.docx` can be hashed. The simulation in §4.3
  assumes they match; the user's measured 70 implies they do.
* *Which code path wrote the 10 rows that do carry `docxml`.* Not stated in the store; the only writer
  that sets `docxml` on the LibreOffice store is `gstamp-docxml.py --store lo` (`gstamp-docxml.py:90`),
  and `collect_lo` does not, but the audit did not confirm by re-running either.
* *Whether any reader outside `tools/p2w-bench/` and `benchmarks/` reads these stores.* A sweep for
  `gverify` across all other `.py` files in the repo returned nothing.

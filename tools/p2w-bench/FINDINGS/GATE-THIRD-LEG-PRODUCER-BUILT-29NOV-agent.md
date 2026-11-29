# The commit gate's third leg: what it needs, what I built, and how it was tested

**Subject:** `kavopdf/app`, blocker row `tools/p2w-bench/BLOCKERS.md:32` (2026-11-29 09:07), the
P-A fit-reserve engine patch (`00_page_count`).
**Deliverables:** `0001-p2w-third-leg-producer.patch` (the code change), `test_rank.py` (the test),
`e2e-transcript.txt` (the run recorded in section 6).

**Recommendation, up front: build the producer.** The alternative in the blocker — "a ruling that
the docx stamp may be earned from the converted corpus plus the two content legs" — would make the
stamp assert something that is not true, and section 7 shows with code why. The producer is built,
tested and in the patch; what remains is a real measurement, which no ruling can replace.

---

## 1. What the third leg is, and exactly what it reads

The gate runs three legs in one process (`tools/p2w-bench/regress.py:488` `check()`):

| leg | reads | fails when | line |
|:--|:--|:--|:--|
| docx content | `benchmarks/RANKING.csv` vs `RANKING-BASELINE.csv` vs `git show HEAD:benchmarks/RANKING.csv` | any document's `share5` went up | `regress.py:236-349`, `:238`, `:162` |
| txt content | `tools/p2w-bench/txt/RANKING-TXT.csv` vs its baseline | any document gained a failing check | `regress.py:352-363` |
| **engine stamp** | `tools/p2w-bench/txt/ENGINE-STAMP.json` vs a live hash of the engine sources | the table was measured on another engine | `regress.py:46`, `:73-86`, `:535-544` |

The third leg is the one the blocker names, and it is the one that refuses the P-A patch. Its whole
implementation is four lines:

```
regress.py:535            was = st.get(f)
regress.py:536            fp = engine_fingerprint(f)
regress.py:537            if was is None:                       # UNSTAMPED
regress.py:541            elif was != fp:
regress.py:542                print("  ENGINE CHANGED (%s): table measured on %s, the tree is %s" % (f, was, fp))
regress.py:543                print("             An unmeasured change is not a pass. Re-measure, then --stamp.")
```

`st` is `load_stamp()` (`regress.py:366-370`), i.e. the JSON at `regress.py:46`:

```json
{ "txt": "94a1bbbf417eb7d0", "docx": "f4ce54f257d15f1c" }        # tools/p2w-bench/txt/ENGINE-STAMP.json
```

and `fp` is a content hash, not a commit id (`regress.py:73-86`): sha256 over every `.java` in
`app/src/main/java/com/kavopdf/app/engine/`, name then bytes, truncated to 16 hex, with
`TxtWriter.java` excluded for the `docx` format only (`regress.py:70`). Recomputed in a fresh clone
of `main` today, that is `f4ce54f257d15f1c` for docx — equal to the stamp, which is why
`regress.py --check` passes on an unpatched tree and refuses the moment the engine moves. Observed
in this sandbox, patch probe in `Diag.java`:

```
ENGINE CHANGED (docx): table measured on f4ce54f257d15f1c, the tree is 38bc2a3f85511ec2
```

The blocker's tree read `4fa5e1e4e9352264` — same defect, different patch bytes.

**A stamp is only honest if a measurement backs it**, and `stamp()` enforces that
(`regress.py:426-471`) in two ways:

```
regress.py:448            _ev = _measured_on_this_tree()
regress.py:452            if not _newer_than_engine(_tbl):
regress.py:453                if _ev:   # accepted: STATE.json records a completed measurement of this tree
regress.py:457                else: _refused.append((f, _tbl))
```

`_measured_on_this_tree()` (`regress.py:386-423`) is the evidence path, and it demands exactly two
things from `benchmarks/STATE.json`:

```
regress.py:406        if not ((st.get("layers") or {}).get("measurement") or {}).get("complete"):
regress.py:407            return None
regress.py:421        if live and st.get("engine") == live:
```

So the third leg's producer is not the stamp file — the stamp is four bytes of JSON written by
`regress.py --stamp`. The leg's *input* is a `benchmarks/RANKING.csv` + `benchmarks/STATE.json`
pair that records a complete measurement of the engine now in the tree. That pair is what has no
producer.

## 2. Who writes `benchmarks/RANKING.csv` today, and why there is no producer

There are two steps, and neither is reachable from a fix slot.

| step | code | writes |
|:--|:--|:--|
| score | `benchmarks/p2w.py:1733` `rank()`, output path at `p2w.py:1770` (HEAD) | `/scratch/output/RANKING.csv`, or `RANKING.partial.csv` when incomplete |
| publish | `benchmarks/gate.py:360-402` (HEAD), inline in `main()` | `benchmarks/RANKING.csv` (copy) + `benchmarks/STATE.json` |

The blocker's claim checks out: 30 `.py` files in the tree at HEAD mention `RANKING.csv`, and the only
one that writes the *repository* copy is `gate.py`'s inline block. `p2w.py` never writes into
`benchmarks/` — it writes `/scratch/output/RANKING.csv` (`p2w.py:1770`, HEAD) and expects the cron
to publish it. `tools/p2w-bench/txt_rank.py` writes only the `.txt` table, as the blocker says.

`INSTRUMENT.md:22` names the producer:

```
    python3 benchmarks/gate.py --budget 250       # measure the corpus, write RANKING.csv + STATE.json
```

That line is correct and it is why the pipeline was never given a second producer. It is also
unrunnable inside a fix slot, for four independent reasons, all in the code:

1. **It is the whole pipeline, not a publish.** `gate.py:341` runs `p2w.py --validate` (240 s),
   `gate.py:351` runs `p2w.py --budget {a.budget}` with a `a.budget + 30` timeout, and the census
   layer follows. A single `--budget 250` call is capped below the platform's 290 s limit by design.
2. **It needs a network baseline.** `gate.py:123-132` `ratchet()` fetches
   `https://raw.githubusercontent.com/kavopdf/app/main/benchmarks/RANKING.csv`.
3. **It re-builds the corpus inside itself.** The gate calls `corpus-slice.py --budget 240 -j 4`
   (`regress.py:654`), which is why `--check` on a cold pod needs two calls.
4. **The measurement is the expensive half and it cannot be skipped.** `p2w.py:1631`: "A restamp of
   all 213 is 54 minutes, which is why a slot affords one attempt". A fix slot is 90 minutes and its
   calls are 290 s each, so a full restamp is ~12 calls of pure scoring with nothing else done.

And this is the crux of the 29 Nov row: **converting is not measuring.** `corpus-slice.py` calls
`corpus-convert.py`, whose only unit of work is `ConvertAll` on a shard of PDFs
(`corpus-convert.py:196-215`); it writes `.docx` and a corpus stamp (`corpus-convert.py:183`,
`corpus-slice.py:203`, `:263`). It never calls `p2w.measure_doc`, so it produces no `dist2/*.json`
and therefore no `RANKING.csv` row. The row's evidence — "all 214 documents convert on it in 3
corpus-slice calls (~9 min, 0 failed, stamp written)" — is real and it is 45 minutes of scoring
short of a table. That is the gap: not a missing script, but a missing entry point for the half that
was already paid for, plus the half that was not.

## 3. Two defects found on this leg while establishing the above

Both are fixed by the patch except the second, which is a gate change and is left as a finding.

**F2 (fixed): `benchmarks/STATE.json` records git's error message as the engine identity.**
The committed file, line 3:

```json
 "engine": "fatal: not a git repository (or any parent up to mount point /)\nStopping at filesystem boundary ...",
```

Cause: `gate.py`'s `_engine_id()` (HEAD `gate.py:219-229`) ran `git log` through `sh()`, and `sh()`
called `subprocess.run` **without a working directory** (`gate.py:95`, HEAD) while concatenating
stderr into the return value (`gate.py:96`, HEAD). The baseline cron copies `gate.py` into
`/scratch/work` and runs it there, which is not a repository. Consequence, measured in this
sandbox: `regress._measured_on_this_tree()` returns `None` on a STATE.json that *does* record
`"complete": true, "of": 213`, because `regress.py:421` compares that string with a real identity.
**The evidence path the stamp depends on was dead for every run, whatever the corpus did.**

**F1 (not fixed — reported, because fixing it is a gate change): the stamp can be earned with zero
measurement.** `_newer_than_engine()` (`regress.py:373-383`) compares *commit times*: the last commit
touching the engine directory against the last commit touching the table. An **uncommitted** engine
edit does not change the engine directory's last commit time, so any table committed after the last
engine commit satisfies the test. Measured here, on a patched `Diag.java` with no corpus and no
measurement of any kind:

```
$ python3 tools/p2w-bench/regress.py --stamp --only docx
  stamped docx to engine 5772325c79749d4e
$ python3 tools/p2w-bench/regress.py --check      # the docx leg no longer refuses
  docx: no document got worse, and no new one joined the debt
```

This is the 23 Nov defect that `regress.py:429-435` says was fixed; the fix covers a *committed*
engine change and not a working-tree one. It matters here because it is the cheap way to make the
P-A patch committable, and it is a lie: it stamps a table measured on the previous engine. The
producer below deliberately does **not** use it — it earns the stamp through `STATE.json`, which is
the path the gate is documented to accept. A follow-up patch should make `stamp()` require
`_measured_on_this_tree()` whenever the live fingerprint differs from the stamp, and drop the
commit-time test entirely.

## 4. What I built

One patch, three files, `0001-p2w-third-leg-producer.patch` (478 insertions, 68 deletions). It
applies cleanly to a fresh `--depth 1` clone of `main` (`git apply --check` verified).

### 4.1 `benchmarks/gate.py` — three behaviour-preserving extractions

| change | before | after |
|:--|:--|:--|
| `sh()` takes a working directory | `gate.py:93` (HEAD), no `cwd` | `gate.py:97-111` |
| `engine_id()` is module-level, runs git in the repo root, returns `"unknown"` rather than stderr | `gate.py:219-229` (HEAD), closure inside `main()` | `gate.py:281-318` |
| `publish_ranking(src, dest)` is callable | `gate.py:360-402` (HEAD), inline | `gate.py:216-278` |
| `_write_state(S, paths=None)` can be aimed at a temp dir | `gate.py:72-78` (HEAD) | `gate.py:72-82` |

`main()` still does exactly what it did — `gate.py:461` now calls `publish_ranking()` where the
inline block was — so the cron's behaviour is unchanged, except that a failed publish is now named
instead of silently skipped. The formula in `engine_id()` is character-for-character the one
`regress.py:409-418` re-computes, because that equality is the evidence rule at `regress.py:421`.

### 4.2 `benchmarks/p2w.py` — one optional argument

`rank()` gains `out_dir=None` (`p2w.py:1733`, path at `p2w.py:1779`). Default behaviour is
byte-identical to today: `/scratch/output/RANKING.csv`, or `RANKING.partial.csv` when incomplete.
It exists so the producer can call **the single implementation of the score and of the 21-column
layout** and publish the file itself, instead of writing a second table writer that could disagree.

### 4.3 `tools/p2w-bench/rank.py` — the producer (new, 339 lines)

A publisher, not a measurer. The score is `p2w.rank()`; the publish is
`gate.publish_ranking()`; `STATE.json` is `gate._write_state()` over a dict built from
`gate.engine_id()`, `gate.ratchet()` and `gate._expected_docs()`. No number is computed here.

It refuses, with a named reason, a non-zero exit, and no write to `benchmarks/`, when:

| # | condition | what the operator is told |
|:--|:--|:--|
| R1 | no `dist2/*.json` at all | nothing has been measured; run `p2w.py --budget 250` |
| R2 | the corpus stamp is absent, or names another engine | re-convert with `corpus-slice.py` |
| R3 | a score predates the `.docx` it describes | the engine moved after that document was scored |
| R4 | `pages_done < pages_total` | that document's score would be a partial one |
| R5 | a `p2w.py` `"error"` result that is not in `EXEMPT.json` | that document could not be measured |
| R6 | fewer results than `gate._expected_docs()` | the measurement did not cover the corpus |
| R7 | `p2w.rank()` wrote `RANKING.partial.csv` | the measurement did not cover the corpus |
| R8 | `gate.publish_ranking()` returned `False` | nothing to publish |
| R9 | no baseline to ratchet against | publishing a table nobody compared (overridable, named) |
| R10 | `regress._measured_on_this_tree()` rejects the STATE.json just written | the stamp could not be earned; engine ids printed |

R2 is the check that makes the 29 Nov conversion useful rather than decorative: it compares
`corpus-convert.py`'s stamp — `{"engine": <16 hex>}` at `<dirname(CACHE)>/.stamp`
(`corpus-convert.py:55`, `:183`) — against `regress.engine_fingerprint("docx")`. That hash is
computed by `corpus-convert.py:97` `engine_now()` with the same algorithm and the same
`TxtWriter.java` exclusion (`corpus-convert.py:134`, `:157`), so the two are the same number and the
comparison is exact. A converted corpus therefore either belongs to the engine in the tree or it
does not, and the producer says which.

R10 is what closes the deadlock in `regress.py:386-395`: the producer writes the engine identity in
the formula the gate re-computes, then asks the gate whether it accepts its own output before
telling the operator to stamp. Exit codes: 0 published and clean, 3 refused and nothing written,
4 published but `STATE.json` names a regression, 5 published but the stamp evidence does not match.

## 5. What is *not* in the patch, deliberately

- No change to `regress.py`, `measure_gate.py` or the gate's rules. The gate refusing is correct;
  the missing producer was the defect.
- No edit to `benchmarks/RANKING.csv`. Verified byte-identical to `git show HEAD:benchmarks/RANKING.csv`
  after all the work below (`git diff --stat` on it is empty).
- No `git commit`, no push. The clone at `/scratch/work/CS` holds the working tree the patch was
  generated from; `git status --short` there is exactly `M benchmarks/gate.py`, `M benchmarks/p2w.py`,
  `A tools/p2w-bench/rank.py`.
- F1 is not fixed (section 3): making `stamp()` stricter is a gate change and belongs in its own
  patch with its own falsification.

## 6. How it was tested, and what that does and does not prove

**Not available here:** the corpus PDFs (four `corpus-v1` release assets, `corpus-fetch.sh:44`), a
JDK (`jdk-fetch.sh` fetches from `api.adoptium.net`), and `scipy`. So nothing was rendered,
converted or scored in this sandbox, and **no score in this document is a new measurement**.

**What was tested for real** (`test_rank.py`, 12 checks, 0 failures):

```
== 1. p2w.rank() rebuilds the committed table byte for byte from its own rows ==
  PASS  rank() wrote RANKING.csv, not RANKING.partial.csv
  PASS  byte-identical to benchmarks/RANKING.csv   (30394 vs 30394 bytes)
== 2. rank.py --dry-run publishes the same bytes, and writes nothing to the repo ==
  PASS  dry run exits 0
  PASS  benchmarks/RANKING.csv and STATE.json untouched
== 3. refusals: each one must exit 3 and change nothing ==
  PASS  R1 no measurements / R2 no corpus stamp / R2 corpus built by another engine
  PASS  R3 score predates its .docx / R5 a document failed to measure / R4 unfinished page window
== 4. R7: a partial measurement is never published ==
  PASS  R7 p2w wrote a partial table -> refused
== 5. R10: STATE.json written by the producer is accepted as stamp evidence ==
  PASS  regress._measured_on_this_tree() accepts it   '206fd79, 212 document(s) scored'
  PASS  engine id is a git identity, not git's stderr   206fd79
```

Test 1 is the one the brief asks for, and it is the strongest statement available without a corpus:
the 213 per-document result files were synthesised **from `benchmarks/RANKING.csv` itself** (one
`dist2/<doc>.json` per committed row, same `share5`, `max_pt`, page and colour fields), `p2w.rank()`
was asked to rebuild the table from them, and the result is **byte-identical to the committed file**,
CRLF line endings and all. If the producer's plumbing had altered a column, an ordering, a rounding
or a row, the comparison fails. It also proves the score is not re-implemented anywhere in
`rank.py`: the bytes come out of `p2w.rank()`.

What test 1 does not prove: that the score is right. That is `p2w.py`'s business and is untouched by
this patch — the fixture is circular about *values* by construction and honest about *construction*,
which is exactly the distinction the test is built to make.

Test 5 is the answer to F2: with `gate.engine_id()` in place, a `STATE.json` whose measurement layer
is complete is accepted by `regress._measured_on_this_tree()`, and `stamp()`'s `_ev` branch fires.
Both branches were exercised:

```
_measured_on_this_tree: 206fd79+7ab9f3c711, 212 document(s) scored
  docx: benchmarks/RANKING.csv is not committed after the engine, but STATE.json records a
        completed measurement of this exact tree (206fd79+7ab9f3c711, 212 document(s) scored)
  stamped docx to engine 2d3f1b5447c74137
```

**End to end, on a throwaway copy of the clone** (`e2e-transcript.txt`, abridged):

```
### 1. the gate on the patched engine, before the producer runs
  ENGINE CHANGED (docx): table measured on f4ce54f257d15f1c, the tree is 38bc2a3f85511ec2
### 2. rank.py refuses while the converted corpus belongs to the previous engine
REFUSED: the converted corpus was built by engine f4ce54f257d15f1c, the tree is 38bc2a3f85511ec2
### 3. corpus rebuilt on the patched engine, then rank.py
rank.py: published 213 rows (0 exempt re-applied) to .../benchmarks/RANKING.csv
rank.py: STATE.json engine 206fd79+7ab9f3c711, verdict 'OK: no regressions against baseline'
rank.py: regress.py accepts this STATE.json as evidence - --stamp can be earned
### 4. regress.py --stamp --only docx
  stamped docx to engine 2d3f1b5447c74137
### 5. measure_gate.py
engine docx 38bc2a3f85511ec2, tree 38bc2a3f85511ec2
READY - every document measured
### 6. regress.py --check
  docx: no document got worse, and no new one joined the debt
  ENGINE CHANGED (txt): table measured on 94a1bbbf417eb7d0, the tree is 2d3f1b5447c74137
  corpus : could not be built (1) - the .docx checks cannot run
    no java on PATH and no JAVA_HOME - run jdk-fetch.sh
```

Read that transcript for what it is: **the wiring is proven, the measurement is not.** The `dist2`
inputs in step 3 were the fixture from test 1, so the numbers in the table it published are the
committed numbers, not a measurement of the patched engine. That is why step 6 still shows the two
refusals that are not this patch's business: the `txt` leg (the probe moves `TxtWriter.java`'s
fingerprint too, and no `.txt` measurement was made — `regress.py:352-363`) and the corpus build
(no JDK). Step 6's docx line is the point: it moved from `ENGINE CHANGED (docx)` to
`no document got worse, and no new one joined the debt`, which is the third leg passing.

## 7. Recommendation, and the evidence for it

**Build the producer — it is built — and then run the measurement. Do not rule that the two content
legs may earn the stamp.**

Why the ruling would be wrong, in the gate's own code:

1. **The docx content leg cannot move when the engine moves.** `docx_regressions()` reads three
   files — `benchmarks/RANKING.csv` (`regress.py:238`), `RANKING-BASELINE.csv` (`regress.py:238`)
   and `git show HEAD:benchmarks/RANKING.csv` (`regress.py:162`). All three are committed artifacts
   of the *previous* engine. The line the blocker quotes, "no document got worse, and no new one
   joined the debt" (`regress.py:589`), is a statement about two tables, and it printed PASS on a
   patched engine that had never scored a document — observed here, on the unpatched tree, before
   any patch existed.
2. **The google-safe leg is real but it is not a score.** `regress.py:682-691` reads the bytes of the
   converted `.docx` and refuses a document that *gains* a construct Google ignores. That is a
   genuine statement about the new engine's output and it should be kept — but it is binary, and it
   says nothing about `share5`. A stamp earned from it would certify "this table was measured on this
   engine" on the strength of a construct census. That is precisely the claim `regress.py:429-439`
   forbids: "a stamp says a table was measured on this engine, and it was not."
3. **The cheap route already exists and it is the dishonest one.** F1: `regress.py --stamp --only
   docx` succeeds today, on a patched engine, with zero measurements, because
   `_newer_than_engine()` compares commit times and an uncommitted edit has none. If a ruling is
   wanted, this is the shape the gate would be relying on, and it should be closed rather than
   blessed.
4. **The producer is the small part.** 339 lines, no new measurement logic, three extractions in
   `gate.py` and one argument in `p2w.py`. The large part is the scoring pass, and it does not go
   away under any ruling: `p2w.py:1631` puts a full restamp at 54 minutes.

**The affordable honest route for a fix slot**, in order:

```
python3 tools/p2w-bench/corpus-slice.py            # repeat until DONE; writes the corpus stamp
python3 tools/p2w-bench/corpus-changed.py --record # the documents this build actually moved
P2W_CHANGED_ONLY=1 python3 benchmarks/p2w.py --budget 250   # repeat until "remaining 0"
python3 tools/p2w-bench/rank.py --dry-run          # what would be published; writes nothing
python3 tools/p2w-bench/rank.py                    # publish RANKING.csv + STATE.json
python3 tools/p2w-bench/measure_gate.py            # must print READY
python3 tools/p2w-bench/regress.py --stamp --only docx
```

`corpus-changed.py:77-99` writes the `changed ∪ unmeasured` set to `benchmarks/DOCX-CHANGED.json`,
and `p2w.py:1631-1650` measures only that set when `P2W_CHANGED_ONLY` is set, refusing if the
manifest is older than the corpus. For a patch that moves a handful of documents this is the
difference between 54 minutes and a few calls — and it is sound for the reason `p2w.py:1633-1635`
gives: a document whose `.docx` bytes did not move cannot produce a different verdict. Note that the
committed manifest is stale for this purpose — it was recorded at `2026-11-29T04:25:21` and lists
129 of 214 documents — so `--record` must be run again after the patched build.

## 8. What still needs a real corpus run

Everything below needs a pod with the corpus PDFs, a JDK and `scipy`; none of it is a code change:

1. **A scoring pass on the patched engine.** ~54 minutes by `p2w.py:1631`, or the `P2W_CHANGED_ONLY`
   subset. This is the only thing standing between the patch and a stamp.
2. **`rank.py` against real `dist2` results** — the one path this sandbox could not exercise: real
   per-document results, a real corpus stamp, a real publish. Every refusal and every reuse is
   tested, but the happy path with real numbers is not.
3. **A `.txt` measurement, if the patch touches the txt half.** The probe in this sandbox moved
   `TxtWriter.java`'s fingerprint as well; `regress.py:531-544` checks every format in scope, and
   `scope.py` will say `both` for a patch that edits shared code.

## 9. Side findings, recorded and not fixed

- **F3** `p2w.rank()` raises `KeyError: 'max_pt'` on a result file that lacks `max_pt`
  (`p2w.py:1751`, sort key). Hit while building the test fixture; a truncated or foreign result
  would crash the publisher rather than refuse it. `rank.py` catches nothing here on purpose — a
  crash writes nothing — but the message would be better as a refusal.
- **F4** The committed table holds 213 scored rows and **no row at all** for
  `416_many_tiny_pages`, the one document `EXEMPT.json` exempts. `p2w.rank()` writes only documents
  it has results for, so the exempt document is absent rather than blank, and `gate.py`'s
  blank-the-exempt-row loop (`gate.py:250-271`) finds nothing to blank — hence
  `re-applied 0 exemption(s)` in the transcript. Harmless, and it explains why `measure_gate.py`
  prints `213/213 scored, 1 exempt, 0 blocking, 212 expected` and still says READY.

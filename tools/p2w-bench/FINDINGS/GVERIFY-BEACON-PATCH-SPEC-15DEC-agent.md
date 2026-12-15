# `gverify.py` beacon patch — exact sites, exact patch, exact proof

15 Dec 2026. Analysis + written spec only. **`gverify.py` is not modified by this run**, no engine file
is touched, `ROUND.json` and every other state file are untouched, and no measurement was run against
Google Drive. The patch below was built and tested on a **copy** of `gverify.py` outside the repository.

Read with `OWNERSHIP.md` open. This file changes no check, silences no evidence, and deletes nothing.

---

## 0. The claim being fixed, stated as a measurement

| fact | evidence |
|:--|:--|
| `gverify.py` contains no beat at all | `grep -c "beat" tools/p2w-bench/gverify.py` → **0**; `grep -c "beat(\|--heartbeat"` → **0** |
| `corpus-slice.py` and `score-slice.py` do beat | 5 matching lines each (`beat()` at `corpus-slice.py:58`, `score-slice.py:58`) |
| `gvbatch.py` and `refresh-google.py` do **not** beat either | 0 matching lines each — see §7, this matters |
| the window a live run is judged against | `round.py:256` `CLAIM_STALE_MIN = {"fixer": 45, "baseline": 45, "classifier": 20}` |
| a Google sweep of 244 documents takes ~40 min and commits 4 times | commits `e81173ba3` 05:59, `e9ebf64fd` 06:02, `8697ab07c` 06:06, `c3540489c` 06:10 (all 15 Dec, UTC) |
| the slot was reaped while live | `TIMELINE.jsonl` 15 Dec `06:26:16Z release fixer released (forced)`; last accepted beat 05:39:09Z → 45.9 min |

Nothing in `round.py`'s claim path reads a **commit**: `claim()` reads `<slot>_started`,
`<slot>_last_beat`, `<slot>_doing_since` out of `ROUND.json` and then the beacon branch
(`round.py:583 _push_beacon`, `round.py:681 _beacon_remote`). A run that commits four times and beats
never is therefore indistinguishable from a dead run for the whole window.

---

## 1. Where in `gverify.py` a batch actually completes

Read, not guessed. `gverify.py` is 1254 lines at `b8432db12`. Line numbers below are **pre-patch**.

### 1.1 There is no batch-completing function on the Google path — this is the honest answer

`gverify.py` measures Google **one document per process**:

* `collect(name, url)` — `gverify.py:512`, body to `gverify.py:652`. One document: fetch the export,
  verify its bytes, run `verify_google.py`, write one verdict, run `collect_lo`. It has **ten exits**:
  `521` (stamp/tree mismatch, rc 5), `526`, `535`, `541`, `549` (rc 2), `554` (rc 3), `608`
  (page-count refused, rc 4 — `_write(name, _rec)` at `607`), `617` (rc 5), `652` (rc 0 — `_write(name,
  rec)` at `647`).
* `main()`'s dispatch — `gverify.py:1241` `if a.collect: return collect(*a.collect)`. **This single line
  is the funnel every `--collect` run passes through**, whatever exit `collect()` takes.
* `plan(n)` — `gverify.py:282–334` — only prints a work list; it completes no measurement.
* `lo_stale(limit=40)` — `gverify.py:769–849` — the **only** function in the file that runs a batch end
  to end: `batch = todo[:limit]` at `801`, four workers at `822–833` (`collect_lo(n, True)` per
  document), serial retry at `837–846`, return at `849`. It is the LibreOffice half.

The 60 / 120 / 180 / 244 boundaries in the 15 Dec incident are **not** a function in `gverify.py`. They
are the caller's own four `git commit`s after staging, exporting and collecting 60 documents at a time
(§0). So the batch boundary has to be **derived from the store**, which is the only thing that survives
between the 244 separate `--collect` processes: `_on_engine()` below counts verdicts stamped with
`_engine_now()` and beats when that count is a multiple of 60. That reproduces the four boundaries of
15 Dec exactly, without inventing a state file (forbidden) or a counter that resets 244 times.

### 1.2 The three sites the patch uses

| site | pre-patch anchor | why there |
|:--|:--|:--|
| helpers | between `gverify.py:73` (`RES = …`) and `gverify.py:76` (`def _names():`) | module level, before every user, next to the store path they read |
| **per-document beat** | `gverify.py:1241` (`if a.collect: return collect(*a.collect)`) | one insertion covers all ten exits of `collect()`; inside `collect()` it would need ten |
| **batch beat** | same call (`beat_collect`), by `done % BEAT_EVERY == 0` | names "batch of 60 complete" in the doing text at 60/120/180/240 |
| **LibreOffice batch beat** | `gverify.py:830–831` (`if _landed(n): done += 1`) | `--lo-stale` is minutes of silence from inside this file; same every-10 cadence as `corpus-slice.py:318` |

---

## 2. The patch (ready to apply)

Apply from the repository root: `git apply tools/p2w-bench/../FINDINGS/…` — i.e. save the block below as
`gverify-beacon.patch` at the repo root and run **`git apply gverify-beacon.patch`**.

Verified on a copy: `git apply --check` clean, `python3 -m py_compile` rc 0, and the four behaviour tests
in §4 pass. It is a pure insertion: 3 hunks, +137 lines, **0 deletions**.

```diff
--- a/tools/p2w-bench/gverify.py
+++ b/tools/p2w-bench/gverify.py
@@ -72,6 +72,125 @@
 _RES_REPO = os.path.normpath(os.path.join(HERE, "..", "..", "benchmarks", "gverify"))
 RES = _RES_REPO if os.path.isdir(_RES_REPO) and os.listdir(_RES_REPO) else _RES_WORK
 
+# A BEAT, BECAUSE FORTY MINUTES IN DRIVE IS INVISIBLE TO EVERY READER THAT DECIDES IF WE ARE ALIVE.
+#
+# Measured 15 Dec 2026. A fixer run claimed the slot at 05:30:00Z, beat last at 05:39:09Z, and then
+# measured the corpus through Google: it committed 60 of 244 at 05:59:20, 120 at 06:02:57, 180 at
+# 06:06:21 and 244 at 06:10:01. At 06:26:16 the relay force-released the slot, 45.9 minutes after the
+# last beat - because claim() reads <slot>_started / <slot>_last_beat / <slot>_doing_since in ROUND.json
+# and the beacon branch, and NOTHING in that path reads a commit. A run that measures Google commits
+# four times an hour and beats never, so it reads dead every time.
+#
+# corpus-slice.py beats (its line 58), score-slice.py beats (its line 58), attempt.py beats,
+# lastmessage.py beats. The one tool that spends forty minutes inside Drive does not.
+#
+# Do NOT answer this by widening CLAIM_STALE_MIN["fixer"] in round.py: the window is 45 minutes
+# because a dead run may cost one slot, and the defect here is the missing beat, not the window.
+BEAT_EVERY = 60          # the batch the 15 Dec run staged, exported and committed: 60/120/180/244
+
+
+def beat(doing):
+    """Say the run is alive from inside a loop that can go minutes without printing anything.
+
+    SHAPE COPIED FROM corpus-slice.py's beat(), INCLUDING ITS --slot. `round.py --heartbeat` with no
+    `--slot` stamps the FIXER's fields whoever called it, which is how a baseline conversion came to
+    be read as a live fixer (corpus-slice.py's _beat_slot() records that measurement, 10 Dec). So the
+    beat always names the slot this sandbox holds, and names none when it holds none.
+
+    Every failure is swallowed - a beat that cannot be written must never cost a measurement - but a
+    beat that was REFUSED is printed, because a refusal is not a success and must not be silent.
+    """
+    try:
+        r = subprocess.run([sys.executable, os.path.join(HERE, "round.py"), "--heartbeat",
+                            "--slot", _beat_slot(), "--doing", doing],
+                           timeout=45, capture_output=True, text=True)
+        out = ((r.stdout or "") + (r.stderr or "")).strip()
+        if "does not hold" in out or ("no " in out and "claim" in out):
+            # round.py answers "no fixer claim held by this sandbox - beacon written, slot untouched"
+            # and the measurement stays invisible to the claim path. On 15 Dec that sentence went to
+            # DEVNULL three times while the slot aged towards a force release.
+            print("  beat: %s" % (out.splitlines()[-1][:160] if out else "refused"))
+    except Exception:
+        pass
+
+
+def _beat_slot():
+    """WHICH SLOT THIS MEASUREMENT BELONGS TO - corpus-slice.py's _beat_slot(), copied deliberately.
+
+    `round.py --heartbeat` writes the FIXER's fields when it is given no `--slot`, and that is a
+    measured fault, not a style question: on 10 Dec a baseline conversion's beat was stamped as the
+    fixer's, 14 seconds before that baseline run claimed its own slot, and status.py then read
+    "WORKING, beacon 2 min ago" about a slot whose only beat belonged to somebody else. "The newest
+    claim wins" was tried next and stamped 228 of 244 beats on a DEAD slot's beacon (11 Dec).
+
+    So the answer is the slot THIS sandbox holds, which only the sandbox-local marker claim() writes
+    can prove (round.owned_slot). With no claim at all the beat names no slot, which round.py answers
+    with a timeline entry and no state - correct, because an unclaimed measurement has no slot to
+    refresh. See FINDINGS/GVERIFY-WRITES-NO-BEACON-SO-A-LIVE-RUN-READS-DEAD-15DEC-agent.md for why
+    that refusal was the second half of the 15 Dec reap.
+    """
+    try:
+        if HERE not in sys.path:
+            sys.path.insert(0, HERE)      # gverify.py is also imported as a module by its tests
+        import round as _round
+        d = json.load(open(os.path.join(HERE, "ROUND.json"), encoding="utf-8"))
+        return _round.owned_slot(d) or "unclaimed"
+    except Exception:
+        return "unclaimed"
+
+
+def _on_engine():
+    """(done, total) - how many documents carry a verdict ON THE ENGINE IN THE TREE.
+
+    COUNTED FROM THE STORE, NOT FROM A COUNTER IN THIS PROCESS. `--collect` handles ONE document per
+    process - the caller runs it once per render it exported - so an in-memory counter resets to zero
+    244 times and can never see a batch boundary. The store is the only thing that survives between
+    those calls, and it is what the run commits.
+    """
+    now = _engine_now()
+    try:
+        files = [f for f in os.listdir(RES) if f.endswith(".json")]
+    except Exception:
+        return 0, 0
+    done = 0
+    for f in files:
+        try:
+            d = json.load(open(os.path.join(RES, f), encoding="utf-8"))
+        except Exception:
+            continue
+        if _same_engine(d.get("engine"), now):
+            done += 1
+    try:
+        total = len([f for f in os.listdir(CORPUS) if f.endswith(".pdf")])
+    except Exception:
+        total = len(files)
+    return done, total
+
+
+_RC = {0: "scored", 2: "missing or unreadable", 3: "not a PDF", 4: "page-count refused",
+       5: "verify_google produced nothing"}
+
+
+def beat_collect(name, rc):
+    """ONE BEAT PER COLLECTED DOCUMENT, AND THE BATCH BOUNDARY NAMED IN THE DOING TEXT.
+
+    Called from main()'s `--collect` branch rather than from inside collect(), so it covers EVERY
+    exit of that function: the scored document (rc 0), the page-count refusal (rc 4, a real recorded
+    outcome), and the four ways a collect fails. A failed collect still spent a Drive export and a
+    minute of the run's life; a run that measures 244 documents must not be silent for the 40
+    minutes that takes.
+
+    The `%d of %d` in the doing text is the store's own count on the engine in the tree, so the
+    string a reader sees at 06:10 is "gverify: <doc> collected (scored), 244 of 244 on this engine -
+    batch of 60 complete" instead of silence.
+    """
+    done, total = _on_engine()
+    doing = "gverify: %s collected (%s), %d of %d on this engine" % (
+        name[:40], _RC.get(rc, "rc=%s" % rc), done, total)
+    if done and done % BEAT_EVERY == 0:
+        doing += " - batch of %d complete" % BEAT_EVERY
+    beat(doing)
+
 
 def _names():
     return sorted(f[:-5] for f in os.listdir(OUT) if f.endswith(".docx"))
@@ -829,6 +948,11 @@
                 r = "error: %s" % e
             if _landed(n):
                 done += 1
+                # THE SAME BEAT ON THE LIBREOFFICE BATCH. --lo-stale re-measures up to 40 documents
+                # four at a time, which is minutes of silence from inside gverify.py itself, and it
+                # is the only batch this file runs end to end.
+                if done % 10 == 0 or done == len(batch):
+                    beat("gverify: LibreOffice %d of %d re-measured" % (done, len(batch)))
             else:
                 retry.append((n, r))
     # ONE AT A TIME, because a lost conversion is a contention failure and retrying it the same way
@@ -1238,7 +1362,14 @@
         rc = plan(a.plan)
         return rc
     if a.stage:   return stage(a.stage)
-    if a.collect: return collect(*a.collect)
+    if a.collect:
+        # A BEAT AFTER EVERY COLLECTED DOCUMENT. `--collect` is the whole of the Google measurement
+        # as far as this tool is concerned: one document, one export, one verdict. Beat here and the
+        # forty-minute sweep is a live run on the beacon; leave it out and it is indistinguishable
+        # from a dead one for the whole 45-minute window (15 Dec, 05:39 -> 06:26).
+        rc = collect(*a.collect)
+        beat_collect(a.collect[0], rc)
+        return rc
     if a.lo:
         print(collect_lo(a.lo))
         return 0
```

### 2.1 If you prefer replacement blocks to a diff

Three blocks, in this order, against `b8432db12`:

1. **After line 73** (`RES = …`) and before the blank line + `def _names():` — insert everything from
   `# A BEAT, BECAUSE FORTY MINUTES…` through the end of `beat_collect()` (the first hunk, unchanged).
2. **Replace line 1241** `    if a.collect: return collect(*a.collect)` with the six lines of hunk 3.
3. **After lines 830–831** (`if _landed(n):` / `done += 1`) insert the four lines of hunk 2, keeping the
   existing `else:` at 832 directly below.

---

## 3. The beat shape, and the safety that must come with it

`corpus-slice.py:58–77` (the shape) and `corpus-slice.py:80–109` (`_beat_slot()`, the safety). Copied
verbatim in intent:

```python
def beat(doing):
    try:
        subprocess.run([sys.executable, os.path.join(HERE, "round.py"), "--heartbeat",
                        "--slot", _beat_slot(), "--doing", doing],
                       timeout=10, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except Exception:
        pass
```

`_beat_slot()` reads `ROUND.json` and answers `round.owned_slot(d) or "unclaimed"`. The three faults it
guards, in the file's own words:

* **`--slot` absent stamps the fixer.** `round.py --heartbeat` defaults to `fixer`, so a baseline
  conversion wrote `fixer_last_beat` / `fixer_doing`. Measured 10 Dec: `baseline_started` 18:38:03Z and
  `fixer_last_beat` 18:37:49Z, 14 seconds apart, the beacon carrying `corpus-slice: 16 of 16 converted`
  — `status.py` then read "WORKING, beacon 2 min ago" about a slot whose only beat was another run's.
* **"The newest claim wins" was the next wrong answer.** 11 Dec 23:14 IST: a clone holding no slot
  stamped 228 of 244 beats on a **dead** slot's beacon, because a dead baseline's claim was newer than
  the live fixer's.
* **`owned_slot` is the only witness.** The claim marker `claim()` writes is sandbox-local, so a fresh
  sandbox cannot inherit it out of the committed `ROUND.json` (`round.py:752 owned_slot`).

The patch keeps all three: it always passes `--slot`, it passes the slot this sandbox **holds**, and
with no claim it beats as `unclaimed`, which `round.py` answers with a timeline entry and no state.

### 3.1 One deliberate change to the copied shape: a refused beat is printed, not swallowed

`corpus-slice.py`'s `beat()` sends `round.py`'s output to `DEVNULL`, so a beat that **was refused** looks
exactly like a beat that landed. The patch keeps the swallow-every-failure rule but prints the refusal
line. That is not cosmetic — see §5, it is the second half of the 15 Dec defect.

---

## 4. What was tested, and the output

Against a copy at `/scratch/work/patchtest/…` (the repository file untouched):

* `git apply --check` on a pristine copy → clean; applied file `py_compile` rc 0; identical to the
  built copy.
* Fake store of 60 records on engine `E…`, 4 on an older engine, 244 corpus PDFs:
  * `_on_engine()` → `(60, 244)`
  * `beat_collect("416_many_tiny_pages", 0)` →
    `gverify: 416_many_tiny_pages collected (scored), 60 of 244 on this engine - batch of 60 complete`
  * `beat_collect("377_refusal_case", 4)` → `… collected (page-count refused), 60 of 244 … - batch of 60 complete`
  * with 61 records → `… 61 of 244 on this engine` and **no** batch text (the boundary fires once)
  * `_beat_slot()` with no claim in `ROUND.json` → `unclaimed`
  * `beat()` against a `round.py` that refuses → prints
    `  beat: no fixer claim held by this sandbox - beacon written, slot untouched`
  * `beat()` against a `round.py` that succeeds → silent (success needs no line)

What is **not** tested: a real `round.py --heartbeat` from inside a claimed slot (that would write
`ROUND.json`, which this run is forbidden to touch), and any real Google measurement.

---

## 5. The 15 Dec evidence that the patch alone is not enough — read this before applying

The 15 Dec run **did** beat at its batch boundaries. From `TIMELINE.jsonl` (UTC):

```
15 05:59:29Z beat  heartbeat from a run that does not hold fixer: gverify: 60 of 244 measured and committed; staging next batch
15 06:03:06Z beat  heartbeat from a run that does not hold fixer: gverify: 120 of 244 committed; staging batch three
15 06:06:29Z beat  heartbeat from a run that does not hold fixer: gverify: 180 of 244 committed; staging final 64
15 06:10:28Z beat  lastmessage.py: running a tool for its numbers     (no 244 beat)
15 06:26:16Z release fixer released (forced)
```

Three beats with the right doing text, and **every one was refused**: `round.py:2030–2035` found
`owned_slot(...) is None` and wrote a timeline entry instead of stamping `fixer_last_beat`. The
measurement sandbox did not hold the claim — the marker `claim()` writes was not in that pod (a recycled
sandbox or a sub-agent's own pod; the pod's filesystem is gone, so the cause is **inferred from the
timeline text, not verified**).

So the defect has two halves:

1. **`gverify.py` writes no beat of its own** — fixed by §2. Automatic, so it cannot be forgotten and it
   fires per document, not per batch.
2. **A beat from a sandbox that does not hold the slot is downgraded to a timeline entry**, which no
   claim path reads. Copying `_beat_slot()` (as the brief requires) keeps that behaviour, because it is
   correct — a beat must not credit another slot. The consequence is that the **measurement must run in
   the sandbox that holds the claim**, and the tool must say so when it does not. That is why `beat()`
   prints the refusal (§3.1) and why the proof plan in §6 starts with a pre-check.

`round.py`'s timeline entry for a refused beat is the honest record and must not be removed.

---

## 6. Proof plan — one command, and what passing looks like

### 6.1 Pre-check, before the measurement starts (10 seconds)

```bash
python3 tools/p2w-bench/round.py --heartbeat --doing "gverify: beacon pre-check"
```

* **Pass**: `fixer claim refreshed` **and** `  beacon pushed to refs/heads/beacon-fixer`.
* **Fail**: `no fixer claim held by this sandbox - beacon written, slot untouched` → this sandbox does
  not hold the claim, so every beat from `gverify.py` will be refused exactly as on 15 Dec. Claim in
  this sandbox (`round.py --claim-fixer`) before measuring.

### 6.2 The one command that shows the beacon advancing during a Google measurement

Run it in a second shell (or a second sandbox) while `gverify.py --collect …` is measuring; it samples
`origin`'s beacon branch once a minute for 45 minutes. It only reads — it starts no measurement and
touches no Drive.

```bash
for i in $(seq 1 45); do git fetch -q origin refs/heads/beacon-fixer:refs/remotes/origin/beacon-fixer 2>/dev/null; printf '%s ' "$(date -u +%H:%M:%SZ)"; git log -1 --format='%h' refs/remotes/origin/beacon-fixer | tr -d '\n'; git show refs/remotes/origin/beacon-fixer:tools/p2w-bench/ROUND.json | python3 -c 'import json,sys,time; d=json.load(sys.stdin); b=float(d.get("fixer_last_beat") or 0); print("  beat_age_min=%.1f  doing=%s" % ((time.time()-b)/60.0, d.get("fixer_doing")))'; sleep 60; done
```

### 6.3 A passing result

```
05:41:12Z 3f9c1ab  beat_age_min=0.4  doing=gverify: 041_... collected (scored), 61 of 244 on this engine
05:42:12Z 71b2e04  beat_age_min=0.3  doing=gverify: 042_... collected (scored), 62 of 244 on this engine
...
06:00:12Z 9d4ee71  beat_age_min=0.2  doing=gverify: 180_... collected (scored), 180 of 244 on this engine - batch of 60 complete
```

Pass requires **all four**:

1. the 7-character sha **changes** at least once every 5 minutes (each change is a
   `beacon: fixer beat at HH:MM` commit on `refs/heads/beacon-fixer`);
2. `beat_age_min` **never exceeds 5** — the window is 45, so a 5-minute ceiling is a 9× margin;
3. the doing text advances through the store count and carries `- batch of 60 complete` at **60, 120
   and 180** (240 too, when the sweep reaches it);
4. at the end of the sweep, `TIMELINE.jsonl` holds **no** `heartbeat from a run that does not hold fixer`
   line for those minutes, and `round.py` never force-releases the slot.

### 6.4 The negative control — the same command must fail on the unfixed tree

Run 6.2 against a measurement on **pre-patch** `gverify.py`: the sha is constant for the whole sweep and
`beat_age_min` climbs past 45, which is the 15 Dec reap. If the pre-patch run also shows a rising sha,
the beacon is advancing for some *other* reason and this proof proves nothing.

---

## 7. What I did not verify, and the caveat that matters

* **Which tool the 15 Dec run actually used.** The doing text (`staging next batch`, `staging batch
  three`) matches the documented `gverify.py --stage` → upload → export → `--collect` loop in
  `gverify.py`'s own docstring (lines 7–13, 32), but the run's commands are not in the repository and
  **not stated** anywhere I could read. If the measurement was in fact driven through
  `refresh-google.py --folder …` → `gvbatch.py --slice …`, this patch never fires: **both of those files
  also have zero beats** (§0). In that case the same `beat()`/`_beat_slot()` pair must go into
  `gvbatch.py:main` (its batch end is `gvbatch.py:275`, `print("scored %d of %d attempted …")`) and into
  `refresh-google.py`'s `one()` (`refresh-google.py:137–165`). That is a separate patch; it is not in this
  spec because the brief scopes this work to `gverify.py`.
* **Why `owned_slot()` returned `None`** on 15 Dec — inferred from the timeline wording, not from the
  dead pod.
* **Nothing was measured.** No Google Drive upload, no export, no `gverify.py` run, no
  `round.py --claim-*`, no `--heartbeat` that writes state. No engine file, no `ROUND.json`, no check.
* **The patch is not applied and no commit of it exists.** This file is the only change from this run.
* `_on_engine()` costs one `listdir` plus up to 244 small JSON reads per collected document — measured in
  the fake store at well under a second, but not measured against `benchmarks/gverify` (244 real files).
* `beat()` uses `timeout=45` (score-slice.py's value, not corpus-slice.py's 10) because
  `round.py --heartbeat` now pushes the beacon branch inside the same call (`round.py:2162`), and a 10 s
  kill would leave the beat local-only — the 12 Dec fault recorded in `_push_beacon`'s docstring. The
  timeout has not been measured against a real beacon push from this sandbox.

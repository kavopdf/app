# Read-only audit — 18_displacement attempt 71 (commit 939dea2b5 + state commit d0e57fdb0)

Audit run: 2026-12-30, pod time ~10:10–10:20 UTC.
Repo audited: `kavopdf/app` at `d0e57fdb0` (HEAD). Nothing was modified, committed or pushed;
every command below is a read (plus the read-only reports the tools themselves print).

**Pod note:** `/scratch/work/CS` did not exist on this pod at the start of the audit, and
`/scratch/input`, `/scratch/saved`, `/scratch/repos` were empty. The repo was cloned from
`https://github.com/kavopdf/app` into `/scratch/work/CS` so the tools could be run. The
consequence is that this pod has **no corpus** (no `corpus/*.pdf`, no `.docx` output directory),
which is why `regress.py --check` ends in a refusal here — see §3.

---

## 1. `python3 tools/p2w-bench/gverify.py --report`

Exact lines printed:

```
  244 verified | 40 pass every check offered | 204 fail at least one | 0 refused (page count)
  current against the engine in the tree (617f6a1e08ffe11c): google 244 of 244, libreoffice 238 of 244
    of those, carrying the engine stamp itself: google 4 of 244, libreoffice 4 of 244
    CLEAN on google      1 measured on THIS engine + 39 carried from older engines = 40
    CLEAN on libreoffice 2 measured on THIS engine + 74 carried from older engines = 76
  NOT BUILT HERE: 244 of 244 verdict(s) carry a word/document.xml hash whose .docx is not on this pod
  refused (page count), both gates: google 0 of 244, libreoffice 0 of 244
  page count: 244 of 244 record(s) carry both numbers; 0 do not
```

| figure | value |
|---|---|
| Google clean | **40** of 244 (1 measured on this engine + 39 carried) |
| LibreOffice clean | **76** of 244 (2 measured on this engine + 74 carried) |
| refused (page count), Google | **0 of 244** |
| refused (page count), LibreOffice | **0 of 244** |

Independent recount straight off the store (`failed == []` in `benchmarks/gverify/*.json` and
`benchmarks/gverify-lo/*.json`): Google **40/244**, LibreOffice **76/244**, refused field present
in **0** records of either store. Agrees with the tool.

The claim "Google clean 40 of 244, LO 76, refused 0/0" is **confirmed**.

Caveat the tool prints itself and the commit message does not: only **4 of 244** Google records and
**4 of 244** LibreOffice records carry the engine stamp of the tree (`617f6a1e08ffe11c`); the other
240 are "current" only in the weaker sense that their `word/document.xml` hash is the hash the tree
build emits. And **244 of 244** verdicts carry a docxml hash whose `.docx` is not on the pod, so
none of it could be re-derived here.

---

## 2. `python3 tools/p2w-bench/truthnow.py`

```
  TRUTH  clean 40 of 244
  engine 617f6a1e08ffe11c
  measured  25 min ago
  CURRENT  newest measurement is 25 min old; every row is current against the engine in the tree
```

- clean: **40 of 244** — agrees with gverify.
- engine: **617f6a1e08ffe11c** — agrees with `regress.engine_fingerprint("docx")` computed directly
  (`617f6a1e08ffe11c`) and with the commit's claim.
- age: **25 min** (newest measurement 09:46 UTC, i.e. the attempt-71 measurements).

---

## 3. `measure_gate.py` and `regress.py --check`

### measure_gate.py — READY

```
docx   243/244 scored, 1 exempt, 0 blocking, 244 expected
round  measurement 1, machine 1
engine docx 617f6a1e08ffe11c, tree 617f6a1e08ffe11c
READY - every document measured
```

**READY**, and the exempt document is `416_many_tiny_pages` (declared in `EXEMPT.json` with a
reason, not hidden). Matches the claim "docx table re-measured 243/244 ... measure_gate READY".

### regress.py --check — **REFUSED on this pod**

```
  engine fingerprint : 757d8f2678821690
  scope of the change: docx   (scope.py: scope: docx)
  docx bytes : no usable changed-list (DOCX-CHANGED.json is committed and unmodified, ...)
  ... (243 BASELINE rows) ...
  google-leg : 4 of 244 results carry the engine in the tree, 240 do not
  lo-leg     : 4 of 244 results carry the engine in the tree, 240 do not
  docx: no document got worse, and no new one joined the debt
  docx: 174 document(s) are frozen in tools/p2w-bench/DEBT-SNAPSHOT.json ...
  debt ratchet: 174 document(s) frozen in tools/p2w-bench/DEBT-SNAPSHOT.json
  debt ratchet: no document joined or deepened the debt
  txt : not re-measured - the tree is the engine the table was measured on (e8a03dcfe268f70d)
  corpus : could not be built (1) - the .docx checks cannot run
    no corpus PDFs found - run corpus-fetch.sh first
  google-safe : SKIPPED - refused: no .docx output directory - run p2w.py first
  REFUSED. This commit would land a regression or an unmeasured engine.
```

Reading of the refusal (important — it is **not** evidence of a regression):

- Every substantive clause it could evaluate **passed**: no document got worse, no document joined
  or deepened the debt, the 174 frozen debt rows are intact, the txt leg is out of scope.
- `fail` is set only because `corpus-convert.py` returned non-zero (exit 1: "no corpus PDFs found")
  while `scope` is non-empty. `regress.py:2512-2516` only forgives that when there is no engine
  change. This pod has no corpus and no `.docx` output directory, so the corpus clause and the
  google-safe clause cannot run here.
- **Therefore the claim "regress.py --stamp/--check PASS" is neither confirmed nor contradicted
  by this audit — it is unverifiable on this pod.** It is consistent with the clauses that did run.
- `--stamp` was not run (it writes).

Also worth recording: `regress.py` prints `engine fingerprint : 757d8f2678821690`, which is
**not** `617f6a1e08ffe11c`. That is not a defect: it is `engine_fingerprint(None)` (format-agnostic),
while the docx fingerprint is `engine_fingerprint("docx")` = `617f6a1e08ffe11c`. Computed both:
`docx 617f6a1e08ffe11c`, `txt e8a03dcfe268f70d`, `none 757d8f2678821690`.

### txt gate

`python3 tools/p2w-bench/txt_gate.py` → exit 0:

```
  txt: 244 scored | 243 clean (99.6%) | 1 failing
  docx untouched: benchmarks/RANKING.csv is f54e09295f0f5d66, unchanged by this gate
```

Claim "txt gate PASS" **confirmed** (exit 0, docx table untouched by the gate).

### selfcheck (state commit's claim: "221 tools, 0 broken")

```
221 tool(s), 5 start, 0 do not  (1 s)
  221 of 221 parse clean
```

`SELFCHECK.json` written by that commit: `{"at":"2026-12-30T10:05:40Z","broken":{},"ok":5,"total":5}`.
**Confirmed.**

---

## 4. `attempt.py --show 18_displacement`

(Note: `attempt.py --show 18_displacement` is rejected — `--show` takes no argument. The class is
selected with `--class 18_displacement --show`.)

Last history entry:

```
at      = 2026-12-30 15:35
moved   = 4
completed = 0
outcome = kept
total   = null
changed.last_engine_commit = "30dec fixer: 18_displacement attempt 71 KEPT ..."
```

Verdict: **kept ✓, moved 4 ✓** — the history row matches the commit.
But the record is *not* clean:

| field | value in ATTEMPTS.json | should be |
|---|---|---|
| `attempts` | **70** (was 69, +1) | the record it just wrote is labelled **"attempt 71"** — the counter and the label disagree by one |
| `last_moved` | **6** | **4** — not updated by this attempt (still attempt 70's value) |
| `last_moved_from` | `google` | unchanged |
| `last_attempt` | **`2026-12-30T08:29Z`** | stale (that is the attempt-69 timestamp); `last` is `30 Dec 15:35` |
| `last_engine` | `939dea2b5` | correct (updated) |
| `total` | **`null`** | 244 — the commit title itself reads "4 of None" |
| google count | **no such field exists** | the commit title claims "google 1"; nothing in ATTEMPTS.json records a google figure |
| `ratchet_at` / `ratchet_docs` | `29 Dec 20:34` / **0** | not updated by this attempt |
| `status` / `state` | `PARKED` / `open`, `park_reason` = "no progress in the last 12 attempts" | unchanged, and now stale against a kept attempt |

So: the attempt is recorded as kept with **moved = 4**, and "google 1" is *substantively* true
(405_sheet_music_lyrics gained one Google check — see §5) but it is **not recorded** in
ATTEMPTS.json anywhere. The class-level `last_moved: 6` and `last_attempt: 08:29Z` are stale, and
`total: null` means the "4 of N" line is incomplete.

`classpick.py` corroborates the moved count: "1 attempt(s) since 2026-12-30 15:05 moved 4
document(s)". `RUN.json` corroborates too: `attempts 2, class 18_displacement, docs_improved 4,
kept 1`.

---

## 5. The four changed records

All four Google records carry `engine: "617f6a1e08ffe11c"` and `at` 2026-12-30T09:46:2x–34, and all
four carry a `docxml` that equals the tree's `benchmarks/DOCX-HASHES.json` entry exactly
(`record.docxml == DOCX-HASHES[doc]` → True for all four). So **yes, the four records are the tree
engine's docxml (current)** — they are the only 4 records in the store carrying the tree engine
stamp, in both the Google and the LibreOffice store.

| doc | Google before → after | claimed | LO | LO before → after |
|---|---|---|---|---|
| `315_gazette_notification` | 42/42 → **42/42**, `failed: []`, n_out 0 | "stays CLEAN 42/42" ✓ | 41/42, `failed: ['18_displacement']` | 41/42 → 41/42 (unchanged) ✓ |
| `316_contract_with_schedules` | 46/47 → **46/47**, n_out 30 → **19**, worst_dy 34.3 → **9.75** | "46/47, n_out 19, worst 9.8" ✓ | 46/47 `['18_displacement']` | 46/47 → 46/47 ✓ |
| `370_offer_letter` | 46/47 → **46/47**, n_out 26 → **24**, worst_dy 15.83 → **10.67** | "46/47, n_out 24, worst 10.7" ✓ | 47/47 clean | 47/47 → 47/47 ✓ |
| `405_sheet_music_lyrics` | 37/42 → **38/42**, `46_text_crossing_rule` left the failed list | "38/42, +46_text_crossing_rule" ✓ | 42/42 clean | 42/42 → 42/42 ✓ |

- Google `failed` for 405 now: `17_matched_runs, 18_displacement, 45_char_accuracy,
  60_text_column_right_edge` — 46_text_crossing_rule is gone. **"google 1" confirmed.**
- **0 Google checks lost** across the four: passed counts are 42, 46, 46, 38 before and after,
  and no new check appears in any `failed` list. ✓
- **LO checks unchanged on all 4** ✓ (the failed sets are identical before and after).
- **LO share5 rises: 315 4.23 → 5.21 and 370 6.14 → 8.61** ✓ — verified in
  `benchmarks/RANKING.csv` (after: 5.21 / 8.61; before, from `939dea2b5^:benchmarks/RANKING.csv`:
  4.23 / 6.14). Both are named in `DEBT-JUSTIFIED.json` and both levels were frozen in
  `DEBT-SNAPSHOT.json` (4.23 → 5.21, 6.14 → 8.61, `taken_at` 2026-12-30 10:03). ✓
- `checks_stamp`: all 244 Google records carry `sha1:7f52ee3e28ef4e46` — no check-code staleness.

**The "before" numbers are honest.** For all four documents the pre-commit record's `docxml`
equals the pre-commit tree's `DOCX-HASHES` entry (checked: True for 315, 316, 370, 405), so the
comparison is against the same bytes even though those records were measured on 27 Dec on an older
engine (`dc5072e4a11656a6`) rather than on the immediately preceding tree engine
(`7bea03028c7a2966`).

---

## 6. Pipeline stage as the tools report it now

`pending.py | head -8`:

```
  note: 1 proven fix(es) are inside a topic group, not listed twice
PENDING (112) - real, recorded, and DEFERRED. The gate is the frozen snapshot, not this list ...
  of these: 110 closeable by a patch (scored, failing a check), 0 blocked on a Google
            measurement (page_count_refused - no check to pass), 2 with no verdict
  55 row(s) SKIPPED by the skip rule and not counted above.
112 a fixer can take; 0 need a decision (pending.py --decisions); 74 closed by a measurement ...
```

`snapshot.py | tail -5`:

```
    regression:legal-pleading-us-02
    regression:312_affidavit_stamp_paper
    regression:eq-mixed-06
    regression:39_small_caps_letter_spacing
    regression:78_mixed_english_devanagari_line
```

(snapshot header: "snapshot taken 2026-12-07 17:06: 68 frozen, 0 still open, 112 deferred (added
since)" … "the snapshot is CLEAR - the gate is open, new document work may start".)

`classpick.py`:

```
  clean now                            : 40 of 244
  ceiling, skipped classes stay skipped: 244 of 244   (goal 243)
  documents held back by a skipped class: 0
suggest : 18_displacement
because : staying on 18_displacement (195 documents, .docx): 1 attempt(s) since 2026-12-30 15:05 moved 4 document(s) | next run: the .txt half
```

**Stage: the gate is open (snapshot CLEAR), the pipeline is still on 18_displacement**, with 112
pending rows deferred (110 closeable, 2 with no verdict), 0 blocked on a Google measurement, and
the rotation suggesting 18_displacement again. `clean now 40 of 244` agrees with everything else.

Note: one earlier invocation of `classpick.py` in this audit answered `suggest : t18_structure`;
two later invocations answered `suggest : 18_displacement`. The suggestion is not stable across
invocations within minutes.

---

## 7. Regressions, stale stamps, and claims the store contradicts

Nothing here proves attempt 71 wrong on the substance. The numbers it claims are the numbers the
store holds. What follows is what the store contradicts or leaves stale.

### A. `DOCX-CHANGED.json` / `DOCX-HASHES.json` — the manifest was a stale, reverted-build stamp, and the commit carries 5 changed documents, not 4

- `git show 939dea2b5^:benchmarks/DOCX-CHANGED.json` → `"changed": []`, `"at":
  "2026-12-30T04:48:40"`, **`"engine": "5ff76e96bfc1f1db"`**. But the engine stamp in the tree
  before this commit (`939dea2b5^:tools/p2w-bench/txt/ENGINE-STAMP.json`) is
  **`7bea03028c7a2966`** (attempt 69, commit 8466b236a). So the manifest the gate consumes was
  stamped with a build that is not the engine in the tree — `5ff76e96bfc1f1db` is attempt 70's
  *reverted* engine.
- Diffing the two hash tables across the commit
  (`939dea2b5^:benchmarks/DOCX-HASHES.json` → `939dea2b5:benchmarks/DOCX-HASHES.json`) yields
  **5** differing documents: 315, 316, 370, 405 **and `415_inline_images`**.
  `415_inline_images` is not attempt 71's: its record was measured at 2026-12-30T08:07:14 on
  engine `7bea03028c7a2966` (attempt 69) with `docxml fe168f29535632c8…`, and attempt 69's commit
  `8466b236a` never updated `DOCX-HASHES.json` (that file's last four commits before this one are
  939dea2b5, d23f6d70a, f56c74470, 0418e9386). So attempt 71's commit swept up attempt 69's
  missing manifest entry.
- Consequence: `DOCX-CHANGED.json` in the tree lists `"changed"` and `"todo"` with **5** entries
  (including `415_inline_images`), while the commit message says "4 of 244 word/document.xml
  moved". Relative to the pre-commit *tree engine* (`7bea03028c7a2966`) the claim of 4 is the
  correct one; relative to the pre-commit *manifest* it is 5. Both numbers are in the tree at the
  same time, which is a contradiction a reader cannot resolve from the store alone.
- `regress.py --check` says so out loud: "docx bytes : no usable changed-list (DOCX-CHANGED.json
  is committed and unmodified, so it describes the change that wrote it, not this build)".

### B. `benchmarks/STATE.json` — the ratchet verdict is vacuous

The state file this commit rewrote says:

```
 "ran_at": "2026-12-30T10:02:59",
 "engine": "8466b236a+dc7f420ceb",
 ...
 "ratchet": { "baseline_docs": 243, "current_docs": 0,
              "regressions": [], "improvements": [], "disappeared": [ ...all 243 documents... ] },
 "verdict": "OK: no regressions against baseline"
```

- `current_docs` went **243 → 0**, `disappeared` went from **0 entries to all 243 documents**,
  and the verdict stayed `"OK: no regressions against baseline"`. A comparison against zero
  current documents cannot support that verdict: it reads as a pass while comparing nothing.
- `layers.ground_truth` flipped `"pass"` → `"not-run"`; `layers.txt_checks` flipped `"available"`
  → `"not-run"`; the whole `layers.census` block (`"status": "ok"`, with its counts) and the
  top-level `"signatures"` block were deleted from the file. `layers.measurement` stayed `"ok"`
  (243 of 243, complete).
- `publish_notes` in the same file asserts "corpus stamp engine 617f6a1e08ffe11c == tree
  617f6a1e08ffe11c", while the top-level `"engine"` field is `"8466b236a+dc7f420ceb"` (a
  commit-derived id, not the fingerprint). The file carries two different engine identities and no
  note explaining the difference.

### C. `ROUND.json` — the fixer's own "doing" line is stale

`tools/p2w-bench/ROUND.json` (touched by the state commit, which only bumped `fixer_last_beat`)
still says `"fixer_doing": "p2w.py: scoring 303_discharge_summary (8 in this pass)"` and
`"fixer_engine_at_claim": "8466b236a"` — attempt 69's engine commit, not the tree's `939dea2b5`.

### D. ATTEMPTS.json internal inconsistencies

See §4: `attempts: 70` against a record labelled "attempt 71"; `last_moved: 6` against `moved: 4`
in the row it just wrote; `last_attempt: 2026-12-30T08:29Z`; `total: null`; no field carries the
"google 1" the commit title advertises; `ratchet_at` still 29 Dec 20:34 with `ratchet_docs: 0`;
`status: PARKED` with `park_reason` "no progress in the last 12 attempts" now sitting next to a
kept attempt.

### E. Claims that could not be checked here

- "regress.py --stamp/--check PASS" — the tool refuses on this pod for want of a corpus (see §3).
- "4 of 244 word/document.xml moved" — cannot be re-derived, because none of the 244 `.docx`
  files exist on this pod (`gverify.py --report` says so itself: "NOT BUILT HERE: 244 of 244").
  What *is* checkable is that exactly 4 documents' hashes changed between the pre-commit tree
  engine and the committed table, once 415_inline_images is attributed to attempt 69 — which is
  what the records show.

### F. Nothing found that contradicts the headline numbers

- Google clean 40/244 ✓, LO 76/244 ✓, refused 0/0 ✓ (tool, and independent recount of both stores).
- measure_gate READY, 243/244 scored, 1 exempt, 0 blocking ✓.
- txt gate exit 0 ✓; selfcheck 221 tools, 0 broken ✓.
- The four records carry the tree engine's docxml and the claimed numbers (405 38/42, 316 46/47
  n_out 19, 370 46/47 n_out 24, 315 42/42) ✓.
- 0 Google checks lost on the four ✓; LO checks unchanged on all four ✓; LO share5 rises 315
  4.23→5.21 and 370 6.14→8.61 ✓, both justified and frozen ✓.

---

## Bottom line

The attempt-71 claims that a tool prints are reproduced exactly: Google clean 40 of 244, LO clean
76 of 244, 0 refused on both renderers, measure_gate READY, txt gate PASS, and the four records
hold the numbers claimed (405 38/42, 316 n_out 19 worst 9.75, 370 n_out 24 worst 10.67, 315
42/42), with 0 Google checks lost and LO checks unchanged.

What does not hold up is the bookkeeping around it: the docx change manifest in the tree is a
stale stamp of a reverted build (`5ff76e96bfc1f1db`, not the tree's `7bea03028c7a2966`) and lists
5 changed documents where the commit says 4 (the fifth, `415_inline_images`, is attempt 69's change
whose manifest entry was never written); `benchmarks/STATE.json` declares "OK: no regressions
against baseline" while comparing 243 baseline documents against 0 current ones; and ATTEMPTS.json
records moved 4 but leaves `last_moved: 6`, `last_attempt: 08:29Z`, `attempts: 70` beside a record
labelled attempt 71, and `total: null`, with no field carrying the "google 1" in the commit title.

## Open questions:

- Whether `regress.py --check` actually returned PASS on the fixer's pod. It cannot be run here:
  the corpus (`corpus/*.pdf`, the `.docx` output directory) is not on this pod, so the tool refuses
  for want of inputs. Every clause it could evaluate passed.
- Whether the four `word/document.xml` hashes in `benchmarks/DOCX-HASHES.json` are what the tree
  engine really emits. Re-deriving them needs `corpus-convert.py --ensure` and the corpus PDFs,
  neither of which exists here; this audit could only check that the records' `docxml` equals the
  committed hash table.
- Which of the two "engine" identities in `benchmarks/STATE.json` (`8466b236a+dc7f420ceb` vs
  `617f6a1e08ffe11c`) is intended to be authoritative — the file does not say.

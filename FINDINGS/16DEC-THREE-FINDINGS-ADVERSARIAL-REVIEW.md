# Adversarial review — three 16 Dec findings at ab0380b24

Repository: `kavopdf/app`, `git clone --depth 1`. `tools/p2w-bench/OWNERSHIP.md` read first.
Engine tree: `app/src/main/java/com/kavopdf/app/engine/`.

**Note on the diff.** `ab0380b24` is the **root commit of this clone** (the only commit a `--depth 1`
fetch carries), so `git show ab0380b24` returns the whole tree, not a focused diff. The gate change was
therefore reviewed as it stands in `tools/p2w-bench/postcommit-gate.sh`, compared against
`tools/install-gate.sh` (which installs the pre-commit and pre-push hooks) and against
`tools/p2w-bench/round.py` (which makes the beacon commits).

Verdict: **all three files need correction.** Two contain a false claim, all three contain an
overstatement, and all three present as new work the repository had already measured — in one case
twice, and in one case on the same day by the other slot.

---

## FILE 1 — THE LINE-BOX ARM IS REFUTED AT CORPUS SCALE

### 1.1 FALSE — `1.18` is not the constant the writer emits

> line 24: `natural = round(1.18 * size * 20)            twips, the constant the file already carries`

`1.18` is `GOOGLE_LINE_EM` (`DocxWriter.java:192`) and its own javadoc says it is **not** written:

> "This constant is only ever used to PREDICT the overrun on a page that would otherwise be refused
> for its page count - **it is never written into the XML**." — `DocxWriter.java:186-192`

The writer's natural line box is `LINE_FACTOR = 1.15f` (`:181`), used by `flowLinePt()` (`:6251`,
`natural = max(4, size * LINE_FACTOR)`) and at `:5959`. The repository says the same thing in its own
words: `ATTEMPTS.json` → `00_page_count.last` — *"the writer charged one 1.15 em constant"*.

**Change to:** `natural = round(1.18 * size * 20) twips - GOOGLE_LINE_EM, the constant the file
documents as a prediction it never writes into the XML (the writer's own natural box is LINE_FACTOR,
1.15 em).`

### 1.2 FALSE as a statement about the page — the identity does not survive the rewriters

> lines 28-29: ``before' + line' = before + line`, so every reader that honours `lineRule="exact"` lays
> the same advance`

True of the pair `spacing()` emits. Not true of the page: five post-emission rewriters take twips out of
`w:before` **only**, and `foldTopGapIntoMargin` converts `w:before` into a page margin:

| function | definition | scans |
|---|---|---|
| `shaveToFit` | `:982` | `BEFORE` only (`:998`) |
| `shaveEvenly` | `:1045` | `BEFORE` only (`:1061`), cap `Σ min(v,128)` (`:1081-1086`) |
| `shaveLastGap` | `:1323` | `w:before` |
| `shaveLastBodyGap` | `:1359` | `w:before` |
| `shaveGapThatCanPay` | `:1480` | `w:before` |
| `foldTopGapIntoMargin` | `:3320` | `w:before="([1-9]\d*)"` (`:3332`), zeroed `:3346` |

The arm moves Δ out of `w:before` and into `w:line`, so the pool these five draw on shrinks by ΣΔ and
`shaveEvenly` can turn a shave that fired at HEAD into a no-op. Both renderers see the shaved bytes.

**Change to:** ``before' + line' = before + line`, so the declared pair is unchanged - but five
post-emission rewriters (shaveToFit, shaveEvenly, shaveLastGap, shaveLastBodyGap, shaveGapThatCanPay)
take their twips out of `w:before` alone, so the arm shrinks the pool they draw on by ΣΔ and a page HEAD
brought onto the paper by shaving S twips is left S − pool twips over.`

### 1.3 ARITHMETIC — the two numbers in §5 are wrong, in opposite directions

> lines 71-75: "A line whose box grows by `natural - line` therefore has its ink
> `(1 - LINE_BASE) * (natural - line)` higher: 0.45 pt at 8.5 pt type with a 44-twip delta (1.3 px at
> 150 dpi, under the bar) and 2.35 pt at 10.5 pt type with the 235-twip hairline delta (4.9 px at 150
> dpi, **exactly on the `share@5px` bar**)."

Three defects:

1. **0.45 pt at 8.5 pt is not what the writer's constants give.** At 8.5 pt, `natural = 1.18·8.5·20 =
   201` tw and `hairlinePt(8.5) = 0.069·8.5 = 0.5865 pt = 11.7` tw, so Δ = **189 tw = 1.89 pt**, not 44
   tw. `FINDINGS/AUDIT-LINE-BOX-REPARAMETERISATION-16DEC-agent.md` §3 already prints the correct pair:
   *"1.89 pt at 8.5 pt type and 2.35 pt at 10.5 pt"*. (A 44-twip Δ is reachable only on a page `fitPage`
   has squeezed, box down to `room` ≥ `ascent = 0.8·size` = 136 tw at 8.5 pt — not the typical line.)
2. **1.3 px is wrong at 150 dpi.** 0.44 pt × 150/72 = **0.92 px**. `pixel-score.py` fixes
   `DEFAULT_DPI = 150` (`:64`), which is the grid `share5` is counted on.
3. **4.9 px is under the bar, not "exactly on" it.** `share5` is the share of ink more than 5 px from
   where the page drew it (`regress.py:17-19`). 2.35 pt = 4.90 px registers **nothing**. The sentence
   uses a sub-threshold number to claim a tail that reaches the threshold — and that tail is then asked
   to explain share@5 rises of 19.50 → 34.80 (`mutual-fund-statement`) and 28.83 → 36.30
   (`electricity-bill`), which a ≤4.9 px uniform shift cannot produce.

**Change to:** "…has its ink `(1 - LINE_BASE) * (natural - line)` higher — 1.89 pt at 8.5 pt type and
2.35 pt at 10.5 pt, i.e. 3.9 px and 4.9 px at 150 dpi, both under the 5 px bar."

And then the §5 explanation of the 32 documents must be re-derived: the baseline term is at or below the
bar, so it is not the term that produced the measured share@5 rises. Per the repository's own audit of
this arm the damage is §1(a) the shave pool, §1(b) `foldTopGapIntoMargin`, §1(c) `resync` — none of which
is the sentence's term.

### 1.4 OVERSTATED — "nothing buys both" does not follow from one unscoped arm

> lines 79-83: "The shift cannot be given back. Adding it to `w:before` restores the baseline and
> lengthens the LibreOffice advance by the same `0.2 * delta`, which is the one thing that would add LO
> refusals — and LO refusals are the second gate. So the arm's price is intrinsic: **making the two
> renderers agree on the advance of a line whose declared box is smaller than its natural line height
> moves that line's ink, and nothing buys both.**"

The first half is **correct and already in the file being audited**: `DocxWriter.java:317-338` documents
this exact term — `b += Math.round((1f - LINE_BASE) * (boxTw - lineTw))`, gated as `p2w.autoFirst` — and
measures its LO price: *"Measured on the 13 Google refusals this run: with it,
Prakashan_Print_Fidelity_Handbook goes 10 -> 11 sheets in LibreOffice."*

The conclusion is what fails. "Intrinsic" is a claim about the whole arm space, argued from one arm that
was applied unscoped, when the repository's own audit of the same arm names three specific, avoidable
mechanisms (shave pool, `foldTopGapIntoMargin`, `resync`) that read `w:before` alone. Also, under the
engine's own model the 0.2Δ **does not accumulate** — it is one shift of the first affected baseline —
which is exactly why the LO leg reads 0.000 pt median, and it weakens "moves that line's ink" as the
arm's general price.

**Change to:** "The term cannot be given back for free: adding it to `w:before` restores the baseline and
lengthens the LibreOffice advance by 0.2·delta (measured: `DocxWriter.java:335-338`, Prakashan 10 -> 11
sheets with it). That closes this arm, not the class: the repository's own audit of it attributes the
damage to the shave pool, `foldTopGapIntoMargin` and `resync`."

### 1.5 FALSE — the control does not isolate the flag

> lines 66-67: "`measure1.py` converts from the PDF and does not run the carrier merge, so this control
> isolates the flag from every other difference in the run."

The control differs from the arm build in **two** ways — the flag and the merge — so it cannot isolate
the flag. What the five agreeing scores show is that the merge is inert on those five documents. And the
sentence collides with the third finding's central claim: if a no-merge control reproduces the committed
table exactly, then either the committed table was not measured on a merged file (contradicting FILE 3
§1) or the merge is inert there. The file asserts both and reconciles neither.

**Change to:** "`measure1.py` converts from the PDF and does not run the carrier merge, so it differs from
the arm build in two ways; the five scores agreeing shows the merge is inert on those documents, not that
the control isolates the flag."

### 1.6 The live numbers are on two different engines and three different denominators

> lines 4-8: "Tree engine at the start and at the end: `19282927258e6ed6`. Corpus 244, one exempt. Live
> numbers read off the tools, not remembered:
>     gverify.py --report   Google 13 pass every check, 8 refused (page count) of 242
>     classpick.py          STAGE A - 9 Google refused, 0 LibreOffice refused"

Measured against the store in `benchmarks/gverify/` (244 records):

* exactly **9** records are `page_count_refused`, and **all nine** are stamped `7cef7b3b4a2da27c`,
  15 Dec 16:01–16:22 — **not** the tree engine;
* exactly **8** of the 244 records are on `19282927258e6ed6` at all.

So "8" and "9" are not the same quantity and neither is stated with its engine. Under OWNERSHIP §4b ("a
number is only true for the engine it was measured on") both lines are unusable as written, and the
headline "9 -> 7" is a claim about a set of nine refusals that lives on the previous engine.

**Change to:** give each number its engine and its denominator, and state which of the nine is not in
gverify's eight and why the denominator is 242 when the corpus is 244 with one exempt.

### 1.7 Headline conflation (lower priority)

> title: "2 GOOGLE REFUSALS COST 32 DOCUMENTS' INK"

The 32 is `regress.py --check`'s *"debt ratchet: 32 document(s) move the debt and are NOT justified in
this commit"* (`regress.py:754`) — documents that move the **pixel** debt, of which `rank.py` called 7
worse. "32 documents' ink" reads as 32 documents damaged; the tool's own word is "move the debt".
Suggest: "2 GOOGLE REFUSALS COST 32 DOCUMENTS' PIXEL DEBT".

---

## FILE 2 — THE POST-COMMIT GATE UNDID EVERY BEACON

### 2.1 FALSE — "no state commit can smuggle a document change past the gate"

> lines 40-42: "One file outside that directory and the commit is judged exactly as before. The engine,
> the writer, the benchmarks and the corpus are all outside it, so no state commit can smuggle a document
> change past the gate."

Everything below is under `tools/p2w-bench/`, i.e. inside the exempt directory:

* **the gate itself** — `regress.py`, `postcommit-gate.sh`, `scope.py`;
* **the gate's inputs** — `txt/RANKING-TXT.csv` and `txt/RANKING-TXT-BASELINE.csv` (the `.txt` table
  `regress.py --check` compares, `regress.py:58-59`), `DEBT-JUSTIFIED.json` (`:454`, the file that
  licenses debt), `DEBT-SNAPSHOT.json`, `GATE-SNAPSHOT.json`;
* **the producer and the measurers** — `corpus-convert.py`, `build-engine.sh`, `gverify.py`,
  `score-slice.py`, `rank.py`, `pixel-score.py`, `measure1.py`, `gpage-local.py`;
* **documents** — `PROBE-03DEC/*.docx`, `FINDINGS/evidence-07DEC-wline/*.docx`.

**Is it possible? Yes, and in two commits with no path outside the directory:**

1. commit A, subject `beacon: fixer beat at 19:43`, paths `tools/p2w-bench/ROUND.json` +
   `tools/p2w-bench/DEBT-JUSTIFIED.json` naming the document about to move → path test passes, gate
   skips;
2. commit B, the engine change → `regress.py --check` runs and passes, because the debt it would have
   refused is now justified.

Same trick in **one** commit by editing `tools/p2w-bench/txt/RANKING-TXT.csv` (the table `--check`
compares) or `tools/p2w-bench/regress.py` (the checker), under a `beacon:` subject.

**Change to:** "One file outside that directory and the commit is judged exactly as before. But that
directory is not only state: it holds the gate and the checker, the `.txt` table `regress.py --check`
compares, `DEBT-JUSTIFIED.json`, the conversion and build scripts and the measurement tools - so a
`beacon:`-subject commit can move the gate's own inputs, or the engine's flags, and be skipped."

### 2.2 FALSE as a general statement — "it cannot change a document"

> lines 32-34: "The gate exists to stop an **unmeasured document change** reaching main. A beacon commit
> carries `ROUND.json`, `TIMELINE.jsonl` and a beat - it cannot change a document."

True of the beacon `round.py` writes, which is path-limited to seven state files
(`round.py:635-637`: `ROUND.json`, `RUN.json`, `TIMELINE.jsonl`, `TRACE.md`, `HANDOFF.json`,
`HANDOFF.md`, `RUN-LOG.md`). Not true of "a beacon commit" in general: the subject is self-declared and
nothing in the hook verifies that `round.py` wrote it, and the directory contains `.docx` probes.

**Change to:** "A beacon commit written by `round.py` carries `ROUND.json`, `RUN.json`, `TIMELINE.jsonl`,
`TRACE.md`, `HANDOFF.json`, `HANDOFF.md` and `RUN-LOG.md` - it cannot change a document. The subject
alone proves nothing: any commit can be titled `beacon:`."

### 2.3 The "load-bearing" test is the other one

> lines 34-35: "The fix skips the check only when **both** hold, and the second test is the load-bearing
> one:"

Backwards. `round.py` already names exactly seven state files in its beacon pathspec, so for a genuine
beacon the path test adds nothing. What actually decides is the **first** test — a self-declared subject
that nothing verifies. The second test only catches a commit that mixes state with real work; it cannot
catch a commit that keeps its work inside the exempt directory, which is where the gate and its inputs
live.

**Change to:** "…and the first test is the load-bearing one, because the subject is self-declared; the
second test stops a commit that mixes state with work outside the directory, and nothing else."

### 2.4 FALSE — the cause was already named, twice, with the fix

> lines 27-28: "Neither named the cause; this run watched it happen and then watched the fix work."

`tools/p2w-bench/BLOCKERS.md` names it twice:

* **04 Dec 23:19**: *"the pre-commit hook refuses EVERY commit, including a state commit"*, quoting the
  identical line — `ENGINE CHANGED (docx): table measured on 070054f9fae91c57, the tree is
  ea8e0248e6d72c51` — and: *"the hook is not scoped to the files a commit touches"*;
* **06 Dec 18:45**: *"the post-commit gate refuses a RESULTS commit, and the results win … The gate is not
  scoped to the files a commit touches, so it refuses every commit on this tree, exactly as recorded
  04 Dec 23:19"* — with the workaround recorded (`git -c core.hooksPath=/dev/null`) and **the fix
  prescribed**: *"the gate should skip the engine-stamp and docx-marks legs when `scope.py` says the
  change is neither `docx`, `txt` nor `engine`."*

`tools/p2w-bench/scope.py` exists and already makes that classification. So this run built a second,
cruder implementation of a fix specified twelve days earlier, and cited neither entry.

**Change to:** "Both name the symptom. `BLOCKERS.md` names the cause twice - 04 Dec 23:19 and 06 Dec
18:45 - with this same `ENGINE CHANGED` line and the same fix ('skip when `scope.py` says the change is
neither docx, txt nor engine'); `scope.py` already exists. This run implements a path-prefix version of
that fix and watches it work."

### 2.5 OVERSTATED — "why it is not a weakened gate", given the escape hatch it depends on

> lines 53-57: "`P2W_SKIP_PUSH_GATE=1` is needed for the push itself: the beacon push goes to
> `refs/heads/beacon-fixer`, not to `main`, but the pre-push hook gates every ref. That is the second
> half of the same defect and it is left as it is, because the escape hatch is documented in the hook
> itself and prints a line when used"

The escape hatch is not per-ref. `install-gate.sh:67-70` returns 0 before the hook ever looks at what is
being pushed:

```
if [ "${P2W_SKIP_PUSH_GATE:-0}" = "1" ]; then
  echo "pre-push: GATE SKIPPED by P2W_SKIP_PUSH_GATE=1 - this push is unmeasured" >&2
  exit 0
fi
```

So the workflow this file verifies and recommends — `P2W_SKIP_PUSH_GATE=1 round.py --heartbeat` — sets,
in that shell, the one variable that removes the **only** check standing between an unmeasured engine and
`main`. A run in its 43-minute measuring window that then pushes its engine change has no gate at all.
That is a weakened gate, whatever the post-commit hook now does; the section title is wrong.

**Change to:** "`P2W_SKIP_PUSH_GATE=1` is needed for the push itself … but the hatch skips the gate for
**every** ref, not just the beacon ref (`install-gate.sh:67-70` returns before the ref is read), so a run
that exports it and then pushes `main` has no gate on the way out. That is the remaining hole in this
fix and it is bigger than the one closed."

### 2.6 Minor

* line 11: "which is the 43-minute window every engine change needs" — no measurement of 43 minutes is
  given here, and FILE 1 measures a full 244-document conversion at 1.5 min. "not stated".
* lines 59-62 ("For the next run") correctly says `GATE-REVERTED.txt` is staged by the hook; note that
  `git add GATE-REVERTED.txt` at `postcommit-gate.sh:66` runs **after** `git reset --soft HEAD~1`, so the
  marker is left staged in the index for the next commit — the file's own advice ("should not ride into a
  commit with real work") is a consequence of the hook, not of the run.
* "The pre-commit hook is untouched" is true and is itself a defect: the identical unscoping remains
  there, which is why `round.py` has to pass `--no-verify` to beat at all.

---

## FILE 3 — THE CORPUS IS NOT THE ENGINE'S OUTPUT

### 3.1 OVERSTATED — the call is not the fold, and `anchorShape` is not untreated

> lines 7-8: "`corpus-convert.py` calls `_merge_carriers()` on every converted file
> (`merge-anchor-carriers.py`)"

Two problems. `_merge_carriers` is `corpus-convert.py`'s **own** function (`:467`), which imports
`merge-anchor-carriers.py` as a module — not a call to that script. And it swallows every exception:

```
except Exception as _e:
    # ... this still returns 0 and the conversion continues.
    _sys.stderr.write("carrier merge failed on %s: %s: %s\n" ...)
    return 0
```

The cache key is written regardless (`write_key(...)` runs straight after). The repository measured
exactly this failing silently on 03 Dec: *"two documents the merge should fold still carried 25 and 36
carriers after a corpus run that calls this helper, while the same helper called by hand folds both
(25->1, 36->1)"*. So "calls it on every converted file" is true and does not entail "every converted file
is folded".

> lines 10-12: "the `shape()` path folds per page into `ctx.shapeCarrier` and `flushShapes()` writes one
> paragraph, but the `anchorShape()` path was never given the same treatment."

False. `anchorShape()` folds into `ctx.shapeCarrier` on the column-page path: when `ctx.inColumn` is true
the run is moved into the carrier and the cell keeps only an empty paragraph
(`DocxWriter.java:8235-8270`, `StringBuilder out = ctx.inColumn ? new StringBuilder(4096) : sb;` …
`ctx.shapeCarrier.append(out, runAt, runEnd + 6);`). What is true is that the **body** path writes one
`<w:p>` per anchored shape.

**Change to:** "…the `shape()` path folds per page into `ctx.shapeCarrier` and `flushShapes()` writes one
paragraph, and `anchorShape()` does the same for a box hoisted out of a column-page cell
(`DocxWriter.java:8235`), but the body path still writes one `<w:p>` per anchored shape."

### 3.2 FALSE — "every Google page count in `benchmarks/gverify/` is measured on the merged file"

> lines 24-27: "**The benchmark scores a file the app does not produce.** Every Google page count in
> `benchmarks/gverify/` is measured on the merged file."

This contradicts the finding's own §3, which says `eq-matrix-05` still carried 37 carriers in `p2w/out` at
the start of this run — a stored verdict on an unmerged file. It also contradicts
`FINDINGS/PAGE-COUNT-REFUSED-VERDICTS-PREDATE-THE-MERGE-03DEC-fixer.md`, whose whole subject is that
*"the eight page-count refusals have never been measured on a merged .docx"* (the merge reached
`convert_shard` at 08:37 UTC on 03 Dec, after three commits that wired it only into `convert_one`). What
the store shows today is that every record was re-measured 15-16 Dec, so the claim is true of the
**current** store and false as a general statement about the directory.

**Change to:** "Every Google page count in `benchmarks/gverify/` is measured on the merged file *since the
15 Dec re-measure*; before that, the eight refusals were measured on a .docx the merge never touched
(`PAGE-COUNT-REFUSED-VERDICTS-PREDATE-THE-MERGE-03DEC-fixer.md`)."

### 3.3 ARITHMETIC / ATTRIBUTION — the counts do not reconcile, and the per-carrier charge is wrong by 16×

> lines 32-36: "A document converted before the merge was fixed keeps its carriers until the engine
> moves, because the conversion cache is keyed on the engine and the PDF, not on the post-processor. That
> is why `eq-matrix-05` still carried 37 carriers in `p2w/out` at the start of this run while
> `merge-anchor-carriers.py --dry-run` said it would fold 32 of them."

* **37 − 32 = 5**, not the **3** this same file reports as the merged count two paragraphs earlier, and
  not the **35** that `FINDINGS/UNTRIED-ARMS-VS-THE-NINE-REFUSALS-16DEC-agent.md` arm A1 records for the
  same file on the same day (`grep -c 'w:line="1" w:lineRule="exact"'` = 35) and that this file itself
  measures as the raw `ConvertAll` output. Three counts, no reconciliation.
* The cache explanation is also **incomplete**: a merge that failed silently leaves the carriers and is
  never retried, because `write_key` runs anyway (see 3.1). The cache is not the only way a document
  keeps its carriers.
* **The charge.** Lines 24-27 rest on the merge docstring's "about 0.83 pt" per carrier. The repository's
  own measurement of `eq-matrix-05` says Google lays **13.3–23.0 pt** per carrier
  (`THE-SIX-SINGLE-SHEET-OVERFLOWS…-16DEC-relay.md` §2.3: *"the 17 on page 1 span 449.75 → 841.20 pt
  (23.0 pt each) and the 17 on page 2 span 394.67 → 621.27 pt (13.3 pt each)"*). At 0.83 pt the whole
  difference is 27 pt; at 13.3 pt it is ~426 pt, which is what the 205.5 → 621.3 pt gap (415.8 pt)
  actually is. The file never states the charge, and the one number it inherits is wrong for this
  document by an order of magnitude.

> line 29-31: "The unmerged file measured 621.3 pt of ink on page 2 in the same session - three times the
> overflow"

621.3 and 205.5 are `gpage-local.py`'s `lastpage_ink_bottom` — **y coordinates**, not amounts of ink
(`gpage-local.py:92`). "Three times the overflow" should be "three times as far down the sheet". The
comparison itself is sound; the words are not.

**Change to:** "…carried 35 carriers in `p2w/out` at the start of this run, which `merge-anchor-carriers.py
--dry-run` would fold to 3; Google charges 13.3-23.0 pt for each, not the 0.83 pt the merge's docstring
assumes, which is why the merged file's last ink sits at 205.5 pt down page 2 and the unmerged one's at
621.3 pt."

### 3.4 REDISCOVERY — the mechanism, the per-document evidence and the fix were all already in FINDINGS/

| this file's claim | already measured, same day or earlier |
|---|---|
| the 35 anchor-only carriers are `eq-matrix-05`'s deciding construct | `THE-SIX-SINGLE-SHEET-OVERFLOWS-ARE-SIX-MECHANISMS…-16DEC-relay.md` §2.3 — 35 paragraphs, per-carrier 23.0/13.3 pt, deficit 10,621 tw = 531.06 pt, *"Real content, invented cost"* |
| the fix belongs in the engine, folding at emission | `UNTRIED-ARMS-VS-THE-NINE-REFUSALS-16DEC-agent.md` arm A1 — *"write the 35 body paragraphs of `eq-matrix-05` that contain nothing but a `wp:anchor` as one paragraph (or into `ctx.shapeCarrier`, `DocxWriter.java:5036-5055`)"*, with its refutation test |
| the benchmark measures a file the app does not produce | `PAGE-COUNT-REFUSED-VERDICTS-PREDATE-THE-MERGE-03DEC-fixer.md` — the whole file: the merge exists because `anchorShape()` writes one carrier per box, was wired only into `convert_one` for three commits, and the eight refusals *"have never been measured on a merged .docx"* |
| the merge can fail and the file be keyed anyway | `corpus-convert.py:501-514`, measured 03 Dec (25 and 36 carriers left) |

What is genuinely new here is **the corpus-wide count, 1,381**, and the framing that the merge is a
benchmark-only construct. The file presents the rest as discovery ("**Measured, not read**") and cites
none of the four.

**Change to:** the subtitle, and add a paragraph naming §2.3, arm A1 and the 03 Dec finding, with 1,381
stated as the one number that is new.

---

## Question 2 — is the line-box arithmetic right?

**The premise: yes.** `LINE_BASE = 0.8f` (`DocxWriter.java:401`) and it is measured, not assumed
(`:394-400`: seven box heights × four faces, `boxHeight - baselineY` = 0.2 of the box to within 0.05 pt).

**The algebra: yes, and it checks.** A line's baseline is `box_top + before + 0.8·box`. With
`before + line` held constant and the box growing by Δ, `box_top` falls by Δ and the baseline moves
`−Δ + 0.8Δ = −0.2Δ` — i.e. `(1 − LINE_BASE)·Δ` **up**. The finding's formula and sign are correct.

**The conclusion does not follow, for three reasons.**

1. **It does not accumulate.** Under the same model the Δ cancels out of the advance
   `0.2·line_above + before + 0.8·line` whenever the line above is re-parameterised too, so what is left
   is a single shift of the first affected baseline — which is exactly why the finding's own LO read is
   0.000 pt median. A one-off ≤2.35 pt shift is not a mechanism for share@5 rises of 15 points.
2. **"Cannot be given back without lengthening the LO advance" is right, but it closes this arm, not the
   class.** The repository already measured that term and its price (`:335-338`). "Nothing buys both" is
   an assertion about all scoping, made from one unscoped arm, against the repository's own audit
   (`AUDIT-LINE-BOX-REPARAMETERISATION-16DEC-agent.md` §1(a)-(d)) which names three rewriters that
   read `w:before` alone — a scoping question with an obvious test the run did not make.
3. **The numbers in the sentence are wrong** (§1.3 above): 1.89 pt not 0.45 pt at 8.5 pt; 0.94 px not
   1.3 px at 150 dpi; 4.9 px is below the bar, not on it.

One further check the file should have made and did not: `LINE_BASE` is the **engine's** model, and
`FINDINGS/09DEC-LINE-BOX-…-fixer.md` (final section) says the model is what the 100-document damage
falsifies — *"the residual is `(1 - LINE_BASE) * (line - prevLine)` only if LibreOffice's baseline really
is at `LINE_BASE * line`; the 100-document damage says it is not."* The file states the model as settled
and never mentions the contradiction.

## Question 3 — what was already measured (rediscovery list)

1. **The 0.2Δ arithmetic, with the same two numbers.** `AUDIT-LINE-BOX-REPARAMETERISATION-16DEC-agent.md`
   §1(b) and §3, same day, other slot: *"the first baseline moves by `(1 − LINE_BASE)·Δ = 0.2Δ` — 1.89 pt
   at 8.5 pt type, 2.35 pt at 10.5 pt … That is under the 5 px the displacement check resolves, which is
   exactly why the finding's 6-of-6 pixel screen read 'same'."* FILE 1 §5 re-derives it and gets the
   8.5 pt number wrong.
2. **The corpus-scale refutation of this construct.** `09DEC-LINE-BOX-AT-GOOGLE-LAYS-IT-FIXES-23-IN-
   GOOGLE-REFUTED-ON-LO-fixer.md` measured the 1.18-em box with the difference taken out of `w:before`
   over the full corpus: Arm A **107 documents worse, net share5 +983.1**; Arm B (clamped to the pitch)
   **100 worse, +749.4**. Its "WHAT A NEXT RUN SHOULD DO INSTEAD" prescribes exactly the arm 16 Dec built
   (apply where the pitch can pay). The 16 Dec corpus number is new; the closure is the second closure of
   a class already closed.
3. **"A negative `w:before` is a page break in LibreOffice."** Attempt 81 — `LAST-MESSAGE.md:179-183` and
   `FINDINGS/16DEC-THE-FLOORED-LINE-IS-A-FULL-LINE-IN-GOOGLE-AND-NEGATIVE-BEFORE-IS-REFUTED-16DEC-fixer.md`
   (*"a paragraph carrying a negative `w:before` starts a new sheet in LibreOffice, 108 of them, 30
   sheets"*). Uncited.
4. **The gate's unscoping and its fix.** `BLOCKERS.md` 04 Dec 23:19 and 06 Dec 18:45, with the identical
   `ENGINE CHANGED` line and the `scope.py` fix. FILE 2 says neither existing finding named the cause.
5. **The carriers.** Six-overflows §2.3, arm A1, and the 03 Dec finding — see 3.4.

## What I could not verify here (no corpus, no Drive, no engine build in this sandbox)

* the Google page counts and per-document ink figures (13 pass / 8 / 9 / 9→7 / 205.5 / 621.3 pt / 138.7);
* the share@5 table, the "120 of 244 changed" byte count, "1,381 carriers folded", the LibreOffice page
  counts, and the 1.5-minute conversion;
* that the arm's code was what the file describes (it is reverted; `grep -rn lineBox` finds the property
  only in `FINDINGS/`, `REPORT.md` and `LAST-MESSAGE.md` — confirmed, and consistent with §6).

Everything asserted above is from the tree: `DocxWriter.java`, `corpus-convert.py`, `merge-anchor-
carriers.py`, `postcommit-gate.sh`, `install-gate.sh`, `round.py`, `regress.py`, `pixel-score.py`,
`gpage-local.py`, `variant-convert.py`, `benchmarks/gverify/*.json` (244 records), `ATTEMPTS.json`, and
the named findings.

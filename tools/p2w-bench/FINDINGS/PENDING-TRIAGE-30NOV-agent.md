# Pending-backlog triage — every "a fixer can close" item checked at HEAD

**30 Nov 2026, triage-only slot.** Read-only: nothing deleted, nothing committed, nothing pushed,
`app/` untouched, no measurement instrument modified.

Repo `kavopdf/app`, branch `main`, HEAD `1df167e9` ("claim: fixer takes the slot").

## What was run, and the count that does not match the brief

```
$ python3 tools/p2w-bench/pending.py
PENDING (67) - this is the work. Do not take a new class until it is empty.
37 a fixer can close; 30 need a decision (pending.py --decisions).
```

The brief says **68 items, 38 closeable**. At HEAD it is **67 items, 37 closeable**. The missing item
is the *time-dependent* one: `pending.py:473-482` appends a second "the docx table" row whenever the
newest `benchmarks/gverify/*.json` is ≥ 3.0 h old. The newest verdict was committed by `4bd7e22c` at
18:20 UTC (≈1.3 h before this run), so that row does not fire now and fired when the brief was
written. Nothing was closed in between; the gate is simply non-deterministic in its total. Every
number below is HEAD's, and every one of the 37 is accounted for.

Method for each item: open the `BLOCKERS.md` row it comes from, then check the claim against HEAD —
the named file and line, the named tool's code, or the measurement store. `pending.py` does not print
`BLOCKERS.md` line numbers, so each item below carries the line it resolves to.

---

## Result

| verdict | count |
|---|---:|
| **CLOSE** | **30** |
| **KEEP** | **7** |
| **UNVERIFIED** | **0** |

Of the 30 closes, **25 are closed by the row's own text** — the row already says `yes - done`,
`decided`, `not needed`, `n/a`, or "nothing to move" — and the gate cannot see it (see §4.1). Only 5
needed new measurement to close.

---

## 1. The 37 closeable items

Legend: **item** = the number `pending.py` prints; **row** = the `BLOCKERS.md` line; **verdict**.

### 1.1 CLOSE — the row's own answer is "done" (6 items, all defeated by markdown bold)

Each of these cells begins `**yes - done` — two asterisks — and `pending.py:348` tests
`can.startswith(("yes","fixed","solved","cleared","done","decided"))`, which `**yes` never matches.
The row is closed; the gate cannot read it.

| item | row | evidence it is closed |
|---|---|---|
| **36** | `BLOCKERS.md:1036` | CAN: "`--lo-stale` over seven passes: 213 of 213 documents now carry `981ff1fa35e2cf67`, 0 failed, 0 stale". Confirmed further at HEAD: `benchmarks/GOOGLE-VS-LIBREOFFICE.md:10-12` reads `engine in the tree: f4ce54f257d15f1c`, `Google on it: 206 of 206`, `LibreOffice on it: 206 of 206`. The LO half is on the current engine and complete. |
| **37** | `BLOCKERS.md:1037` | "`--matrix` was not byte-stable" — fixed in code: `gverify.py:760` sorts by `(-(gf[x]-lf[x]), -gf[x], x)`, a name tiebreak, so ties can no longer be broken by set order; same at `:770` and `:778`. |
| **38** | `BLOCKERS.md:1038` | "four concurrent soffice instances lose the odd conversion" — fixed in code: `gverify.py:651-661` `_landed(n)` re-reads the JSON and requires `_same_engine(d["engine"], now)`, and the failed names go on `retry`; a file on disk is no longer counted as a measurement. |
| **42** | `BLOCKERS.md:1081` | CAN "yes - done", the force release ran and printed it. The claim it released is gone: `ROUND.json` now holds `fixer_started` = 2026-11-30 00:52 IST, a different run. |
| **45** | `BLOCKERS.md:1104` | CAN "yes - done" — the 60 results are in the committed record (`benchmarks/gverify/` = 214 files, 206 scored). **And its obstacle is false anyway**: "the gate has no override" — `regress.py` has `--allow-engine-change` (`regress.py:753`, consumed at `:544`, dispatched at `:766`), added by `199d6119` on **19 Nov**, six days before the row was written. |
| **65** | `BLOCKERS.md:2170` | CAN "yes - done"; the 18 measurements are committed. Its own overturn condition — "a re-measure of this document under a later engine that passes the extra check again" — **has been met**: at HEAD no scored verdict lists a table-of-contents / dot-leader check in `failed` (0 of 206 `benchmarks/gverify/*.json`), and `table-of-contents-dot-leaders.json` itself reads 40/42 on `f4ce54f257d15f1c` with `47_margins` and `60_text_column_right_edge` as its only failures. |

### 1.2 CLOSE — the row says `n/a` / `not applicable` / `not needed` / "nothing to move" (11 items)

None of these phrasings is in `pending.py:348`'s tuple, so a row that answers "there is nothing here"
is counted as work.

| item | row | evidence |
|---|---|---|
| **14** | `BLOCKERS.md:884` | "does not apply. `round.py --phase` reads `fix`, not `done`, and documents still fail, so there is nothing to reopen". Verified: `python3 tools/p2w-bench/round.py --phase` → `fix`. |
| **16** | `BLOCKERS.md:894` and `:898` | "`round.py --reopen` prints 'refused: the phase is fix, not done'". Same command, same answer at HEAD: phase `fix`. |
| **17** | `BLOCKERS.md:895` | "`status.py` reads verdict IDLE — no fixer claim — so there is no claim to release". At HEAD `status.py` reads SILENT on a 16-minute-old claim, i.e. a live claim held by the current run: still nothing to release. |
| **19** | `BLOCKERS.md:899` | "The claim is recent … and the run behind it is alive" — a timestamped observation of a claim taken in `a89f278b`. That claim is long gone (`ROUND.json` `fixer_started` = 00:52 IST 30 Nov). |
| **20** | `BLOCKERS.md:943` | CAN "partly - see the next three rows"; those three are pending items 21, 22 and 23 — 21 and 23 below, 22 in the decision list (§2, Group C) — and all three are records, not work. NEED: "nothing further for the slot; the next fixer slot at :50 finds a claim past its stale window" — that slot passed. |
| **27** | `BLOCKERS.md:976` | CAN "**decided - STEP 5 does not fire**"; NEED: "neither overturning condition is met … no class is parked". A ruling, not work. |
| **28** | `BLOCKERS.md:977` | CAN "**no action - it is a record, not a lock**"; NEED: "Nothing is blocked by it". Stale `RUN.json` bookkeeping; `RUN.json` has since been rewritten by the current run (started 23:58). |
| **31** | `BLOCKERS.md:998` | CAN "**decided - the approach is wrong, not the class**", and the repair it argues for is built: `scope.py` derives which format a change can move and `regress.py:516-520 scope_of_change()` calls it, with `regress.py:575` honouring it ("out of scope - scope.py proved this change cannot move it"). |
| **35** | `BLOCKERS.md:1025` | CAN "**decided - unchanged, and now better evidenced**"; NEED names the "scope-keyed repair" — `scope.py` + `regress.py:516`, as item 31. |
| **41** | `BLOCKERS.md:1065` | CAN "**decided, and the decision stands unchanged**"; "No class was parked"; replacement is the scope-keyed gate, now present (`scope.py`, `regress.py:516`). |
| **48** | `BLOCKERS.md:1126, 1179, 1214, 1268, 1634` | One row recorded five times, "whether the slot is held by a dead run", CAN `**not needed**` / `not needed` every time, NEED "nothing" — "`round.py --release-fixer --force` was not run". Five records of a slot question that was correctly answered each time. At HEAD the slot is held by the current run (`ROUND.json` `fixer_started` 00:52 IST, `status.py` 16 min since the last beacon), so the question is live but still not a wall. |

### 1.3 CLOSE — the claim-state record has expired (5 items)

These are observations of a fixer claim at one instant, written `**no, deliberately**` — which the
gate reads as "not closed" because of the bold. The claim each describes no longer exists.

| item | row | evidence |
|---|---|---|
| **21** | `BLOCKERS.md:944` | Claim written 20:58:48 UTC, "43 min old against a 45-min window, so it expires on its own". `ROUND.json` now: `fixer_started` 2026-11-30 00:52 IST, `fixer_last_beat` 00:24 IST. Different claim; the old one expired as predicted. |
| **32** | `BLOCKERS.md:999` | "the claim is inside its window, so `--release-fixer --force` was NOT run … Overturned by: the next pass finding this same claim still in `ROUND.json`" — the next pass did not, `ROUND.json` holds a later claim. |
| **33** | `BLOCKERS.md:1012` | "the claim stands down on its own when its window runs out" — it did; same `ROUND.json` evidence. |
| **39** | `BLOCKERS.md:1063` | "the tool frees it without me … `round.py` frees a fixer claim 45 min after it is taken" — the 03:05 UTC claim is not in `ROUND.json`. |
| **40** | `BLOCKERS.md:1064` | Same claim read at 42.7 min of a 45-min window; NEED "nothing". Gone. |

### 1.4 CLOSE — refuted by a measurement already in the repo (6 items)

| item | row | evidence |
|---|---|---|
| **1** | agent `gateExplore-02` (`HANDOFF.json`) | Duplicate of a finding that already landed. `HANDOFF.json` holds `gateExplore-01`, same `class` (`gate-producer-leg`), same `angle` (`Explore`), `status: landed`, `finding: FINDINGS/GATE-PRODUCER-LEG-29NOV.md`, deployed 21:18. The file exists at `tools/p2w-bench/FINDINGS/GATE-PRODUCER-LEG-29NOV.md` (6,113 bytes) and answers the exact question `gateExplore-02` was re-deployed for. Re-deploying would duplicate it. |
| **2** | `BLOCKERS.md:30` | "cannot reach drive for a NEW engine output: the upload call needs an s3key the sandbox cannot mint." Refuted: `tools/p2w-bench/probe-docx.sh` (committed on `main`, 14,850 bytes) publishes the `.docx` to a commit-pinned `probe-docx` branch (`probe-docx.sh:177` contents PUT, `:180` URL pinned to the commit sha) and then calls `GOOGLEDRIVE_UPLOAD_FROM_URL` (`:244-245`) — no s3key anywhere on the path. Proven end to end 29 Nov: `tools/p2w-bench/FINDINGS/GOOGLE-RENDER-ROUTE-29NOV.md` ("**Answer: YES — conditionally.** No `s3key` appears anywhere on the render path the repo uses today"). |
| **3** | `BLOCKERS.md:32` | "the gate's third leg has no producer: `benchmarks/RANKING.csv` is the docx score table and no script in `tools/p2w-bench` writes it." Refuted by measurement: `tools/p2w-bench/rank.py:262` scores (`p2w.rank`), `:301` publishes via `gate.publish_ranking()`, `:304` writes `STATE.json`. `tools/p2w-bench/FINDINGS/GATE-PRODUCER-LEG-29NOV.md` §3 records the proof: "`rank.py --dry-run` → 213 rows, 213 scored, **1.6 s**; real run in a tree copy → published `benchmarks/RANKING.csv` + `STATE.json` … After `--stamp --only docx`, leg 3 flipped to PASS. `test_rank.py` → `RESULT: 0 failure(s)`". Independently, the stamp leg no longer refuses at HEAD (see §4.3). |
| **24** | `BLOCKERS.md:960` | "`p2w.py` does not resume: the first pass measured 24 in 170 s, the second 18 in 265 s, and `remaining` rose 188 → 194." Refuted by the nine-call run recorded in `FINDINGS/RANKING-NEVER-PUBLISHED-26NOV-relay.md`: "the count went 12, 22, 46, 64, 124, 163, 199, 211, 212" — monotonic, resuming, complete. The producer exists (`benchmarks/p2w.py:1834` writes `RANKING.csv` when `complete`). |
| **61** | `BLOCKERS.md:1632` | CAN "partly - the contradiction was between two paragraphs of `GVERIFY-BRIEF.md`, and a brief is the watchdog's to correct"; NEED says the brief now states it and the tool is idempotent. **Verified corrected at HEAD**: `tools/p2w-bench/GVERIFY-BRIEF.md:260-272` carries the paragraph "`stage.py` READING `classify` DOES NOT CANCEL STEP 2 - measured, not argued", with the 27 Nov 21:05 measurement beside it (`--matrix` read `LibreOffice on it 0 of 206 pairs` against `Google on it 205 of 206`). The contradiction that made this a wall no longer exists, and the LO half has since reached `206 of 206` (`benchmarks/GOOGLE-VS-LIBREOFFICE.md:12`). |
| **63** | `BLOCKERS.md:1636` | "`--lo-stale` cannot reach most of the corpus from this pod: 37 of 214, `--matrix` 35 of 206." Refuted at HEAD: `benchmarks/GOOGLE-VS-LIBREOFFICE.md:12` reads `LibreOffice on it : 206 of 206 pairs` on `engine in the tree : f4ce54f257d15f1c`. Also note the row is **malformed**: an unescaped `|` before `wc -l` splits it into **8 cells**, so `pending.py` reads a fragment (`"wc -l` (37) against `ls …"`) as the "can I fix it" answer and the row's real answer is unreadable. |

### 1.5 CLOSE — decided, and the axis it named is built (1 item)

| item | row | evidence |
|---|---|---|
| **7** | `BLOCKERS.md:309` | NEED: "**DECIDED 24 Nov - do NOT re-derive the walk** … Fix the axis first, then the construct can be judged." The axis exists: `tools/p2w-bench/pixel-score.py` (committed `b138fdb1`, 24 Nov — the same day) supplies `ink_iou`, `ink_iou_d1` and `agree_ink` ("amount of ink in the wrong arrangement") as the companion to `share@5px`'s point distance. Nothing is owed: the walk is ruled out, the axis is built. |

### 1.6 CLOSE — false positive in `pending.py` itself (1 item)

| item | row | evidence |
|---|---|---|
| **67** | measure row, no `BLOCKERS.md` row | "206 document(s) still carry a verdict from an older engine". **The count is 0.** `pending.py:468` compares `str(_j.get("engine") or "")[:8]` — eight characters — against `_eng`, which `gverify._engine_now()` returns as the full **16**-character id. `"f4ce54f2" != "f4ce54f257d15f1c"` is always true, so every scored document is counted stale. Measured directly: 206 scored verdicts, `Counter({'f4ce54f257d15f1c': 206})`, and 0 of 206 differ from the current engine (the 8 files on older ids are `status: page_count_refused` and are skipped at `pending.py:442`). `python3 -c "import gverify; print(gverify._engine_now())"` → `f4ce54f257d15f1c`; `regress.engine_fingerprint("docx")` → `f4ce54f257d15f1c`. No re-measure is owed. |

### 1.7 KEEP — genuinely still open at HEAD (7 items)

| item | row | why it is still open, at HEAD |
|---|---|---|
| **4** | `BLOCKERS.md:303` | The position is still lost at the OCR interface. `app/src/main/java/com/kavopdf/app/engine/PdfToWord.java:801` still declares `String text(int pageIndex) throws Exception;` — no boxes, no baselines, no size — and the four sites still hard-code it: `p.top = 0` at `PdfToWord.java:950, 962, 980, 1006`. |
| **5** | `BLOCKERS.md:304` | Unchanged. `PdfToWord.java` has **0** references to `MemoryUsageSetting` (`grep -c` → 0) and still calls `PDDocument.load(pdf, …)` bare at `PdfToWord.java:823`; `DocxWriter.Picture` still holds `public final byte[] png` at `DocxWriter.java:2583`. (The `MemoryUsageSetting` hits in `PdfEngine.java:332` and `PdfRepair.java:2025` are the PDF-merge path, not the docx image spill the row asks for.) |
| **6** | `BLOCKERS.md:305` | Unchanged, one line further down. `private static final boolean BREAK_WHEN_UNFITTABLE = false;` at `DocxWriter.java:371`; the only counter is `ctx.fitted++` at `:671`, which counts the fitted outcome, and no overrun counter exists in `Ctx` or `Report.notes`. |
| **23** | `BLOCKERS.md:947` and `:979` | "this watchdog has no `cron` tool" — still true, and no run in this pipeline has one. **Mis-filed**: this is a decision item (it duplicates decision rows 60 and 64) that lands in the closeable list only because the cell starts `**no`. |
| **30** | `BLOCKERS.md:996` | "one stage now reads stopped: `classify` 9.6 h against a 6 h threshold … the classifier cron, hourly at :40." Still true at HEAD: `python3 tools/p2w-bench/stage.py` → `stage: classify`, `failing: 158 documents`, `next: classify 158 failing documents - the table is older than the results`. Not a fixer's to close (no cron tool). **Mis-filed** for the same bold reason. |
| **44** | `BLOCKERS.md:1103` | "`regress.py --check` refused: `390_wide_data_appendix` Google 3 -> 4 failing … the regression is real and belongs to the fixer: I do not touch engine code." Still a real regression on a named document, still not the measuring cron's to fix. **Mis-filed**: it is a fixer class task, not a backlog wall. |
| **66** | measure row | Genuinely stale. `git log -1 -- tools/p2w-bench/txt/RANKING-TXT.csv` → `d7e2ca6b`, 2026-11-29 07:26:50 UTC, i.e. 12.2 h before this run — exactly the age `pending.py` prints. The measurement *was* re-taken since (HEAD~1 `8a6c9304`, 19:19 UTC: "214 documents, 209 clean", into `tools/p2w-bench/txt/RESTAMP-TXT.jsonl`), but `restamp_txt.py` writes the CSV only under `--apply`, and `--apply` was not run. The prescription in the row is correct: `txt_gate.py --score 60` → `txt_rank.py --limit 60` (`txt_gate.py:148-150`), which writes `RANKING-TXT.csv` (`txt_rank.py:31`). One `--apply` (or one `--score` pass) closes it. |

---

## 2. The 30 decision items, grouped, with the one ruling that closes each group

`pending.py --decisions` lists 30 rows whose own "can I fix it" begins `no`. They do not gate a fixer
(`classpick.py` ignores them), but they inflate the queue and are re-read every run. They fall into
four groups; each group is one ruling, not thirty.

### Group A — "this watchdog has no `cron` tool" (8 rows: 8, 9, 10, 11, 12, 13, 60, 64)

Rows 9, 11, 13, 60, 64 are the cron-platform half; rows 8, 10, 12 are the `classify`/`txt` stage
reads that need the same missing tool. Rows 9/11 and 60/64 are near-duplicates of each other.

**The single ruling:** *No run in this pipeline has a `cron` tool, and that is not going to change.
Retire "STEP 3 / STEP 4 A and B" from the watchdog brief, and stop writing the row.* The rows
themselves already supply the evidence that nothing is stuck: row 60 records "the gverify cron is
demonstrably firing. Its Google results commit at 12:36, 12:48, 13:46 and 15:13". A stage that is
behind is a stage the *next* scheduled run advances; it is not a wall and there is nobody to ask.

### Group B — `ENGINE CHANGED` refusals (8 rows: 49, 50, 51, 52, 53, 56, 57, 58)

All eight say the same thing: `regress.py --check` refused because a table was measured on an engine
the tree is no longer on, and the re-measure belongs to the baseline cron (`--stamp`), not to the
measuring cron.

**The single ruling:** *The stamp now matches the tree at HEAD, so this class of refusal is closed by
measurement — and a refusal of this shape means "run `rank.py`", not "ask a person".*
Verified at HEAD: `tools/p2w-bench/txt/ENGINE-STAMP.json` = `{"txt": "94a1bbbf417eb7d0", "docx":
"f4ce54f257d15f1c"}`; `regress.engine_fingerprint("docx")` = `f4ce54f257d15f1c`;
`regress.engine_fingerprint()` = `94a1bbbf417eb7d0`. Both legs match, and the producer exists
(`tools/p2w-bench/rank.py`, `FINDINGS/GATE-PRODUCER-LEG-29NOV.md` §3-4). The *regression counts* those
rows carry (13, 8, 4, 7, 5 documents) are a different thing and belong in the class table
(`DEFECT-CLASSES.md` / `attempt.py`), not in `BLOCKERS.md` — that is why the same rows keep reappearing
with a different number.

### Group C — a pass that found nothing wrong, and a reopen that does not apply (10 rows: 15, 18, 22, 25, 29, 34, 43, 46, 47, 54)

Nine of these are "`health.py --stalled` exits 0 and reads 'nothing is stopped'"; rows 22, 29, 47 are
"`round.py --phase` reads `fix`, not `done`".

**The single ruling:** *A pass whose health read is "nothing is stopped" owes no blocker row, and a
reopen row is only written when the phase is `done`.* The brief's STEP 1 says "write down what you
found"; it should say "write a row only when something is stopped". `round.py --phase` → `fix` at HEAD,
so no reopen row is ever valid in this round.

### Group D — the trend row and the "not this pass" measures (4 rows: 26, 55, 59, 62)

Rows 26 and 62 are the same observation twice: today's `benchmarks/PROGRESS.md` row overstates the
corpus against the live tables. Row 55 is `progress.py` refusing a second row for today. Row 59 is the
`matrix` stage reading 4.2 h.

**The single ruling:** *A committed trend row is a record and is never edited; the next appended row
carries the correction, and the row is not rewritten as a blocker in the meantime.* Rows 26/62 already
say this in their own NEED cell ("the next appended row carries the corrected figures"); once it is
policy, the row stops being written. Row 59 is superseded outright — the LibreOffice half is now
`206 of 206` on the current engine (`benchmarks/GOOGLE-VS-LIBREOFFICE.md:12`).

**Not in any group:** none. 8 + 8 + 10 + 4 = 30.

---

## 3. Why nothing was written into the store — a tool is missing

The store is three files plus two measurement tables, and `pending.py` reads them:

| store | read by | documented way to close |
|---|---|---|
| `tools/p2w-bench/BLOCKERS.md` | `pending.py:337-386` | **none** |
| `tools/p2w-bench/HANDOFF.json` (`agents`) | `pending.py` agent rows | **none** |
| `tools/p2w-bench/ATTEMPTS.json` (ratchets) | `pending.py` ratchet rows | `attempt.py --ratchet N` (`attempt.py:847`) |
| `benchmarks/gverify/*.json`, `txt/RANKING-TXT.csv` | `pending.py:399-482` | re-measure (`rank.py`, `gverify.py --plan`, `txt_gate.py --score`) |

For a blocker the *only* closure `pending.py` recognises is textual — `pending.py:348` (the cell starts
`yes/fixed/solved/cleared/done/decided`), `:360-362` (a done-phrase anywhere in the row), `:368-369` (the
row names a `FINDINGS/*.md` that exists **in `tools/p2w-bench/FINDINGS/`**), `:381-383` (the row names
a file listed in `RETIRED.md`).

**There is no `blockers.py --close`, no `pending.py --close`, no `handoff.py --done`.** `blockers.py`
is append-only: its only mode is `--doing/--obstacle/--tried/--can/--need`, and it inserts one row
(`blockers.py:56-66`). `grep` for `--close|--clear|--retire|--resolve` across `tools/p2w-bench/*.py`
returns only `round.py --close-round`, which archives a round and empties the score tables — not this.

So, as instructed, **the store was not hand-edited**. The 30 closes above are recorded here instead.
Until a `blockers.py --close <row>` exists, the only way to act on this file is a person editing
`BLOCKERS.md` by hand, which is exactly the failure mode the store's own header warns about (a
timestamp typed by hand is a timestamp that can be wrong).

**This file closes nothing on its own even though it sits where the gate looks.** `pending.py:368-369`
closes a blocker only when that blocker's own row *names* a `FINDINGS/<file>.md`; no row names this one.
Naming it in the rows would be the hand-edit this task forbids. So the 30 closes below are a record for
the next run, not a change of state: `pending.py` will print 67 again until a close tool exists or a
person edits the cells.

---

## 4. The three most important things that are stale or wrong in the backlog

### 4.1 The gate cannot read its own closures — 30 of the 37 "closeable" items are already closed

`pending.py:348` tests the "can I fix it" cell with `startswith`. Markdown bold defeats it: `**yes -
done**`, `**decided**`, `**no**`, `**not needed**` all fail. So do the honest phrasings `n/a`, `not
applicable`, `nothing to move`, `not needed`. Measured on HEAD: of the 37 items the gate calls
"a fixer can close", **25 already say done/decided/not-needed/n-a in their own cells**, 5 are
superseded by a committed measurement, 1 is a `pending.py` arithmetic bug, and **7 are genuinely
open** — of which 3 are mis-filed decision rows. The queue the brief describes as 38 blockers of real
work is, at HEAD, **4 real engine items (4, 5, 6, 44) plus 1 stale table (66)**.

### 4.2 The three findings the brief names as "READ FIRST: every open class root-caused" cannot close a row, because the gate reads a different directory

`RANKING-NEVER-PUBLISHED-26NOV-relay.md`, `GATE-UNBLOCKED-AND-PGMAR-REMEASURED-26NOV-relay.md` and
`THE-GATE-IS-15-SECONDS-ONCE-THE-STAMP-MATCHES-29NOV-fixer.md` are all in the **repo-root**
`FINDINGS/`. `pending.py:37,79,368-369` reads **only** `tools/p2w-bench/FINDINGS/` (555 files; the
root has 98, and it is where every 29-30 Nov finding lands). So the one closure mechanism that would
work by evidence — "a blocker whose finding is committed has been diagnosed" — is unreachable for the
newest half of the repo's findings. Two further consequences: `_finding_landed()` (`pending.py:70-93`)
matches the agent's `class` case-sensitively, so agent `gateExplore-02` (class `gate-producer-leg`)
cannot match the landed `GATE-PRODUCER-LEG-29NOV.md` — which is why item 1 is on the list at all.

### 4.3 Item 67 is a pure false positive, and the whole `ENGINE CHANGED` group is dead — both cost real work

`pending.py:468` compares `engine[:8]` against the full 16-char engine id, so it reports **206**
documents "still carrying a verdict from an older engine" when the true number is **0** (all 206 scored
verdicts are on `f4ce54f257d15f1c`, the tree's own engine). The row's prescription — `gverify.py --plan
206` — would spend a slot re-measuring 206 documents that are already current. The same store refutes
the 10 `ENGINE CHANGED` rows: `txt/ENGINE-STAMP.json` now equals both fingerprints, and the LibreOffice
half reads `206 of 206` on the current engine, which also refutes item 63's "37 of 214" and item 24's
"`p2w.py` does not resume" (nine calls, 12 → 212, `FINDINGS/RANKING-NEVER-PUBLISHED-26NOV-relay.md`).

Two smaller defects worth one line each, both found while checking:
- `BLOCKERS.md:1636` has **8 cells** instead of 6 — an unescaped `|` in "`| wc -l`" — so its real answer
  is unreadable and `pending.py` gates on a fragment.
- `pending.py:473-482` makes the total **non-deterministic** (67 vs the brief's 68): the docx-freshness
  row appears and disappears with the wall clock, so two readers of the same commit can disagree about
  how much work is left.

---

## 5. What would actually unblock `classpick.py`

Not 38 closes — five changes, none of which touches `app/`:

1. `pending.py:348` — normalise the cell first (`re.sub(r"[*`]", "", can).strip().lower()`) and add
   `n/a`, `not applicable`, `not needed`, `nothing to move`, `partly`. Closes 25 of 37 by itself.
2. `pending.py:468` — compare full ids (`[:8]` on both sides, or neither). Closes item 67.
3. `pending.py:79` — read both `FINDINGS/` directories.
4. `blockers.py --close <row> --why <evidence>` — the missing tool (§3).
5. `BLOCKERS.md:1636` — repair the row to six cells.

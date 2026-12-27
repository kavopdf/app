# P2W Fixer - Run Report

**27 Dec 2026 · slot 18:18 → running IST**

## Stage, and the two refusal counts that decide it

**STAGE B** - the frozen snapshot. Google refused **0** of 244 and LibreOffice refused **0** of 244
on the page count, so Stage A is clear; `classpick.py` reads `PENDING FIRST: 2 frozen row(s) still
open: defect-group-big:field, defect-group-big:font`. `snapshot.py`: 68 frozen, **2 still open**,
129 deferred (the live `pending.py` list is 131 and is not the work order).

## The attempt this run carried

**`defect-group-big:column` 9/10 -> 10/10 - the ±10 pt y-window drop in the substitution guard's
pairing. REVERTED, no effect. The row closes by its attempt limit (SKIPPED, 10 of 10).**

The arm (the one the 27 Dec `coluA-01` audit named as the last untried lever):
`tools/p2w-bench/verify_google.py`, `_subst_explains`, `cand = [sb for sb in smap.get(k, []) if
abs(sb[1] - b[1]) <= 10]` -> `cand = smap.get(k) or []` - a render line now pairs with the nearest
source line of the same exact text key at ANY baseline distance. Everything else in the guard is
unchanged.

The population the guard can reach is exactly the documents that fail `60_text_column_right_edge`
in Google - the guard is called only inside the under leg (`verify_google.py:3330`) - so the 39
documents that fail 60 were all re-measured on the new check code (`gcheck.py --tag
p2w-colsplit-27dec --suffix win10a-27dec`, 39 of 39 scored, 0 refused, `checks_stamp`
`sha1:7f52ee3e28ef4e46` -> `sha1:3aba57ef94a8037e`).

| | before | after |
|---|---:|---:|
| Google clean | 28 / 244 | 28 / 244 |
| LibreOffice clean | 75 / 244 | 75 / 244 |
| refused Google / LO | 0 / 0 | 0 / 0 |
| `60_text_column_right_edge` failures (Google) | 39 | 39 |
| records compared by check NAME (244 Google + 244 LO) | 488 | 488 same failed-set |
| checks gained / lost / newly failing | - | **0 / 0 / 0** |

Stop-reason census after the drop (P2W_DBG60 on the 39 cached Google exports): `gcol < 3` x3,
`nohit` (the widest source line's text key occurs nowhere in the render column) x11, `pairs < 3` x5,
face group of 1 x3, ratio spread 0.134 against `SUBST_SPREAD` 0.10 x1, guard never entered (the
`over` leg / `far` net) x16. The window was not the binding constraint on any document. Patch and
the 39 re-measured records restored to HEAD; `regress.py --check` PASS, txt gate PASS.

**Patches in hand: 1. Landed: 0.** **Rows closed: 1** (`defect-group-big:column`, by its 10-attempt
limit). **Attempts: 1**, on `defect-group-big:column` (10/10).

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **28** of 244 |
| **Documents clean in LibreOffice** | **75** of 244 |
| refused, Google / LibreOffice | 0 / 0 |
| measured on this engine | google 244 of 244, libreoffice 244 of 244 (engine `dc5072e4a11656a6`) |

Google is primary; LibreOffice is the second gate and is reported beside it, never alone.

## What remains

Stage B still owes **2 frozen rows**: `defect-group-big:field` (3/10) and `defect-group-big:font`
(5/10). Both audits this run (two sub-agents, read-only) say no untried defensible lever exists:

* **font** - no untried construct makes Google's import carry the TEXT of an anchored text box.
  `wp:inline`, wrap/behindDoc/anchor position, `mc:AlternateContent` + VML fallback, `w:framePr`,
  VML `v:textbox` are all measured and refuted; the `wps:txbx` hoist is spent (10/10). One candidate
  is untried-and-excluded: a duplicate text layer in the body flow (nearest measurement a net loss;
  52 of 244 documents carry `w:txbxContent`).
* **field** - the value is never dropped and never positioned by its rect; the only absolute-y
  constructs (`w:framePr`, `w:position`, `wp:anchor`) are measured-refused and `w:tblpPr` is blocked
  by a measured one-per-page limit against a population of 3 documents / 23 valued widgets.

Stage C stays gated until the snapshot is clear (`classpick.py` exit 3, PENDING FIRST).

## Also this run - Stage D

* `tools/p2w-bench/gcache.py` committed: caches a document's Google export PDF so a check-side arm
  can be re-scored offline with `verify_google.py <src> <export> --docx <docx>` in about a second
  per document instead of a 4-minute Drive round trip. This run scored the 39 exports twice with it
  (HEAD code and patched code) to build the census above.
* `selfcheck.py`: 221 tools, 0 that do not start, every tool parses clean - no broken tool.
* Sub-agents: 2, both returned - the font txbx lever audit and the field lever audit, both committed
  to `tools/p2w-bench/FINDINGS/`.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-27 09:20** - 9.7 h old; nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **242** (99.2%) |
| Failing at least one check | **2** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `fontA-02` | is any untried docx construct making Google carry an | 18:59 | 19:00 | 1 min |
| `fielA-01` | is there an untried engine arm for 51_field_values o | 18:59 | 19:00 | 1 min |

## Timing

| | |
|:--|:--|
| Slot window | 18:18 → running · 43 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 32 |
| Longest silence | **20.8 min** — from 18:19:52, after `pending.py: reading the pending gate` |
| Silences over 2 min | 2 |
| Time with no tool call | **37 min of 42 = 88%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **5 min** | `###` |
| measure or build - a conversion, screen or compile writes no beacon | **37 min** | `###################` |

## Numbers this report is checked against

`gverify.py --report` - 244 verified, 28 pass every check offered, 216 fail at least one, 0 refused;
`gverify.py --matrix` - LibreOffice 75 of 244, Google 28 of 244; `snapshot.py` - 68 frozen, 2 still
open; `pending.py` - 131; `selfcheck.py` - 221 tools, 0 do not start; `regress.py --check` - PASS;
txt gate - GATE PASSED.

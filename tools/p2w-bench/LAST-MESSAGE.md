**03 Dec 2026 · slot 00:05 → running IST · 56 min**

## Progress

| Check-instances passing | **8495** of 9011 (94.3%) on 206 documents |
| Check-instances still failing | **516** |
| Kept attempts vs documents clean | **0** classes with a kept attempt, **60** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - .txt age: measured 9.5 h ago vs nothing re-measures it on a schedule |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.12%** — mean 6.15 → 7.20 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **52** of the **206** re-measured on this engine - **0** of the 206 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (57 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

> No change was kept this run. Nothing was kept because the two things I measured were both
> refuted, and refuting them cost no score pass and no Google round trip. The numbers below say
> what was tried.

## The class I chose, and why

`18_displacement`. Not because the rotation said so — the rotation said `17_matched_runs` and the
classpick suggestion said `17_matched_runs` too. I took 18 because it is the largest single
shape in the corpus (20 documents fail **only** this check) and because the previous slot left it
with a live lead and a 28-minute score pass the next run was told to spend.

The previous handoff's instruction was: *"the next move is selection, not another patch — exclude
from the predicate the documents it cannot help (med_dy beyond ~10 pt), re-derive the accept set,
measure the remainder in Google."* This run tested that instruction and it does not hold. Both
halves of it are wrong, and the measurement that refutes it is cheap.

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 00:20 | **lead** | 0/214 | `!cellPlaced` selector, engine `12330a3f549f5b4f`, whole corpus converted and `word/document.xml` hashed against HEAD: **4 of 214** documents change and the proven win `74_balance_sheet_indented_subitems` is **not one of them** |
| 00:45 | **lead** | 0/214 | cell-level `w:spacing` census of the scoped patch, HEAD vs `e3cd1f96`: **66 of 214** documents rewritten, **2160** cells, **66 of 66** documents shift the LibreOffice baseline **up**, median **-6.02 pt**, range **-1.66 to -8.28 pt** |

Neither is recorded as a failure. Both are measurements that close a direction.

## 1. `!cellPlaced` is refuted — it kills the win

A sub-agent read the guard order in `DocxWriter.table()` and proposed the sharpest version of the
handoff's "selection" idea: a cell placed from the page's own measured baseline has nothing for the
construct to recover, so adding `!cellPlaced` to the predicate should drop the cost documents and
keep the win. That is a good hypothesis and it is wrong.

Measured: the variant changes **4 of 214** documents, and `74_balance_sheet_indented_subitems` —
the only document this construct was ever proven on in Google, 41/42 → 42/42, twice — is not
changed at all. **The win comes from cells that ARE placed from the page's own baseline.**
Placement state separates nothing.

## 2. The LibreOffice cost is structural, not selective

The scoped predicate rewrites `w:before` **down** and `w:line` **up** in the same step, and
LibreOffice charges `before`. Cell by cell:

| document | cells rewritten | before/line HEAD | before/line scoped | baseline |
|:--|--:|:--|:--|--:|
| 74_balance_sheet_indented_subitems | 15 | 328 / 12 | 170 / 170 | **-6.32 pt** |
| 71_invoice_space_aligned_no_rules | 14 | 348 / 12 | 180 / 180 | **-6.72 pt** |
| salary-slip-corporate | 36 | 311 / 9 | 160 / 160 | **-6.04 pt** |
| purchase-order | 2 | 230 / 10 | 120 / 120 | **-4.40 pt** |

Tested on the whole population, not the sample: **66 of 66** changed documents, **2160** cells, and
**every one** moves the LibreOffice baseline up. Zero exceptions. A predicate can choose *which*
documents pay the cost; it cannot choose *whether* they do.

**That is why three consecutive runs have refused this patch, and why `regress.py --check` always
will.** The gate's zero-tolerance rule runs on the LibreOffice proxy, and for this construct the
proxy does not merely hide the Google truth — it inverts it. `74` is the proof: the same bytes take
it to a full pass in Google and move its baseline 6.32 pt up in LibreOffice.

## 3. The scoped predicate reaches only 8 of the 20 documents it exists for

`benchmarks/gverify/*.json` holds 20 documents whose stored Google failure is `18_displacement`
and nothing else. Cross-referenced against the 66-document accept set: **8 reached, 12 not reached
at all.** And the accept set contains **23** documents that already pass `18_displacement` against
those 8 that could become clean — a 23:8 ratio of pure blast radius to possible upside.

One of the twelve is out of reach of any table construct: `70_magazine_drop_cap_photo_caption` has
**0** table rows. Its displacement is a paragraph, not a cell.

**`18_displacement` is not one construct.** A clinical protocol synopsis, a shipping manifest, a
two-table stack and a landscape page are not the same defect as a balance-sheet column of figures.
This class has been worked as one thing for three runs and it is at least two.

## Where the run went, honestly

The slot opened at 00:05. Between 00:05 and 00:30 I deployed one agent — it ran inside the turn
rather than in the background and took 24 minutes of the slot, which is the single biggest cost of
this run and it is mine to own: the brief asks for sub-agents inside the first ten minutes and I
deployed mine at 00:20.

I also lost about 6 minutes to a real trap worth recording: **`corpus-convert.py --force` does not
rebuild the engine.** It caches on a hash of the *source*, so after a source edit it will happily
convert 214 documents with the previous engine's classes and stamp the result under the new
engine's name. My first blast-radius measurement came back "0 of 214 changed" because of exactly
that. `pod-prep.sh` is the step that compiles; nothing else does. The first result in this report
was thrown away and re-measured after that. The second measurement is the one I trust, and it was
cross-checked: the HEAD reference hashes were reproduced from a clean rebuild and matched an
independently produced file on all 214 documents.

## Next run — read this before touching 18_displacement

1. **Do not spend a score pass on any sub-predicate of the cell-box construct.** Two are now dead on
   measurement: `med_dy <= 10` (inert — keeps 3.35 of the 3.96 cost, and cannot touch
   `purchase-order`, which fails `26_text_overlap`, not `18`) and `!cellPlaced` (refuted, kills the
   win). The 66-document accept set is homogeneous: all 66 shift up. There is nothing left to split.
2. **The blocker is the gate, not the patch.** Non-negotiable 3 is written against
   `regress.py --check`, which is LibreOffice. A construct that is Google-positive and
   LibreOffice-negative is structurally unlandable. The work is a Google leg with its own tolerance.
   If one is built, render `71_invoice_space_aligned_no_rules`, `purchase-order`,
   `salary-slip-corporate` and `600_reviewed_invoice_with_annotations` — `74` is already proven.
3. **Split the class.** 12 documents that fail only `18_displacement` are untouched by any cell-box
   rewrite. Start from `306_clinical_protocol_synopsis`, `341_shipping_manifest`, `342_packing_list`
   and `two-tables-stacked-with-no-gap` — four documents, one page each, no cell box involved.
   `70_magazine_drop_cap_photo_caption` has no table at all; take it out of this class entirely.
4. `benchmarks/DISP-TABLE.csv` and `benchmarks/gverify/*.json` disagree on the `google_fail_18`
   boolean for at least four documents. The stored check result is the one to trust; the CSV is not
   reconciled with it.

## The txt

| | |
|:--|:--|
| Measured | **9.5 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **211** (98.6%) |
| Failing at least one check | **3** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 3 documents |

## Subagents

*One sub-agent, `18_displacement|A`, recorded in HANDOFF.json. It ran inside the turn rather than in the background, took 24 minutes of the slot, and its `!cellPlaced` proposal is the variant refuted in section 1.*

## Timing

| | |
|:--|:--|
| Slot window | 00:05 → running · 56 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 73 |
| Longest silence | **24.6 min** — from 00:06:03, after `pending.py: reading the pending gate` |
| Silences over 2 min | 4 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| build - compiling the engine | **11 min** | `#####` |
| measure or build - a conversion, screen or compile writes no beacon | **39 min** | `###############` |
| report - the report and the chain | **1 min** | `#` |
| other - not attributed to a tool | **3 min** | `#` |

The unattributed row is 4 distinct beat(s) that matched no phase. They said:

- `prepping pod (build+corpus) for cellbox !cellPlaced variant`
- `rebuilding HEAD to capture head XML for the 4 watch docs`
- `18_displacement -> lead`

## Evidence

- `FINDINGS/18-CELLBOX-BASELINE-SHIFT-IS-STRUCTURAL-AND-CELLPLACED-REFUTED-03DEC-fixer.md`
- `FINDINGS/18-cellbox-HEAD-hashes-03DEC.json` (214 documents, cross-checked)
- `FINDINGS/18-cellbox-SCOPED-e3cd1f96-hashes-03DEC.json`
- `FINDINGS/18-cellbox-CELLPLACED-12330a3f-hashes-03DEC.json`
- `FINDINGS/18-cellbox-baseline-shift-census-66docs-03DEC.json`
- `tools/p2w-bench/variant-convert.py` — converts the corpus on a second engine in the same pod,
  which `corpus-convert.py` cannot do because its cache path and key are fixed.

---

*Every number above is read from `report.py`, from `ATTEMPTS.json`, or from a command run in this
slot whose output is committed under `FINDINGS/`. None is remembered.*

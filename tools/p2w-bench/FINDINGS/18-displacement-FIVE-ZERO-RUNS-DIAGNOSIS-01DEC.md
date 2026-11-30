# `18_displacement` — why five consecutive attempts moved nothing, and what the next one should do

**01 Dec 2026 · read-only documentary investigation.** Repo `kavopdf/app`, shallow clone at `/scratch/work/CS`
(HEAD `763082d`). No file under `app/` was modified, no build was run, `pod-prep.sh` was not run, nothing was
committed or pushed. Every number is quoted from a named file with its line, or recomputed by me from
`benchmarks/gverify/*.json` and marked **[recomputed]**.

## The answer in one paragraph

The five attempts did not fail five different ways. **Three measured the same unlanded patch (the guarded
row-pitch correction), one measured a second patch the gate refused, and one was not an attempt on this class at
all** — it was a falsification of a commit that had already landed. None recorded an engine edit:
`ATTEMPTS.json` carries `"changed": {"files": []}` and the same `last_engine_commit` `f6814b7a` on all five.
`18_displacement` is **not blocked outside the engine and is not misattributed** — its mechanism is measured, its
fix applies cleanly to HEAD, and takes two documents to 47/47 CLEAN in Google, twice. It is blocked because **the
lever that moves it in Google also moves LibreOffice, and the gate compares LibreOffice**; and because the class
is `PARKED` yet keeps being picked from the pending queue instead of the rotation. The next attempt should stop
re-measuring the patch and either land it under an explicit Google-vs-proxy decision, or attack the one sub-fault
never tried — the **cell's content height**, the only place both renderers can move together.

---

## 1. What exactly check 18 measures

**Implementation:** `tools/p2w-bench/verify_google.py`, block opened at **`:6009`**
(`# ---- 18: the displacement standard`). It is a **per-page budget over every matched upright run** — not a
median, not a document-wide share.

The population — upright source runs only, slanted/curved excluded (**`:6068-6069`**):

```python
flat = {(r["page"], r["ry"], r["text"]) for r in s_runs
        if abs(math.sin(math.radians(r["angle"]))) <= 0.02}
```

The measured quantity, at **`:6082-6083`**: `ds = [(g["roy"] - r["roy"], r["size"]) for r, g in pairs if …]` —
`roy` is the run **origin** (baseline) projected into reading space, so `dy = Google baseline y − source-PDF
baseline y` in points, positive = the built line sits **lower** than the source drew it. The tolerance, at
**`:6071-6072`**: `_tol(size) = min(max(0.35 * size, 1.5), 4.5)` — 0.35 em clamped to [1.5, 4.5] pt.

**The code path that decides pass/fail** (`:6077`, `:6093-6103`) — verbatim:

```python
TAIL_FACTOR = 2.0
...
        if not ds:
            bad_pages.append(pg)
            continue
        n_out = sum(1 for d, sz in ds if abs(d) > _tol(sz))
        worst_here = max(abs(d) / _tol(sz) for d, sz in ds)
        if (n_out > max(2, -(-len(ds) * 5 // 100)) or n_out == len(ds)
                or worst_here > TAIL_FACTOR):
            bad_pages.append(pg)
```

Three ways a page is displaced: more than 5 % of its runs out (2-run grace), **every** run out (page moved as a
block), or one run more than **twice** its own tolerance out. Two early exits matter for question 4: `:6088-6089`
`if not flat_src: continue` (a page with no upright source run is **skipped**, not failed), and `:6093-6095`
`if not ds` (upright source text present, none matched → fail).

Result emitted at **`:6126-6129`**; `med_dy`/`worst_dy` are computed at `:6122-6125` and are **reported, never
scored** (`:6104-6111` says so in as many words).

---

## 2. Which documents carry `18_displacement` as failing, and how many

**Correction to the premise first: `benchmarks/RANKING.csv` does not carry check ids at all.** Its columns are
`rank,document,signature,problem,share1..share10,median_pt,p90_pt,max_pt,text_recall,chars_missing,worst_page,pages,
colour_share,coloured_px,tone_share,order_share,font_share`; `grep -c 18_displacement` on it returns **0**.
`benchmarks/STATE.json` carries `signatures`, `layers` and a `ratchet` block — **no per-check data either**. The
per-document check store is `benchmarks/gverify/*.json` (`failed: [...]`), 214 files.

| store | documents failing `18_displacement` | engine / date | how I got it |
|:--|--:|:--|:--|
| **`benchmarks/gverify/*.json`** (authoritative) | **111 of 206 scored**; **26 fail it alone** | `f4ce54f257d15f1c` (213 rows) / `a4d8fca469bba636` (1) | **[recomputed]** over all 214 files; 8 are `page_count_refused` and are not measured |
| `tools/p2w-bench/RATCHET-GOOGLE.json` | 103 of 190 | `462353f`/`5beb8b9d`/`b7699196`, all 2026-11-24 | **[recomputed]**; stale |
| `benchmarks/blast-carrier-2008.json` (`rows[].google_failed`) | 124 of 213 | `HEAD c55e1916` + a patch | **[recomputed]** |

Confirmed twice in the corpus: `FINDINGS/18-DISPLACEMENT-TXT-HALF-CENSUS-30NOV-agent.md:51-73` and
`FINDINGS/18-DISPLACEMENT-BRIEF-30NOV.md:86-88`. My recomputation reproduces the same 111 and the same 26 names,
and my per-document `med_dy`/`worst_dy`/`bad_pages` match that brief's appendix (`:373-400`) digit for digit.

**Leverage:** `classpick.py --leverage` prints `18_displacement  53.2` clean documents — the largest prize in the
table (`60_text_column_right_edge` 17.1, `59_shape_anchor` 16.0). **[run this session]**

---

## 3. What each of the five attempts changed, and what each predicted

Source: `tools/p2w-bench/ATTEMPTS.json`, key `18_displacement`, `history` entries 15-19 (the list is capped at 20;
`attempts` records **172** attempts on this class in total).

| # | at | moved | construct touched | what it predicted | did it change the tree? |
|:--|:--|:--|:--|:--|:--|
| 15 | 30 Nov 22:34 | **0** | guarded **row-pitch** patch, measured in Google on 4 docs | "**Expectation written down before the run:** 303 47/47, 342 47/47, 314 44/47 with the same three failures. All three held." (`FINDINGS/18_dExplore-02-ROW-PITCH-GUARD-MEASURED-IN-GOOGLE-30NOV-fixer.md:26-28`) | no — `files: []` |
| 16 | 30 Nov 23:58 | **0 / 213** | **per-table snap** (`PATCHES/UNRULED-SNAP-PER-TABLE-30NOV.patch`) — a *different* construct | the record states a refusal, not a prediction: "58 better 9 worse, `regress.py --check` refused; reverted" | reverted |
| 17 | 1 Dec 00:14 | **0** | three **narrowings of the row-pitch guard** (last-page-only 2 docs; nothing-flows-after 4 docs; …) | that a narrower guard would keep the two Google-proven documents | no — `files: []` |
| 18 | 1 Dec 01:31 | **0 / 31** | the **same guarded row-pitch** patch, all 31 documents it changes, with a HEAD control | that it adds no `01_page_count` failure; **held** — +5 passing check-instances, **0 new failures**, `301`→46/47, `303`→**47/47**, `305`→43/47, `342`→**47/47**, `381`→44/47 (`FINDINGS/ROW-PITCH-ADDS-NO-PAGE-COUNT-FAILURE-MEASURED-31-DOCS-01DEC-relay.md:58-64`) | no — `files: []` |
| 19 | 1 Dec 03:44 | **0 / 9** | **nothing in this class** — falsifying the already-landed commit `f6814b7a` ("cell-before deficit rule scaled by LINE_BASE (18)") | that either cross-pod drift or the commit caused 9 docx regressions; **the commit did** (`tools/p2w-bench/FINDINGS/f6814b7a-falsified-9of9-paired-01DEC.md:18-32`) | no — `files: []` |

**Same change repeated, or five different changes? Two constructs, five measurements, zero engine edits.**
15, 17 and 18 are the **same** construct — `ROW-BORDER-PAIR-GUARDED-30NOV.patch` — measured on three populations (4
docs; a guard-narrowing census; all 31 changed docs). 15 and 18 both succeeded and both said the same thing: `303`
and `342` go to **47/47 CLEAN**, nothing else gets worse. 16 is a **second, different** patch, refused corpus-wide.
19 is not an attempt on this class at all — a paired re-measurement of an 18-labelled commit that had already
landed; filing it here is what makes the streak read as five zero-move attempts on the class. All five carry the
same `last_engine_commit`, `engine: cell-before deficit rule scaled by LINE_BASE (18) - corpus measured, no
regression`, and `"changed": {"files": []}`.

---

## 4. Is there a document where 18 fails for a reason that is NOT in the engine?

**Not for the source-text reason, and the record proves the instrument cannot even produce it.** A page whose source
carries no upright text is `continue`d, not failed (`verify_google.py:6088-6089`). The corpus's documented
"no text layer" document is `15_stamp_on_scanned_page`
(`tools/p2w-bench/FINDINGS/18-DISPLACEMENT-TABLE-ROW-GROWTH-24NOV.md:21`: "the one exception is the documented 'no
text layer' case, `15_stamp_on_scanned_page`") — and it **passes** `18_displacement` today:
`benchmarks/gverify/15_stamp_on_scanned_page.json` carries 9 failures and 18 is not among them **[recomputed]**.
The other pairing-failure hypothesis was tested directly on all 25 solo documents and is dead: "the clause is
`over_tolerance` on 25 of 25 — `if not ds` fires on NONE … 18 of the 25 additionally fire the tail clause"
(`tools/p2w-bench/FINDINGS/18_displacement-CLAUSE-NOT-DS-074250-71ae.md:11-16`). **So: unextractable source text
produces a false PASS here, never a false FAIL, and no corpus document fails 18 for that reason.**

**For the "the check's own measurement is wrong" reason — yes, twice, and one of them is a real corpus document.**

1. **A real mis-pairing, already fixed in code.** `verify_google.py:5886-5891` records it in its own words:
   *"Without the baseline test this pass pairs a footnote marker '1' at the foot of the page with the '1' inside a
   header 620 pt above it — measured on `journal-2col-with-footnotes`, three such pairs, and `18_displacement` read
   a **619.5 pt displacement on a page where nothing moved**."* The fix is the baseline test that is now at `:5886`.

2. **A calibration inversion, measured on a real corpus document against itself.**
   `tools/p2w-bench/FINDINGS/18_displacement-INSTRUMENT-AUDIT-UNIFORM-SHIFT-AND-EXTENT-0830-agentB.md:118-140`
   (E1): `benchmarks/realworld/041122-Account_Opening_Form.pdf`, 9 pages, 1 344 matched runs, "render" = the source
   with one `1 0 0 1 0 -dy cm` prepended per page. At a **rigid 2.0 pt** translation `18` **fails** one page, while
   "the minimum gap between adjacent lines of ink is *identical to the hundredth of a point at every displacement*"
   (`:138-140`). Its control (E4, `:148-170`): one line displaced **6.0 pt** — 5.16 pt of ink overlap, more than
   half the em — **passes**, because `worst_here = 6.0/3.5 = 1.71 < 2.0`. The check charges a uniform page shift,
   which no reader sees, and forgives a collision, which every reader sees — `TAIL_FACTOR = 2.0` (`:6077`) doing the
   forgiving, the block clause (`n_out == len(ds)`, `:6101`) the charging. The audit convicted two corpus documents
   from their stored numbers on this ground — `36_embedded_subset_font` and `74_balance_sheet_indented_subitems`
   (`:337-340`, `:369-371`). **Both now pass at HEAD** (`failed: []`, `worst_dy` 3.2 and 2.5) **[recomputed]**, so
   **no document in the committed store is currently proven to be an instrument false-fail.** The fault is real and
   still in the code; its two witnesses were fixed out from under it.

**[recomputed] What the store says about scale.** Of the 26 solos, **11 have a document-wide `worst_dy` ≤ 4.5 pt —
the check's own ceiling** (`303` 3.1, `30` 4.2, `342` 3.0, `351` 3.8, `70` 3.1, `79` 3.7, `gst-invoice-3line-items`
3.5, `landscape-page-inside-portrait-document` 3.1, `marksheet-university-consolidated` 2.6,
`table-with-no-header-row` 4.0, `two-tables-stacked-with-no-gap` 2.9); three are ≤ 3.0 pt, under a millimetre. The
other 15 range 4.6 pt (`16_right_aligned_amounts_txtpos`) to **69.2 pt** (`table-inside-two-column-page`) and are
genuine displacement. **The class is at least two populations under one name, and the record does not state which
clause fails each solo** (`FINDINGS/18-DISPLACEMENT-BRIEF-30NOV.md:361-363`).

---

## 5. Verdict

**Fixable in `app/src/main/java/com/kavopdf/app/engine/` — yes. Landable today — no.** Both halves are measured.

**The mechanism, in the engine's own code.** A ruled row is declared at the page's own pitch, but the renderer
puts the row's border pair back on top of the declaration, so every ruled row is laid one rule-charge too tall and
the displacement accumulates down the table. The engine states the law itself at `DocxWriter.java:6395-6420`:

> `row border-box = max(w:trHeight, cell content height + horizontal rule width)` … "the cell's own `w:line` IS the
> row's pitch (see `cellLineHere` below), so the content is exactly the pitch, the rule is charged on top of it,
> and **every row comes out one rule too tall**." — and its measured table at `:6410-6416`: `trHeight 880 + cell
> line 880 + sz 16` → **46.0 pt rows**; `trHeight 880 + cell line 840` → **44.0 pt rows**; the page's own pitch is
> 44.0 pt.

The single emitter is `DocxWriter.spacing(...)` at `:153-160` (one `w:before` + one exact `w:line`), with
`LINE_BASE = 0.8f` at `:220` and the under-declaration constant `ROW_RUNG_UNDER_TW = 10` at `:54`.

**The fix already exists, applies to HEAD, and is measured.**
`tools/p2w-bench/PATCHES/ROW-BORDER-PAIR-GUARDED-30NOV.patch` — `git apply --check` against HEAD prints **APPLIES
CLEAN** (run this session). Predicate: `if (pitchBinds && !ctx.tableFollows && borderPairTw > 0 && borderPairTw <= 15
…)` with `declTw = max(15, 15 * round((rowHeightTw - borderPairTw)/15f))` (patch lines 104-106); the guard is
`Ctx.tableFollows`, a forward scan of the page's block list for a later table (patch line 36).

**Why it is not landed — and it is not an engineering reason.** On the corpus in LibreOffice, the renderer
`regress.py` compares: **15 of the 31 documents it moves get worse by more than 0.5 pt, 1 better, 15 within ±0.5 pt**
(`FINDINGS/ROW-PITCH-GUARDED-COSTS-15-OF-31-30NOV-fixer.md:19-26`; `370_offer_letter` 7.63 → 20.26). In Google, same
31 with a HEAD control: **0 new failures, +5 passing check-instances, 2 documents CLEAN**
(`FINDINGS/ROW-PITCH-ADDS-NO-PAGE-COUNT-FAILURE-MEASURED-31-DOCS-01DEC-relay.md:51-64`). The gate refuses the Google
win for the LibreOffice cost — the ruling the record made on 24 Nov: *"every candidate fix is LO-visible, so the gate
and the goal conflict"* (`tools/p2w-bench/BLOCKERS.md:430-432`).

**The single most discriminating sub-fault to attack.** Not the declaration (`w:trHeight`) — that is the lever three
of the five attempts used, and it has no LibreOffice-invariant form: *"The row half still has no LO-invariant lever,
and that is now measured twice"* (`tools/p2w-bench/FINDINGS/18_displacement-ROW-DECLARATION-SHORT-IS-NOT-LO-INVARIANT-0735-fixer.md:39-51`),
with `mobile-bill` and `electricity-bill` moving −10.5 / −10.0 pt in LibreOffice from a 0.5 pt declaration change
(`:22-30`). The untried lever, named by that same finding at `:49-52`, is the **cell's content height** — the
`w:line`/`contentTwHere` the cell asks for, `DocxWriter.java:6403` and `:6786-6807` — because the row's height *is*
what the cell asks for, and `trHeight` is only a floor (`:6413`: "trHeight is a FLOOR").

**The document that proves it: `303_discharge_summary`.** Stored at HEAD as `failed: ["18_displacement"]`,
`med_dy 0.9`, `worst_dy 3.1`, `bad_pages [0]`, 45 runs **[recomputed]**; it goes to **47/47 CLEAN** under the
guarded row-pitch patch, in Google, on **two occasions and two different patch files** — 29 Nov
(`FINDINGS/18-RULED-PERROW-MEASURED-GOOGLE-AND-60-RIGHTTAB-REFUTED-29NOV-relay.md:52-65`) and 30 Nov
(`FINDINGS/18_dExplore-02-ROW-PITCH-GUARD-MEASURED-IN-GOOGLE-30NOV-fixer.md:18`). `342_packing_list` is the
held-out twin and behaves identically. The patch carries the per-row arithmetic: *"declared 300, sz 3 top, bottom
and insideH, so the pair is 6/8 pt = 15 twips … the laid rows step 0.75 pt apiece — `dy = -2.97, -2.22, -1.47, …` —
and the source page's own row pitch is 15.00 pt"* (patch lines 66-72).

---

## What the next attempt on this class should do differently

1. **Do not measure the guarded row-pitch patch again.** It has been measured in Google three times (15, 17, 18)
   and the answer has not changed. A fourth measurement is the loop.
2. **Land it, or get the decision that forbids landing it, in one step.** The blocker is policy, not construct:
   the gate compares LibreOffice, the fix is Google-visible. Put the conflict in one table — `303`/`342` Google
   46/47 → 47/47, `370_offer_letter` LibreOffice 7.63 → 20.26 — in front of whoever owns "no document gets worse".
   Do not hunt another guard: three narrowings were tried and all three lose the two documents
   (`FINDINGS/ROW-PITCH-NARROWED-GUARD-BLAST-RADIUS-30NOV-relay.md:1-8`).
3. **If the patch cannot land, attack the content side, not the declaration.** Set the cell's `w:line` so that
   `content + rule` lands on the page's pitch and let `w:trHeight` stay a floor — the configuration the engine's own
   measurement at `DocxWriter.java:6410-6416` shows producing 44.0 pt rows (the page's pitch) rather than 46.0. That
   is the one change that can move both renderers together, and it has never been measured on the corpus.
4. **Fix the bookkeeping that made this look like five failures.** `ATTEMPTS.json` marks the class `status: PARKED`,
   `parked_at: "24 Nov 03:30"`, `park_reason: "no progress in the last 12 attempts"`, while the five runs took it
   anyway — `LAST-MESSAGE.md:26`: *"taken from the pending list (55 still open), not a new class"*. Its own
   self-check at `LAST-MESSAGE.md:15` records the consequence: *"the next run will read the class as parked and
   never find this change."* Either unpark it with the measured evidence, or stop picking it.
5. **Do not re-open the two instrument faults as a corpus fix.** Both are documented (§4) and both witnesses now
   pass. Splitting the uniform component out of `dy` before counting
   (`FINDINGS/18_displacement-INSTRUMENT-AUDIT-…-0830-agentB.md:409-413`) is sound, but it changes the ruler, not
   the paper, and reaches at most 11 sub-cap documents.

---

## Where the record does not say

- **The corpus-wide Google effect of the guarded row-pitch correction.** 31 documents changed, 29 measured with a
  HEAD control; no full-213 Google restamp exists on that engine (`FINDINGS/18-DISPLACEMENT-BRIEF-30NOV.md:356-358`).
- **Which clause — budget, all-runs-out, or tail — fails each solo.** The store records only `med_dy`, `worst_dy`,
  `bad_pages`; the rigid-vs-tail split is labelled inferred in its own source
  (`FINDINGS/18-DISPLACEMENT-BRIEF-30NOV.md:361-363`). Per-page `n` is not stored, so `n_out` cannot be computed.
- **The per-run cause of `71_invoice_space_aligned_no_rules`** (6.7 pt tail against a 1.1 pt median) — "has no named
  construct in any committed file" (`:359-360`). **Whether the content-side lever is LO-invariant**: the engine's
  table (`DocxWriter.java:6410-6416`) is one document (`404_sudoku_grid`), no corpus-wide measurement exists, I ran none.
- **A prediction for attempt 16.** The stored reason records the measurement and the refusal; no expectation.

---

*Read in order: `tools/p2w-bench/FIXER-BRIEF.md`; `HYPOTHESES.md`; every file in `tools/p2w-bench/FINDINGS/` and
`FINDINGS/` mentioning `18_displacement` or displacement; `ATTEMPTS.json`; `LAST-MESSAGE.md`. Cross-checked against
`benchmarks/gverify/*.json`, `benchmarks/RANKING.csv`, `benchmarks/STATE.json`, `BLOCKERS.md`, `DocxWriter.java`.*

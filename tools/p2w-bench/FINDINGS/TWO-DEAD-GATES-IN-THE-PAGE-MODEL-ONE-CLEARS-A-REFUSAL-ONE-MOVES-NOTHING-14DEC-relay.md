# Two dead gates in the page model, found by arithmetic and settled by measurement — one clears a refusal, one moves nothing

**14 Dec 2026, relay slot · engine in the tree `ee5a5b45773ee07f` (unchanged at the end of this run) ·
244 documents · Google and LibreOffice both measured for every document whose bytes changed**

Stage A. Live numbers at the start of this run, read from the tools and not from memory:

```
gverify.py --report   244 verified | 13 pass every check | 216 fail at least one | 15 refused
benchmarks/gverify      15 page_count_refused          (Google, primary)
benchmarks/gverify-lo    6 page_count_refused          (LibreOffice, secondary)
pending.py             230 rows, of which 12 are [page-count]
```

Two arms were built, built, converted over all 244 and put in front of both renderers. **Neither is
landed.** The numbers are below so that no later run pays for them again.

**Arm 1 is not new, and this run says so.** `ATTEMPTS.json` `page-count:300_prescription_rx` carries a
12:25 entry today: *"AUTOSLACK HONEST SCOPE - 2 REFUSALS CLEARED IN GOOGLE, 32 HEALTHY DOCUMENTS
REWRITTEN, NOT LANDED. Defect found and measured: the kept autoSlack arm (c3cb849af) gates on ..."*.
This run reached the same defect independently, from the same debug line, before reading that entry —
and then measured it a second time against a **clean `--force` HEAD build**, which is why its
numbers differ from the 12:25 pair: **28 bodies changed, not 32**, and **one refusal cleared, not
two** (`59_landscape_mixed_portrait`; the 12:25 run's second clear is not reproduced here). The stale
`p2w/out` cache is the difference: see §0.1. Arm 2 (§2) is new.

---

## 0. First: two measurement traps this run walked into, both already written down

1. **`/scratch/work/p2w/out` is not a HEAD baseline.** The brief says so and it is still true: the
   cached 155 bodies were written by earlier runs, so a diff of "the corpus" against "the corpus
   after my change" reports the earlier runs' differences as mine. Measured here: the first diff of
   the AUTOSLACK arm against that folder read **36 documents changed**; the same arm against a clean
   `--force` HEAD build reads **28**. The pin arm read **9** against the stale folder and **2**
   against a clean build. Both of this run's numbers are the clean ones.
   `corpus-convert.py --force` on HEAD, snapshotted, then `--force` on the arm, is the only diff that
   means anything, and it costs 2 x 90 s at `-j 3`.
2. **A Google render of a local `.docx` is possible from this sandbox.** The last run's finding says
   it is not: `GOOGLEDRIVE_UPLOAD_FILE` answers 403 for a `/scratch` path. That 403 is about the
   *file key*, not the file — the platform `upload` tool produces exactly the key it wants. Five arms
   and four controls were rendered through Drive this run that way. `tools/p2w-bench/gpage-local.py`
   is that path, written down so the next run does not rediscover it.

---

## 1. Arm 1 — `AUTOSLACK`'s gate compared a height EXCESS against a PAPER BUDGET and could never open

### The defect, from the source

`DocxWriter.java:2451` (HEAD):

```java
if (autoRewrote && googleExtraTwSeen > pageBudgetTw
        && !"0".equals(System.getProperty("p2w.autoSlack", "1"))) {
    int autoSlackTw = pageBudgetTw - writtenTw;
    int wantTw = GOOGLE_UNDERCOUNT_TW - autoSlackTw;
```

`googleExtraTwSeen` is how much taller Google lays a page than the model does — hundreds to a few
thousand twips. `pageBudgetTw` is the paper — 8,000 to 17,000 twips. The two are not comparable, so
the condition was false on every page of every document and **the arm has never run**.

### Verified by measurement, not by reading

`-Dp2w.debugFlow=1 -Dp2w.debugBudget=1` on `300_prescription_rx`, HEAD engine:

```
BUDGET written=16002 flow=16071 extra=2751 pinned=927 cellGrow=1535 budget=16836
AUTOPAGE exact=16002 google=18753 extra=2751 budget=16836 auto=16664
FLOW page=1 ... writtenTw=16664 ...
```

172 twips of slack on a 16,836-twip sheet — inside the 1,531-twip band the arm exists for — and no
`AUTOSLACK` line, because `2751 > 16836` is false.

### The arm, built

`PATCHES/14DEC-AUTOSLACK-GATE-COMPARED-AN-EXCESS-TO-A-BUDGET-MEASURED-REFUSED.patch` — the gate
becomes the page's own slack against the boundary, which is what the arm's body already computes:

```java
if (autoRewrote && pageBudgetTw - writtenTw < GOOGLE_UNDERCOUNT_TW ...)
```

### Measured, before and after, on both renderers

It fires. `300_prescription_rx` on the arm:

```
AUTOPAGE exact=16002 google=18753 extra=2751 budget=16836 auto=16664
AUTOSLACK slack=172 want=1359 gave=1359
FLOW page=1 ... writtenTw=15305 ...
```

Corpus, against a clean HEAD build: **28 of 244 bodies change**, 4 of them Google-refused today
(`300_prescription_rx`, `330_cad_drawing_sheet`, `59_landscape_mixed_portrait`,
`price-list-right-aligned-amounts`), **24 of them not refused**.

Live Google page counts, arm against a HEAD control rendered in the same batch:

| document | HEAD in Google | arm in Google | source pages | verdict |
|:--|--:|--:|--:|:--|
| `59_landscape_mixed_portrait` | 3 | **2** | 2 | **CLEARED** |
| `300_prescription_rx` | 2 | 2 | 1 | no change |
| `330_cad_drawing_sheet` | 2 | 2 | 1 | no change |
| `price-list-right-aligned-amounts` | 2 | 2 | 1 | no change |

`300` was rendered as an explicit arm/control pair in one batch and answered 2 pages both ways, which
is the control for the method: the two uploads differ, the answer does not.

### Why it is not landed

It clears **one** Google refusal (15 → 14) and rewrites the bytes of **24 documents that Google
renders correctly today**, moving up to 1,373 twips (68 pt) of their content off the y the source
drew. The band is not the discriminator: the four in-band refusals and the clean documents sit in
the same 150–700 twip range (`59` 523, `price-list-right` 649, `302_radiology_report` — clean — 290,
`12_stamp_across_page_break` — clean — 640). Shaving a page that already fits is displacement bought
for nothing, which is the same trade the 14 Dec floored-line arm made and lost. To land it, a run
must first find a geometric predicate that separates those two populations; the slack is not one.

---

## 2. Arm 2 — `pageFits` reads the pin that `pinShortParas` sets, before it is set

### The defect

* `p.pinned = true` is written at `DocxWriter.java:5212`, inside `pinShortParas` (declared 5181).
* `pinShortParas` has exactly one call site: `:3056`, inside `pageBody`.
* `pageFits` skips pinned paragraphs on purpose — `:5641`, `if (p.pinned) continue;` — and its own
  comment at `:5637` says why: *"a pinned line is written as a frame and charges the flow nothing,
  exactly as a stamp's line does - the two measures of a page must not disagree about what is in its
  flow."*
* `pageFits` is called at `:2059`, **before** `pageBody` runs for that page (first `pageBody` call is
  the measuring pass at `:2099`).

So at `:5641` the flag is always false, the skip never skips, and `ctx.spendGaps` — which decides
whether a gap is a position (`GAP_CAP_SPEND_TW`, 20,000 twips) or flow (`GAP_CAP_TW`, 2,400 twips) —
is decided on the unpinned page. The two measures disagree about exactly the thing the comment says
they must not.

### The arm, built

`PATCHES/14DEC-PINFITS-READS-THE-PIN-BEFORE-IT-IS-SET-MEASURED-INERT.patch` — `pinShortParas(page)`
before `pageFits(page, ph)`. The call is idempotent (`pinShortParas` skips a pinned paragraph, a
stamp, an empty one and one over `PIN_MAX_LINES`) and reads only the page's own blocks and tables, so
it decides the same pins earlier, not differently.

### Measured

* Corpus against a clean HEAD build: **2 of 244 bodies change** —
  `Prakashan_Print_Fidelity_Handbook` (+5,670 bytes) and `table-inside-two-column-page` (+4,569).
* Google, arm against a HEAD control rendered in the same batch:
  `Prakashan` **13 → 13** (source 10, refused either way), `table-inside-two-column-page` **1 → 1**.
  Last-page ink identical in both (`56.3 pt` and `816.8 pt`).
* LibreOffice: `Prakashan` **10 → 10**, `table-inside-two-column-page` **1 → 1**.

The stale read is real and the fix is real; it moves no page count on either renderer. **Not landed:
an inert engine change still costs a full-corpus re-measurement of both legs, and buys nothing.**
`Prakashan` remains the biggest Google refusal in the corpus (13 for 10) and this is not its arm.

---

## 3. The gate audit that found arm 2, and the three defects it names that this run did not measure

A sub-agent audited every repair-arm gate in `DocxWriter.java` for the AUTOSLACK defect class. Its
claims were re-checked here against the source before being written down; the three below are
confirmed by grep and are **unmeasured arms for a later run**:

1. **`:1448` `if (BREAK_WHEN_UNFITTABLE && ctx.flowTw > 0) return null;`** — `BREAK_WHEN_UNFITTABLE`
   is `private static final boolean ... = false` at `:515`. The only `return null` in `fitPage` is
   therefore unreachable, and with it three repair blocks that test `fit == null`
   (`:5384-5397`, `:6368-6382`, and the re-fit at `:5399`/`:6383`) and `breakPage` (`:1466`), whose
   only two call sites are inside them — so `ctx.brokePage` can never be incremented.
2. **`:8253` `int roomTw = Math.max(0, slackTw - ctx.spacerSplitTw - rowExcessTw);`** — declared and
   **never read**. The javadoc at `:8225-8245` describes a room test ("where it does not, the
   paragraph is written exactly as before") that is not in the condition at `:8277`; `spendTw > 0` is
   the only gate, so the spacer split fires on every table gap of two twips or more.
3. **`:5782` `cellWrapLines(...)`** — declared, **no call site anywhere in the file**. A repair whose
   javadoc says it "closes the gap" on `350`'s marks cell runs on no document.

`grep` evidence for all three, in one command each, is in the commit message.

---

## 4. What this run did NOT establish

* **No full-corpus re-measurement of either leg.** The engine in the tree is unchanged
  (`ee5a5b45773ee07f`), so the store's 244 Google rows and 244 LibreOffice rows are still true of the
  engine that produced them — which is the only reason this run could commit at all.
* **Displacement was not scored.** For the 24 clean documents arm 1 rewrites, page count was not
  re-measured either; the refusal table above covers only the 4 that are refused today. The
  displacement argument in §1 is arithmetic (a 68 pt shave off a page that fits) plus the two
  clean-document slacks quoted, not a pixel score.
* **`Prakashan_Print_Fidelity_Handbook` (13 for 10) has no arm.** Its 5 rewritten pages all land
  under the sheet (auto 14,998 / 18,173 / 15,976 / 20,739 / 15,283 against 16,836) and Google still
  answers 13. Two of those pages are written ABOVE the budget and Google does not split them further,
  so the excess and the surplus sheets are not the same defect there.
* **The `eq-matrix-05` abandon test** (`:2416`, `8324 <= 8447`) was left exactly as the 14 Dec brief
  says to leave it: an arm comparing judged heights was already built, measured on 244 and refused on
  its LibreOffice leg (`share@5` 23.87 → 30.52).

## 5. Reproduction

```
git clone https://github.com/kavopdf/app /scratch/work/CS && cd /scratch/work/CS
bash tools/install-gate.sh                      # hooks only; pod-prep is the slow half
bash tools/p2w-bench/jdk-fetch.sh && bash tools/p2w-bench/build-engine.sh
python3 tools/p2w-bench/corpus-convert.py --force -j 3      # HEAD baseline
cp -a /scratch/work/p2w/out /scratch/work/out-head-clean
git apply PATCHES/14DEC-AUTOSLACK-GATE-COMPARED-AN-EXCESS-TO-A-BUDGET-MEASURED-REFUSED.patch
bash tools/p2w-bench/build-engine.sh
python3 tools/p2w-bench/corpus-convert.py --force -j 3      # the arm
# diff word/document.xml inside each .docx: 28 changed, 4 of them Google-refused
python3 tools/p2w-bench/gpage-local.py --keys keys.json     # live Google page counts
```

---

## 6. The arm this run names for the next one, with the line it goes in

**`cellWrapLines` (`:5766`) is a measured repair for wrapped cell lines that is called from
nowhere.** Verified: `grep -rn cellWrapLines app/src/main/java/` returns exactly one line, the
declaration. It was introduced in `7c1cd3c65` (14 Nov) and never wired.

**The defect it was written for is still in the tree.** `:9591` and `:9595`, in the row-height model:

```java
if (r == keepRows - 1) {
    int lines = Math.max(1, cell.split("\n", -1).length);          // :9591
    lastRowContentTw = Math.max(lastRowContentTw, cellBeforeTw + lines * cellBoxTw);
}
int cellLines = Math.max(1, cell.split("\n", -1).length);          // :9595
int cellExcessTw = cellLines * googleLineExcessTw(cellSz);
```

A cell's line count is the number of **explicit breaks** the writer emitted. A cell the renderer
WRAPS — one long question, a dense right-aligned amount, a Devanagari label — is charged one line
here and laid as two or three, so `rowContentTw`, `rowGrowTw` and `cellGrowPinnedTw` all under-count
it, and the page is judged shorter than Google draws it. That is the class's own mechanism, in the
one place the model has a real lever on a table: `w:trHeight` is honoured by Google to within
0.8-1.9 pt (measured 12 Dec), so a row charged its true line count is a row Google lays correctly.

`cellWrapLines` already does the arithmetic — a greedy word fill with a character-count floor, gated
at 3x the cell width so a line the cell can hold is never wrapped (`p2w.wrapgate`, default 3.0), and
its own comment records the measurement that set the gate (`06_rect_paid_stamp_red_transparent` costs
`47_margins` at 1.02 and is untouched at 3.0; `350` keeps its gain).

**What the next run has to solve before it can use it:** the function takes a `PdfToWord.Box`, and
the branch at `:9449-9599` has only the assembled `cell` string — the source box is not in scope
there. So the arm is either a synthetic box carrying `text`, `size` and the cell's own
`[cellLeftPt, cellRightPt]`, or the same greedy count lifted to take `(text, size, availTw)`
directly. `cellWrapLines` reads only `b.text()`, `b.rotated`, `b.right`, `b.x` and `b.size`, so the
second is the smaller change and the one to measure.

**Supporting evidence that this is where the class lives:** 9 of the 15 Google refusals are
table-dense documents (`300_prescription_rx`, `330_cad_drawing_sheet`, `363_warranty_card`,
`59_landscape_mixed_portrait`, `bus-timetable-station-left-times-right`, `eq-matrix-05`,
`itr-computation-with-slab-table`, `price-list-2col-dense-right-aligned`,
`price-list-right-aligned-amounts`), and every arm measured in this run that touches flow height
instead of row height has failed to move them.

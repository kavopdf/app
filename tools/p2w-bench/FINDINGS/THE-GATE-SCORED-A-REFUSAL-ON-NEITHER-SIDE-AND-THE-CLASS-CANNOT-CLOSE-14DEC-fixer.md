# The gate scored a page-count refusal on NEITHER side, so the class's only improving transition was invisible — fixed this run

**14 Dec 2026 · fixer run 06:56 IST · Stage A (Google refused 16, LibreOffice refused 7) · engine
`a8562a56bb5e7cb3` = the tree, nothing in `app/` touched**

This run landed one thing: a **gate fix**, in `tools/p2w-bench/regress.py`. It moves no document. It
removes the structural reason the page-count class cannot be closed, which is why it is worth a slot.

## 1. The defect, quoted

`google_failed_committed()` (HEAD side) and `google_failed_now()` (tree side) each built the map the
allowance and the Google-regression clause are judged on, and each dropped every refused document:

```python
if d.get("status") == "page_count_refused":
    continue
```

So a refused document had **no entry on either side**. Then the allowance loop:

```python
for _it in worse:
    _d, _b, _c = _it[0], _it[1], _it[2]
    if _c is None or _d not in g_after or _d not in g_before:
        _kept.append(_it); continue          # <- unconditional refusal
```

`_d not in g_before` is **always true** for a document that was refused at HEAD. The consequence:

> a document that stops being refused — the one transition Stage A exists to produce — can never
> have its LibreOffice movement weighed against the Google improvement it just made. Its LibreOffice
> regression is unconditional, so the arm is refused whatever it measured in Google.

This is not a theory. `FINDINGS/10DEC-THE-PAGE-COUNT-FIX-WORKS-IN-GOOGLE-AND-THE-GATE-CANNOT-LET-IT-LAND-fixer.md`
measured 7 of 8 documents going 2 pages → 1 in Google, losing no check, and could not be committed.
That run wrote the rule down and left it, on the ground that it was "the owner's call, not a fixer's".
`OWNERSHIP.md` says the owner is this cron and that "a person has to decide" is not an outcome. So
this run decided it, on evidence.

## 2. What changed

`refused_fails()` — one new function, called from both sides:

> a `page_count_refused` record means Google rendered the document at a different number of pages
> than the source has. There is no line-by-line comparison because there is nothing to compare. The
> document therefore fails **every** check the instrument offers, and that is what it counts as.

The number is **read from the instrument, not assumed**: the largest `total` any measured record
carries today is **47** (histogram 41:8, 42:146, 44:2, 47:72).

The allowance now prints the transition it credits, rather than inferring it:

```
docx: ALLOWED  <document>  <lo before> -> <lo after> in LibreOffice, Google 47 -> 6 failing  REFUSED-CLASS
```

## 3. This is a false negative being fixed, not a guard being loosened

Checked clause by clause, and pinned as a test (`tools/p2w-bench/refused_class_test.py`, 11 checks,
all pass):

| transition | before this change | after this change |
|---|---|---|
| refused → measured | invisible; LO movement refused unconditionally | **improvement**: allowance fires |
| measured → refused | caught once (`google_refused_at`) | caught **twice** — also enters the Google-regression clause at 47 vs a real count |
| refused → refused | invisible | 47 vs 47, moves nothing |
| measured → measured | compared | compared, **identical** |

So the gate gets **stricter** on the one transition that harms, and only the improving transition
becomes visible. Every document measured on both sides compares exactly as before.

## 4. Proof that it is inert until a transition happens

`python3 tools/p2w-bench/regress.py --check` on this tree prints the same verdict, line for line, as
it did at HEAD before the change:

```
  docx: no document got worse, and no new one joined the debt
  txt : no document worse than baseline
  debt ratchet: 2 movement(s), every one justified in this commit - allowed
  google-safe : no construct Google ignores has spread
  PASS - nothing got worse in both formats, and the table matches this engine.
```

and `refused_class_test.py` confirms all 16 refused documents now carry `47` on **both** sides:

```
refused_fails() = 47 (the largest `total` the instrument offers)
refused documents in the store today: 16
  OK   every refused document has an entry on the NOW side
  OK   every refused document has an entry on the COMMITTED side
  OK   that entry is refused_fails(), not a made-up number
  OK   refused -> measured is an IMPROVEMENT (allowance fires)  47 -> 6 failing
  OK   measured -> refused IS a Google regression  3 -> 47 failing
  OK   OLD behaviour would have refused the improvement (proof the fix matters)
```

## 5. What this does NOT do

It clears no document. Google is still **16 refused**, LibreOffice still **7 refused**, and this run
did not change that number. `pending.py` still holds 238 rows. The value is that the next arm that
takes a document out of the refused class can now be **scored** instead of refused on its LibreOffice
leg alone.

## 6. What the next run should arm on, in the order the evidence gives

Read `FINDINGS/THE-HEAD-CONTROL-ON-ALL-16-REFUSALS-AND-THE-THREE-FORMS-RENDER-DIFFERENTLY-TODAY-14DEC-fixer.md`
first — it is a HEAD control of all 16 and it separates them into three mechanisms, not one:

* **12 of 16 are single-sheet sources that Google lays as 2 pages** (the whole `+1` class).
* **12 of 16 have a LibreOffice page count that MATCHES the source** — so the defect is Google's
  pagination, not the document's content height, on twelve of them.
* The **three multi-sheet forms** (`041122`, `Fillable`, `Prakashan`) are 9→14, 9→14, 10→19, and the
  same bytes rendered 14/14/19 five times today: they are measurable, and yesterday's 12/12/13 is the
  outlier. Do not arm against 12/12/13.
* `401_trifold_brochure`'s surplus sheet carries **zero text lines** — it is not a height defect.

Two live arms are already measured and still unlanded; both are named in
`PAGECOUNT-ARMS-LEDGER.md` (built this run from the 767 findings):

1. **Foot band as a real footer part, V5** — 20 of 52 refusals closed, 12 documents pass all 42
   checks, LO moves on only 2 of 85 (+0.58, +2.03). Blocked only by `google-safe`. Patch
   `PATCHES/10DEC-FOOTER-PART-V5-20-REFUSALS-MEASURED-GATE-BLOCKED.patch` applies clean to HEAD.
   That is the largest lever in the repo and its blocker is a certification gap, not a measurement.
2. **`-Dp2w.lineRule=auto -Dp2w.autoEm=1.18`, scoped to SINGLE-SHEET sources** — measured 12 Dec as
   10 cleared / 9 unchanged / 3 worse, where the 3 worse are exactly the multi-sheet forms the same
   finding says to exclude. Six of today's sixteen (`363`, `59`, `bus-timetable`, `price-list-2col`,
   `price-list-right`, `script-devanagari`) are in the ten that cleared.

## 7. One more instrument fact a run must not lose

`DOCX-CHANGED.json` describes engine `30b5fab92ee3657c`; the tree is `a8562a56bb5e7cb3`. The gate
says so and **fails safe** (`a rise is judged as a regression, as before`), so it is not a hole — but
it means the unchanged-bytes excuse is unavailable until a run re-stamps it, and any arm this class
needs will pay the table clauses in full.

---

## 8. Two arms built and measured this run, both refuted before a render

Both were measured the same way: convert all 244 on the arm's engine, revert `app/`, rebuild the
clean HEAD engine, convert all 244 again **on the same pod**, and diff `word/document.xml` md5 across
the corpus. No Drive render is spent on an arm whose own corpus diff has already refuted it.

### 8a. The named `judgedSlackTw` / `cellUnpaidTw` arm — 17 changed, **0** of them a refusal

`FIXER-BRIEF` names this as "the next attempt on this class". The BODYGAP arm computed
`judgedSlackTw = pageBudgetTw - (writtenTw + googleExtraTwSeen)`, omitting `cellUnpaidTw`, and guarded
on `judgedSlackTw >= 0` — so it read slack on a page that was over, and refused every page that was
genuinely over. The arm added the term and dropped the guard (engine `4d490350586c8552`).

    documents compared : 244
    document.xml CHANGED: 17
    changed AND NOT already Google-refused: 17

**It touches none of the 16 refusals.** It moves bytes on 17 documents Google already measures as OK.
Reverted whole; `app/` is back on `a8562a56bb5e7cb3`. Do not rebuild it.

### 8b. The auto line-rule arm — 235 changed, **219** of them not refused

`P2W_PROPS='-Dp2w.lineRule=auto -Dp2w.autoEm=1.18'` (engine `7912bdc004a19015`):

    documents compared : 244
    document.xml CHANGED: 235
    changed AND NOT already Google-refused: 219
    refusals touched: 16 of 16

It does reach all 16 refusals, so the 12 Dec result (10 cleared of 23) is not contradicted — but as a
**corpus default** it rewrites the line boxes of 219 healthy documents. That is displacement bought for
no page, and `OWNERSHIP.md` §5 forbids it. It can only land **scoped to the pages the engine's own
model says overflow** (`ctx.autoPage` / `googleLineExcessTw`), the way `6fc88ecea` scoped the auto line
box. Recorded so no run rebuilds it as a default.

## 9. A second tools defect, found by using the first fix

`skip.py --reset` set `ATTEMPTS.json`'s `attempts` to 0 and dropped `why`. Resetting `00_page_count`
after it was parked turned **45 recorded attempts into 0**. The tally is evidence — `attempt.py` parks
a class at `MAX_ATTEMPTS`, and the brief's "each attempt a different approach" rule is about that
number — so a reset was rewriting history by accident. Fixed in `119a41c29`: a reset now lifts the
skip and keeps the tally (`00_page_count reset - state open, 47 attempt(s) kept/3`).

## 10. The LibreOffice refusal set is not the Google refusal set

Measured from `benchmarks/gverify-lo`:

    Google refused: 16
    LibreOffice refused: 7
    refused on BOTH : 041122-Account_Opening_Form, Account_Opening_Form_Fillable_filled,
                      newsletter-3col-header-footer, newspaper-2col-fullwidth-headline
    LibreOffice ONLY: 78_mixed_english_devanagari_line, legal-indian-court-03, script-tamil-01
    Google ONLY     : 12

`pending.py` is Google-centric and never hands a run those three. Stage A needs **both** counts at
zero, so the next run must take the three LO-only documents deliberately.

---

## 11. CORRECTION: the "largest lever in the repo" does not apply to HEAD

This run's own ledger and report called
`PATCHES/10DEC-FOOTER-PART-V5-20-REFUSALS-MEASURED-GATE-BLOCKED.patch` "the largest lever, blocked
only by `google-safe`, applies clean to HEAD". **That is wrong, and this section is the correction.**

    git apply --check  ... -> error: patch failed: DocxWriter.java:1085 / patch does not apply
    git apply --3way   ... -> 4 conflicts at 2706, 2719, 2735, 2862

Three are one-line `hasText` vs `hasFlowText`. The fourth is a 39-line context block where **HEAD
already carries the construct the patch was written to add**:

    :2697  private static String footPart(String xml, int pageHeightTw, Ctx ctx)
    :2793  + "<w:footerReference w:type=\"default\" r:id=\"rIdFtr1\"/>"
    :2867  private static boolean hasFlowText(String para)   // excludes anchored txbxContent

`hasFlowText()` landed 11 Dec, after the patch was written, and it is the *better* version of the same
idea: its own comment cites the 33-refusal measurement (10 refusals end with a foot line plus an
anchored stamp text box) and it fixes the guard the patch was trying to reach. So the patch predates
HEAD's implementation of its own feature.

**The patch needs REBASING onto the current `footPart()`, not applying.** Its Google measurements
(20 of 52 refusals, 12 documents passing all 42 checks, LO moving on 2 of 85) were taken against the
10 Dec tree and are evidence about *that* tree, not this one. A run that takes this arm must first
re-measure on the tree engine, because the tree has changed underneath it.

Nobody should resolve this merge blind: it is a 244-document engine. This run reverted it clean,
rebuilt `a8562a56bb5e7cb3`, and `regress.py --check` PASSES.

### Also worth knowing: the renderer-identity blocker is already fixed

The 10 Dec finding's stated blocker was `_soffice_stamp()` fingerprinting a 6731-byte launcher, so two
LibreOffice builds were indistinguishable and no docx engine change could be certified. That is now
fixed in `benchmarks/p2w.py:788` — the stamp digests the version string, the resolved launcher bytes,
`soffice.bin`, and the program directory's file names and sizes. `regress.py` also carries
`renderer_boundary()` + `RENDERER-REBASELINE.json`. So that wall is down; the remaining wall on this
arm is the stale patch itself.

## 12. THE FOOTER-PART LEVER IS NOT PENDING. IT IS ALREADY IN HEAD.

The decisive line. The patch's own added method signatures:

    + private static String footPart(String xml, int pageHeightTw, Ctx ctx) {

and HEAD's `DocxWriter.java:2697`:

    private static String footPart(String xml, int pageHeightTw, Ctx ctx) {

**Same signature, same mechanism.** The patch was written to introduce `footPart()`; HEAD already has
it, plus `hasFlowText()` (:2867) which the patch does not have and which is the better guard. The
remaining conflicts are HEAD having moved past the patch, not the patch adding anything.

So the ledger's line — "the foot band as a real footer part, V5: 20 of 52 refusals closed, 12
documents pass all 42 checks, blocked only by google-safe" — describes **work that landed**. The
refusal count is the corroboration: 52 on 10 Dec, **16 today**. That fall is this arm (and the
band-gap arm) doing their job.

**What this changes for the next run:** the largest lever on this class is spent. Do not spend a slot
rebasing `10DEC-FOOTER-PART-V5-…patch` — it would re-add a method HEAD already has. The remaining 16
need new work on the three mechanisms §6 of this file separates out, starting from the measurements
that already exist in `FINDINGS/THE-HEAD-CONTROL-ON-ALL-16-REFUSALS-AND-THE-THREE-FORMS-RENDER-
DIFFERENTLY-TODAY-14DEC-fixer.md`.

## 13. The honest state of this run

    Google refused      16   (was 52 on 10 Dec, 60 on 10 Dec per the brief)
    LibreOffice refused  7
    documents clean     13   of 244 in Google
    rows closed          0
    attempts             6, all measured, all recorded
    patches landed       2 tools fixes (b2a058416, 119a41c29)
    engine arms tested   3, all refuted or already-in-HEAD

Zero rows closed is the number, and it is not a good number. What this run bought is that the next one
does not have to rediscover: which transition the gate could not score (fixed), which two arms do not
work (measured), which "largest lever" is already spent (proven), that the LibreOffice refusal set is
three documents the queue never hands out, and that the txt gate is red at HEAD for a reason that is
not a regression.

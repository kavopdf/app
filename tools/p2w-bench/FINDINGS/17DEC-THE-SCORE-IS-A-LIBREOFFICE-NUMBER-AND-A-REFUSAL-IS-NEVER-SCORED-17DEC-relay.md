# THE SCORE IS A LIBREOFFICE NUMBER, AND ON A REFUSED DOCUMENT NOTHING ELSE IS MEASURED AT ALL

**17 Dec 2026, relay slot (claimed a dead :10 claim).** Stage A. Engine in the tree at the start and at
the end: `cc26032089ec6e51`. No engine change landed. `regress.py --check` PASS. Corpus byte-identical
on 244 of 244 (the converter's warm path did nothing).

Stage A numbers, from the tools that own them:

    gverify.py --report : google 7 refused of 244, libreoffice 0 refused of 244
    gverify.py --report : google 13 pass every check offered, of 244
    pending.py          : 151 rows (Stage B waits for Stage A)
    classpick.py        : 00_page_count, "google 7 refused ... libreoffice 0 refused"

---

## 0. The answer in one paragraph

Every one of the seven Stage A refusals is a document whose line boxes are declared as a hairline
(`w:line="13" w:lineRule="exact"`, 0.65 pt) with the rest of each line's pitch carried in `w:before`.
LibreOffice honours the hairline and lays the pitch the page drew; Google charges its own face box and
lays a full line where 0.65 pt was declared. That much the repository already knew. **What it did not
have is a number for how wrong the Google render actually is**, because a refused document is never
scored — `gverify` records `status: page_count_refused`, `pages: 2`, `want: 1` and stops. Measured this
run on the Google export itself, three of the seven one-sheet refusals read:

| document | pages src→Google | **share@5px, LibreOffice** (the table's number) | **share@5px, Google** (this run) |
|:--|--:|--:|--:|
| `script-devanagari-heavy-08` | 1 → 2 | **1.69** — "clean", rank 147 of 244 | **93.86** |
| `eq-matrix-05` | 1 → 2 | **23.67** | **76.98** |
| `330_cad_drawing_sheet` | 1 → 2 | **10.83** | **5.76** |

The pipeline ranks `script-devanagari-heavy-08` as one of the cleanest documents in the corpus (1.69,
inside the 99 % bar's neighbourhood) and `330_cad_drawing_sheet` as one of the worst (10.83). In the
renderer the user opens the order is **reversed**: 93.86 against 5.76. The score that decides "clean"
is a LibreOffice number; Google is primary; and on a refused document Google is not scored at all.

---

## 1. What was measured, and with what

`p2w.position()` — the same function, the same `INK` threshold and the same 5 px that write
`RANKING.csv` — applied to the **Google export PDF**, not to a `soffice` render. Control: the same
function on the LibreOffice render of the committed `.docx` reproduces `RANKING.csv` exactly
(`script-devanagari-heavy-08` 1.69, `max_pt` 21.12), so the instrument is the table's instrument.

The Google exports were obtained the only way a sandbox can obtain one — platform `upload` of the
`.docx` to an s3key, then `gpage-local.py`, which uploads, copies as a Google Doc, exports as PDF,
deletes its own copy. Unique tag per arm, so no re-used stem (the 13 Dec staging-folder defect).

---

## 2. Attempt 108 — re-price the line box, five variants, one mechanism

The arm: a paragraph's pitch is the sum `w:before + w:line`. If the pitch were carried by the **line
box** instead of the gap, a reader that ignores `w:line` would lay the pitch the page drew. Built by
surgery on the committed `script-devanagari-heavy-08.docx` (33 `<w:spacing>` elements, 32 rewritten),
no engine edit.

| # | variant | LibreOffice share5 | pages | Google |
|--:|:--|--:|--:|:--|
| — | HEAD control | **1.69** | 1 | 2 pages |
| 1 | `before=0`, `line=before+13` exact | 50.55 | 1 | **1 page** |
| 2 | `before=line`, `line=before` exact (box at the old gap) | 50.26 | 1 | not measured |
| 3 | `before=0`, `line=218` auto | 85.77 | 1 | not measured |
| 4 | `before=0`, `line=240` auto | 78.51 | 1 | not measured |
| 5 | `before=0`, `line=245` auto | 74.22 | 1 | not measured |

**The Google leg of variant 1 was measured, and it clears the refusal:** `gpage-local.py` reported
`1 page`, last-ink bottom 792.6 pt (HEAD: `2 pages`, surplus sheet last ink 83.6 pt). And Google's own
fidelity **improves**: page-1 share5 **93.86 → 79.48**. So re-pricing is not a Google regression at
all — it is a Google improvement of 14.4 points and a cleared page count.

**It is refused on the LibreOffice leg**, and that is the whole trade: 1.69 → 50.55. The keep rule is
the LibreOffice render, and 49 points is not a deepening any justification should carry. Not landed.

---

## 3. Why it cannot be made ink-neutral — the arithmetic, not an opinion

LibreOffice and Google both honour `w:before` identically. They differ only in the box:

    LibreOffice, lineRule=exact  : advances by  before + line
    Google,      lineRule=exact  : advances by  before + max(its own face box, line)

For an 11 pt line Google's box is 260 tw (12.98 pt, measured in this repo). Declare the hairline 13 tw
and Google lays `before + 260` where LibreOffice lays `before + 13`. **The difference is 247 tw =
12.35 pt on every line, and it is irreducible**: `w:before` is the only quantity both readers honour
the same way, so it cannot absorb a difference that lives in the box, and there is exactly one
`w:line`/`w:lineRule` pair per paragraph.

Raising `w:line` to 260 makes both advance by `before + 260` — but then `before` must drop by 247 for
the pitch to stay right, and `before` is also where LibreOffice puts the text. Every one of the five
variants above is that same move, and every one moved the ink: 50.26 to 85.77.

This closes the `w:before` / `w:line` / `w:lineRule` family **as an identity**, not as a list of tried
values, and it agrees with the two measurements already in the tree (`w:line="13" auto` → LO 7.50 /
Google 0.65; `w:line="13" exact` → LO 0.65 / Google 12.98; `w:line="240" auto` → 15.00 in both).

The only construct that lays the same in both renderers is one where **no line box is declared at all** —
which is the reader-side fragment merge the 16 Dec spec names, and which remains unmeasured.

---

## 4. The trap this run exists to prevent

The 16 Dec relay measured a `w:before` clamp on the Google render and found the dose:
`script-devanagari-heavy-08` gap 358 → ≤180 gives **1 page**, and 300 / price-list clear the same way.
That dose is real. **Landing it would be the worst thing this pipeline could do next.**

It would clear the refusal and mark the document "not refused" while the Google render stays at 93.86
share@5px — because clamping one gap moves one line up by 18 pt and changes nothing about the 12.35 pt
per line that Google adds. The pipeline's own instrument cannot see the difference: the LibreOffice
render is at 1.69 and would move to maybe 5, and `regress.py` would be asked to allow a 3-point
deepening for a cleared refusal. The refusal count would go 7 → 6, the report would say "a refusal
cleared", and the document the user opens would be exactly as broken as it is today.

**A refusal is the only signal the pipeline has that a Google render is unusable. It is not a
page-count defect with a fidelity defect hidden behind it — on `script-devanagari-heavy-08` it is a
93.86 % fidelity defect whose only visible symptom is one extra page.** Trading the signal for the
symptom is silencing a detector.

---

## 5. What is landed this run

* `tools/p2w-bench/corpus-convert.py` — `ensure_sidecar()`, called from `convert_shard()` (the path the
  corpus actually takes) and from `convert_one()`. The sidecar step lived only in `convert_one()`, which
  the corpus never calls, so on a cold pod nothing wrote one and the eight image-only scans converted to
  an image-only `.docx` in silence. Measured 17 Dec: seven of them carry one shared body hash
  `2578c1fe0dd6…` — seven different documents cannot share a body hash. The swallowed `except: pass` is
  replaced by a named, non-fatal message. `.py` only; no engine byte changes, so no re-measure is owed.
  Verified: `py_compile` clean, `corpus-convert.py --ensure` reports WARM and rebuilds nothing.

## 6. What the next run should do, in order

1. **Do not chase the seven page counts with `w:before` clamps.** Section 4.
2. **Score the Google export of every refused document** and record it. Until a refusal carries a
   fidelity number, the pipeline cannot tell a 5.76 refusal (`330_cad`) from a 93.86 one
   (`script-devanagari-heavy-08`), and it will keep spending runs on the wrong one. `probe.py`'s
   `score_share5()` already does the arithmetic; what is missing is that it is never applied to a
   refusal.
3. **`330_cad_drawing_sheet` is the one to fix first.** It is 5.76 in Google and 10.83 in LibreOffice,
   refused at 2 pages with 31.0 pt of ink on the surplus sheet — the smallest and most honest win on
   the board. The 17 Dec agent finding already located its mechanism: the shave fires and pays 1373 of
   a 1640 tw debt, 267 tw short.
4. **The fragment merge is still the only arm for the hairline class.** Its population is lines whose
   pitch is below Google's face box; `script-devanagari-heavy-08` is not in it (pitch 273 tw > 260), so
   for that document the merge is not the answer and section 3 is — which means it may not be
   answerable at all without a reader that does not emit a box per drawn line.

---

# ADDENDUM — the whole class, measured, and a second arm that clears a refusal and is still refused

Two sub-agents worked the open questions this run. Their numbers are below; **one of their conclusions
was wrong and this run caught it**, which is why every number here was re-measured in the slot.

## A. All seven refusals, measured in the renderer the user opens

| document | pages src→Google | share@5px LibreOffice (the table) | share@5px **Google** | worst page, Google |
|:--|--:|--:|--:|--:|
| `script-devanagari-heavy-08` | 1 → 2 | **1.69** | **93.86** | 93.86 |
| `eq-matrix-05` | 1 → 2 | 23.67 | **76.98** | 76.98 |
| `itr-computation-with-slab-table` | 1 → 2 | 80.12 | **58.74** | 58.74 |
| `330_cad_drawing_sheet` | 1 → 2 | 10.83 | **5.76** | 5.76 |
| `041122-Account_Opening_Form` | 9 → 12 | 99.02 | **36.88** | **96.72** (p6) |
| `Account_Opening_Form_Fillable_filled` | 9 → 12 | 99.02 | **36.53** | **96.72** (p6) |
| `Prakashan_Print_Fidelity_Handbook` | 10 → 12 | 68.53 | **54.38** | **99.97** (p9) |

Control: re-running `script-devanagari-heavy-08` through the Google path reproduced 93.86 exactly, so
the two halves of the table are on one scale.

**The class is not one defect and the LibreOffice number cannot rank it.** `script-devanagari-heavy-08`
is the best document in the table on the instrument that decides "clean" (1.69) and the worst in
Google (93.86). `330_cad_drawing_sheet` is the reverse (10.83 against 5.76). And the three multi-sheet
forms are the worst offenders by far once you look at a single page rather than page 1: 96.72 and
99.97 — a page of each of those documents is essentially a different page.

## B. The shave-dose arm — clears the refusal, loses characters, refused

The shave at `DocxWriter.java:2783` doses by the distance to a constant
(`GOOGLE_UNDERCOUNT_TW = 1531` minus the page's slack = 1373 tw on `330_cad_drawing_sheet`) instead of
by what the page owes (`cellGrow = 1640` tw). The proposed rule: **the dose is the larger of the two
debts**, with an additive fallback so no page pays less than at HEAD.

Measured, this pod, both legs, engine rebuilt and reverted:

| document | LO share5 | Google pages | Google share5 |
|:--|:--|:--|:--|
| `330_cad_drawing_sheet` | **10.83 → 11.58** (worse) | **2 → 1, CLEARED** | **5.76 → 4.51** (better) |
| `406_passport_mrz_page` | **8.30 → 21.35** (worse), **text_recall 100.00 → 98.21** | not refused, renders correctly today | — |
| `eq-matrix-05` | 23.87 → 23.87 (byte-identical) | — | — |
| `itr-computation-with-slab-table` | 80.12 → 80.12 (byte-identical) | — | — |

**The arm works on the primary renderer and is refused anyway**, and the reason is worth more than the
arm: the deeper dose pays the debt by shaving table growth, and on `406_passport_mrz_page` that growth
carries **characters** — recall 100.00 → 98.21. A document that was not refused and renders correctly
today loses text so that a different document gains a page. That is the exact trade
`OWNERSHIP.md` §5 forbids, and it is the one thing a page-count arm must never do.

**The sub-agent reported both of those movements as "(better)" and concluded "no document got worse".**
`share@5px` up is worse; 10.83 → 11.58 and 8.30 → 21.35 are both regressions, and the recall loss is
the serious one. The numbers were right and the sign was wrong, which is why a run must re-measure what
it is handed.

Not landed. The narrowing the agent proposed (dose `max(boundary − slack, debt − slack)`) leaves 406
untouched but pays 330 only 1482 of its 1640 and moves 330's LibreOffice further than 11.58; it was not
built, and it still cannot clear `330`'s LibreOffice pixel rise of +0.75 without a `DEBT-JUSTIFIED`
entry — which is a decision the next run can take on this measurement rather than a guess.

## C. What this leaves

`330_cad_drawing_sheet` is one defended `DEBT-JUSTIFIED` entry (10.83 → 11.58, +0.75) away from being
Google page-count clean at 4.51 share5, **if** the dose can be narrowed to leave 406 alone. That is the
smallest, most honest win on the board and it is now fully measured. The 406 content loss is the blocker,
not the pixel movement.

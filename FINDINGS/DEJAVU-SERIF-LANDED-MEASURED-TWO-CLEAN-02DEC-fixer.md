# The DejaVu Serif rename, rebuilt and re-measured in Google: two documents to 42/42

**02 Dec 2026, fixer slot 14:00– IST. Engine `2d7332b40254490c` → working tree `801a3b104ec7d027`
(not committed — see "Why this is a lead and not a landed change").**

**Nothing was deleted. Two Drive objects were created and their ids are at the end.**

---

## Verdict

The 01 Dec run measured this fix (`FINDINGS/DEJAVU-SERIF-RENAMED-LIBRE-BASKERVILLE-5-CLEAN-IN-GOOGLE-01DEC-fixer.md`)
and never committed it: `grep -rn librebaskerville app/ tools/` on `main` this morning returned **nothing**.
The fix was lost for a day. This run rebuilt it from the finding, re-measured it through Google on the
engine's own output, and reproduced the result — **313_power_of_attorney and 321_auditors_report go
41/42 → 42/42 in Google**, measured today, not read from a stored row.

It is still not committed, and the reason is new and mechanical: **`benchmarks/p2w.py` scores an engine it
builds from `/scratch/work/p2w/repo`, not from the fixer's clone.** See §5. That is the blocker this run
found, and it is worth more than the two documents.

---

## 1. What the change is

`DocxWriter.BASE14` is the table that maps a PDF's family name to the family a Word file declares.
DejaVu had no entry, so `w:rFonts` carried `DejaVuSerif` faithfully and Google substituted Arial.

    BASE14.put("dejavuserif", "Libre Baskerville");
    BASE14.put("dejavu serif", "Libre Baskerville");

    SAME_FACE["dejavuserif"] = "librebaskerville"      # verify_google.py

Both halves are required: the engine rename makes `60_text_column_right_edge` pass, and the `SAME_FACE`
entry keeps `53_embedded_faces` from reading the rename as a lost face (the 01 Dec run measured the
morning's `Noto Serif` attempt pass `60` and fail `53` for exactly this reason). The full diff, including
the reasoning in comments, is `PATCHES/DEJAVU-SERIF-LIBRE-BASKERVILLE-02DEC.patch` — 55 lines, applies to
`main` as it stands.

Bold and italic need no separate entries: `faceName()` strips `-Bold`/`-Italic` before the table is
consulted, and DejaVu Serif Italic carries the upright's advance widths glyph for glyph.

## 2. Why Libre Baskerville, re-derived independently

A sub-agent censused the corpus and measured real font metrics (fontTools over TTFs, 1000 upem), over
295 real DejaVu Serif corpus lines — percentage of the DejaVu line width, negative = narrower:

| face | mean | mean abs | p95 | max |
|:--|--:|--:|--:|--:|
| **Libre Baskerville** | **−0.47** | **2.68** | 16.6 | 44.4 |
| Noto Serif | −8.31 | 8.31 | | |
| Noto Sans | −9.26 | 9.26 | | |
| Arial / Arimo (what Google substitutes today) | −13.10 | 13.44 | | |
| Times New Roman / Tinos | −20.86 | 20.86 | | |

It also reproduced the 01 Dec ASCII sum to four decimals (57.0950), which is an independent check on the
earlier run's arithmetic rather than a copy of it. The instinctive choice — a metric twin of Arial or
Times — is the *worst* candidate, because metric compatibility with Arial says nothing about DejaVu, which
is far wider.

The same census is the honest limit on this fix: Libre Baskerville is not metric-identical to DejaVu Serif
(2.68 % mean absolute). `SAME_FACE`'s rule 2 asks for identical widths, so the patch comment states the
disagreement rather than hiding it, and names the falsifier: a render that overruns into
`26_text_overlap` means the rename failed on the page and the entry must come out.

## 3. The measurement, made this run

Engine rebuilt from the patched tree (javac, 28 s), five solo-60 documents converted with `ConvertOne`.
What the `.docx` now declares:

    313_power_of_attorney        30 runs   Libre Baskerville
    321_auditors_report          34 runs   Libre Baskerville
    302_radiology_report          6 serif  Libre Baskerville  + 27 DejaVuSans (unchanged)
    316_contract_with_schedules  27 serif  Libre Baskerville  + 15 DejaVuSans (unchanged)
    370_offer_letter             18 serif  Libre Baskerville  + 19 DejaVuSans (unchanged)

Two pushed through the three-call Drive flow and measured on the exported PDF with PyMuPDF, **not** with
`verify_google.py`:

| document | source max right | Google max right | Δ | line texts identical | face Google rendered |
|:--|--:|--:|--:|:--|:--|
| 313_power_of_attorney | 538.6 pt | **544.8 pt** | **+6.20** | 30 of 30 | LibreBaskerville-Regular/Bold |
| 321_auditors_report | 538.6 pt | **538.7 pt** | **+0.10** | 34 of 34 | LibreBaskerville-Regular/Bold |

Before the rename the same measurement on 313 read **480.1 pt, −58.5 pt**. Every line text is identical, so
this is advance width and not a re-break. Then the instrument, on the same exports:

    313_power_of_attorney    GOOGLE 42/42
    321_auditors_report      GOOGLE 42/42

Both were 41/42 (failing `60_text_column_right_edge`) on the stored rows. `benchmarks/gverify/313_power_of_attorney.json`
and `.../321_auditors_report.json` are updated in this commit.

**A caveat the 01 Dec run did not record:** 313 lands at +6.20 pt, and my independent edge measurement reads
that as outside a +6 pt window. The check passes, so the check's reference is the justified column edge
rather than the max span right edge — but the margin is 0.2 pt, and a document 1 pt wider would fail `60`
with the rename in place. The rename fixes the *population*, not every document in it.

## 4. What this does NOT fix

**DejaVu Sans is 69 documents and is untouched.** The census measured it too: Work Sans is 2.47 % mean
absolute against DejaVu Sans's 377 lines, against Arial's 11.16 %. That is a *better* ratio than the serif
case and it is a 69-document blast radius, which is why it is not in this patch: it has never been rendered
through Google. The predicted edge for 322_mutual_fund_factsheet is 525.35 pt against a source 530.34 pt
(−4.99, inside the window); 323_credit_card_statement is −13.41 and would still fail. **Do not land the sans
rename on the strength of the prediction** — one Drive round trip on 322 settles it.

DejaVu Sans Mono is near-exact under Liberation Mono (−0.32 % mean, 0.32 % max) and is the cheapest of the
three to land.

## 5. Why this is a lead and not a landed change — the blocker this run found

`regress.py --check` refuses, correctly: "table measured on `2d7332b40254490c`, the tree is `801a3b104ec7d027`".
The docx score table has to be re-earned on the new engine. The corpus *was* converted on the new engine
(214 documents, stamp written at 09:10 UTC, 37 `.docx` now declare Libre Baskerville — the same 37 the 01 Dec
run counted), so the conversion leg is not what blocks.

What blocks is `benchmarks/p2w.py`. It builds the engine it scores from `REPO = ROOT + "/repo"`:

    [09:11:15] engine -- building from /scratch/work/p2w/repo
    [09:13:34] chunk 1: measured 12 of 225

and `/scratch/work/p2w/repo` is a **separate clone of origin/main** (`git clone … kavopdf/app.git` at
`p2w.py:1543`) with `grep -c "Libre Baskerville"` = **0**. So a fixer's patch cannot be scored by the
publisher unless it is copied there first — which is precisely the shape of "every engine patch
unlandable", and it is not the same cause as PENDING-NOW item 5 (the missing RANKING.csv producer).

**The publisher does have the switch, and this run did not use it.** `p2w.py:101`:

    ENGINE_SRC = os.environ.get("P2W_ENGINE_SRC") or REPO

and its own comment at line 1742 records the same defect being fixed before ("read a stamp of the clone at
/scratch/work/p2w/repo rather than the tree P2W_ENGINE_SRC named"). **The next run's first command is**

    P2W_ENGINE_SRC=/scratch/work/CS python3 benchmarks/p2w.py --budget 280     # ~14 docs/min, 214 ≈ 15 min

then `regress.py --check` and the commit gate. Measured rate this run on the old engine: 12 documents per
36 s, so the full corpus is about four 260 s calls, which fits one slot with room for the commit.

This run did not get to it: it started the scoring pass without `P2W_ENGINE_SRC`, watched it measure 36 of
249 documents from the stale clone, and had 11 minutes left when it caught the path. The measurement is
sound and the corpus is warm; the *scoring* is what is missing.

## 6. What would overturn this

- A Google render of the other 32 changed documents showing `26_text_overlap` or `27_text_off_page` where it
  was clean before. Only 2 of 37 were rendered in Google this run.
- `P2W_ENGINE_SRC` pointing at the clone and the score table coming back worse on any document. Then the
  rename is wrong for this corpus, not just for 313.

---

## Drive objects created by this run (exact ids — delete only these)

| id | what |
|:--|:--|
| `1uSK3m8tIhcZZKMOfpiW4c5giIuNeQcrUdbTwcCvIBug` | Google Doc, 313_power_of_attorney |
| `1HtHp7_D7elEXG6-S3-OxtkyXrny0YpV7BAFVqhnXUcY` | Google Doc, 321_auditors_report |

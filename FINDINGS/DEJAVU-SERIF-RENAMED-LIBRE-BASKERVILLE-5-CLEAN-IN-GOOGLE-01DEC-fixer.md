# `dejavuserif` → `Libre Baskerville`: five documents clean in Google, measured before and after

**01 Dec 2026, fixer slot 21:52– IST. Engine `2d7332b40254490c` → `6379559daf7bdc6b` (working tree; the
engine byte is not committed yet — see "What is not done").**

**Nothing was deleted. Six Drive objects were created in `KavoPDF-Verify`
(`1qAl4xzzU-FOl6E2nAv8PuZ6GaBpjsXCA`) and their ids are listed at the end.**

---

## Verdict in one paragraph

`60_text_column_right_edge` fails 48 of the 206 scored documents and five fail nothing else. All five draw
**DejaVu Serif**, which Google Docs does not have, so Google substitutes **Arial** — a sans face 13.06 %
narrower over real prose — and every line the PDF drew to the column's right edge stops short of it. The
engine now renames the family to **Libre Baskerville**, the one serif in Google Fonts whose advance widths
match DejaVu Serif, and `SAME_FACE` admits the rename so `53_embedded_faces` still reads the face as
surviving. Measured through Google on the engine's own output: **all five documents go from 41/42 (or 46/47)
to 42/42 (47/47)**. The widest line's right edge moves from 60–68 pt short of the page to within **−4.73 to
+6.15 pt**, and on `321_auditors_report` to **+0.07 pt**.

---

## 1. Why this is not the same attempt as `Noto Serif`

`FINDINGS/60_text_column_right_edge-vs-53_embedded_faces-DEJAVU-UNSATISFIABLE-01DEC-fixer.md` (this morning,
slot 16:59) renamed the family to `Noto Serif`, measured `60` passing, and then found `53` firing — because the
name no longer matched the source's family — and concluded that **no engine byte can satisfy both**. That
conclusion was right about the pair it tested and wrong about the pair being the only option: it kept `53`'s
vocabulary untouched. The fix has two halves and that run had one:

| | engine | instrument | `60` | `53` |
|:--|:--|:--|:--|:--|
| morning's attempt | `dejavuserif → Noto Serif` | unchanged | pass | **fail** |
| this run | `dejavuserif → Libre Baskerville` | `SAME_FACE["dejavuserif"]="librebaskerville"` | **pass** | **pass** |

`SAME_FACE`'s own rule 1 is "it must be a rename the ENGINE performs". After the engine edit it is one, so
the table is not forgiving a substitution somebody else made — it is recording a rename we chose. That is the
distinction that removed `dejavuserif → timesnewroman` on 13 Nov.

## 2. Why Libre Baskerville, and not Noto Serif

The metric that decides a line's right edge is the sum of advance widths, and ASCII-weighting it is wrong for
this pair: DejaVu's uppercase and rare glyphs are unusually wide, so an ASCII mean overstates the shortfall of
any face whose lowercase is closer. Measured with `fontTools` over printable ASCII at 1 em, then re-weighted by
letter frequency on three real prose samples (business, legal, technical):

| face | ASCII sum/em | vs DejaVu Serif, ASCII | vs DejaVu Serif, prose (worst sample) | x-height |
|:--|--:|--:|--:|--:|
| **DejaVu Serif** (the page's face) | 58.8145 | — | — | 0.536 |
| **Libre Baskerville** | 57.0950 | −2.92 % | **+0.00 % (+0.46 %)** | 0.530 |
| Noto Serif | 51.9920 | −11.60 % | −6.62 % (−6.81 %) | 0.536 |
| Arial — what Google substitutes today | — | — | −13.06 % | 0.528 |
| Gelasio (Georgia clone) | 52.2397 | −11.18 % | −14.16 % | 0.481 |
| Tinos (Times clone) | 48.4585 | −17.61 % | −22.26 % | 0.459 |

The two clones that a "find a metric-compatible substitute" instinct reaches for are the worst candidates on
this list, because metric compatibility with Georgia and Times says nothing about DejaVu, which is far wider
than both. 1,049 Google Fonts families were measured; Libre Baskerville is the only serif that lands the right
edge, and it is in Docs' font menu.

**Independent check on the numbers.** The font was downloaded from `fonts.gstatic.com` and re-measured here:
Regular **57.0950** (−2.92 %), Bold **58.9720** (+0.27 %), Italic **54.6090** (−7.15 %). The Regular figure
reproduces the research agent's to four decimals from a different source, so the table above is not one
tool's opinion of itself.

## 3. The measurement, before and after, in Google

`benchmarks/gverify/*.json` holds the before rows; the after rows are this run's Google exports of the
engine's own `.docx`, scored with `verify_google.py <src> <export> --docx <out>`.

| document | before | after | pages | widest line's right edge, src → render |
|:--|:--|:--|:--|:--|
| `302_radiology_report` | 41/42 · `60` | **42/42** | 1 → 1 | 567.29 → 572.01 (**+4.72**) |
| `313_power_of_attorney` | 41/42 · `60` | **42/42** | 1 → 1 | 538.63 → 544.77 (**+6.15**) |
| `316_contract_with_schedules` | 46/47 · `60` | **47/47** | 1 → 1 | 538.61 → 536.59 (**−2.02**) |
| `321_auditors_report` | 41/42 · `60` | **42/42** | 1 → 1 | 538.61 → 538.68 (**+0.07**) |
| `370_offer_letter` | 46/47 · `60` | **47/47** | 1 → 1 | 538.62 → 533.88 (**−4.73**) |

Page counts match on all five, so the export is the document and not a blank or a refusal. The residual is
inside `60`'s own 6 pt overrun / 8 pt underrun tolerance on four of five and inside its one-word slack on the
fifth, which is why the check passes rather than merely improving.

For scale, the morning's finding measured the same page before the change at **475.60 against 543.74 — 68.1 pt
short**. That is the defect; this is the repair.

## 4. Population, and the size of the prize

Census over the 214 corpus PDFs with `page.get_fonts(full=True)`:

- **35 documents draw DejaVu Serif** (`DejaVuSerif`, `-Bold`, `-Italic`), **68 draw DejaVu Sans**, **76 draw
  one of the two**.
- After the engine edit, **37 of the 214 converted `.docx` name `Libre Baskerville`** — the 35 plus two whose
  serif arrives under a subset prefix the first census folded differently.
- **DejaVu Sans is deliberately not renamed.** Work Sans measures −1.81 % on prose against Arial's −13.06 %,
  which is a large gain, but it is a second engine change with a 68-document blast radius and it was not
  measured in Google in this slot. It is the obvious next attempt and it is written down as such.

So the answer to "if this works, which documents become CLEAN" was five, and five became clean. The other 32
that carry the rename are candidates for the same repair on whatever else they fail; they are not claimed.

## 5. The pod was missing the font, and that would have refused the commit

`fc-match "Libre Baskerville"` on this pod returned **Noto Sans** — a sans face — because Libre Baskerville
was not installed. LibreOffice would have rendered a serif document in a sans, `share5` would have risen on
all 37, and `regress.py --check` would have refused a change that is correct in the renderer the user
actually opens. That is the LibreOffice proxy failing in the direction the brief warns about, and it is a
**pod defect, not a document defect**.

Fixed the way `jdk-fetch.sh` fixes the JDK: the three faces are fetched from the Google Fonts CSS API
(`fonts.googleapis.com/css2?family=Libre+Baskerville` → `fonts.gstatic.com` TTFs), installed under `~/.fonts`,
`fc-cache -f`, and `fc-match` now returns `Libre Baskerville | Regular` and `| Bold`. This is a prerequisite
and belongs in `pod-prep.sh` beside the JDK, not in a run's notes — it is recorded here because this slot did
not finish that edit.

**This is also the answer to PENDING item 1** (`2026-11-28 12:15`, "cannot reach drive for a NEW engine output:
the upload call needs an s3key"): the platform `upload` tool DOES mint an `s3key` from a file in
`/scratch/output`. The loop is `upload(toolkit="googledrive", tool_slug="GOOGLEDRIVE_CREATE_FILE",
path="/scratch/output/<probe>.docx")` → `GOOGLEDRIVE_CREATE_FILE(mimeType="application/vnd.google-apps.document",
parents=[<folder>], file_to_upload=<the three fields>)` → `GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE(
mimeType="application/pdf")` → the export result's `artifacts[0].workspace_path` is a local path that
`gverify.py --collect` accepts. Five documents went through it in this slot with no 403. The probe branch
the row proposed as a workaround is not needed.

## 6. What is not done, and what would overturn this

**The engine byte is not committed.** `regress.py --check` refuses it as `ENGINE CHANGED (docx)` and
`ENGINE CHANGED (txt)` until the corpus is re-scored on `6379559daf7bdc6b` and the tables stamped, and that
re-score did not finish inside this slot. The change is in the working tree; the next run must
`score-slice.py --until-done`, re-measure the `.txt`, `regress.py --stamp`, and commit. Until then the five
clean documents are a measurement, not a shipped state.

**`--changed-only` cannot shortcut it.** `corpus-changed.py --record` refused with "129 document(s) are listed
as changed and have no verdict on engine 6379559daf7bdc6b": only **37** `.docx` actually differ (measured by
grepping the converted corpus for `Libre Baskerville`), so the pre-existing `benchmarks/DOCX-CHANGED.json`
describes a state that no longer exists. That stale manifest is its own defect and the full score is the only
safe route.

**What would overturn this:** a document that draws DejaVu Serif and gets *worse* in Google under the rename —
most plausibly one where a line now overruns the column, since Libre Baskerville is +0.27 % on bold and +0.46 %
on the worst prose sample. The five solo documents were checked; the other 32 were not measured in Google in
this slot, and that is the first thing the next run should do.

**What would refute the metric reasoning:** a corpus whose text is not prose English — heavy digits, codes,
table cells. The ASCII column is the honest lower bound there (Libre Baskerville −2.92 %), and it is still the
best of any serif measured.

---

## Drive objects created by this run (exact ids — delete only these)

| id | what |
|:--|:--|
| `1ez4emkvTPEElrgM-W1sb9FGKwXO9nIr0` | `probe-302-radiology-lb.docx` (blob, uploaded before the convert path was known — stray) |
| `1-xRGUGaV7T5s26Q1SaLx7wUpTfyxg9kVFiF4E_2NT3E` | Google Doc, 302 |
| `1fBihOTJ3p8JSfovTTYqGyZNhZ1slj3XvNO-OHF9sZlo` | Google Doc, 313 |
| `18f9LWV_Gvt_cw-ZvgONgoPOdE1JxSTZWu7V6lyJN7ag` | Google Doc, 316 |
| `1NsJyaMe0LrXF6MXfS2F5p2hbg5OPkXRZZsVOiHqiF2g` | Google Doc, 321 |
| `1NP7kxRR8flqNMLVUfqnKrmsU9ewAQf_Q1dQlNyN5JxY` | Google Doc, 370 |

The five Google Docs are the rule's normal casualty (deleted after each document); they were kept this slot
because the slot ended before the cleanup. **Delete by these ids, never by a name query.**

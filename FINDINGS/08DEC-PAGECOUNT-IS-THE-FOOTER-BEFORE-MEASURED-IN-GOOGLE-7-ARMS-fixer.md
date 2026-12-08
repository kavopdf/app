# THE PAGE-COUNT REFUSAL IS THE FOOTER'S `w:before`, NOT THE LINE BOX — MEASURED IN GOOGLE, ONE DOCUMENT, SEVEN ARMS

08 Dec 2026 · fixer slot 19:54 · engine in tree `2603b0b2b3f1faaa` · LibreOffice 1 page, Google 2 pages

## Why this was worth a run

`pending.py` lists 277 rows. Cross-reading every one against its committed Google verdict:

| | rows |
|:--|--:|
| `page_count_refused` in Google — scored on NOTHING | **228** |
| scored and failing at least one check | 24 |
| scored and CLEAN (closeable by measurement) | **0** |
| no verdict on file | 25 |
| **total** | **277** |

228 of 277 rows (82 %) cannot be closed by any code change, because a refused document is scored on
nothing: there is no check to pass and no share5 to move. `10_stamp_as_image` — row 1 of the queue — is
one of them. The whole queue is downstream of the refusal, so the refusal is the work.

## The mechanism, measured on `10_stamp_as_image`

The engine writes the page's footer as an ordinary BODY paragraph whose distance from the last body line
to the foot of the sheet is carried in `w:before`:

```
p48  "Sales Manager"                       w:before="989"   w:line="11"  exact
p49  "Bharat Agencies • Order BA/SO/… Page 1"  w:before="7027"  w:line="11"  exact   <- 351.35 pt
p50  (empty, hosts 1 anchored drawing)     w:before="0"     w:line="1"   exact
```

`w:before="7027"` is 351.35 pt of space-before on one paragraph. LibreOffice lays a paragraph whose
space-before overflows the sheet by letting it overflow — the footer lands at y = 796.5 and the document
is ONE page. Google Docs does not: it moves the whole paragraph to the next page instead, and the sheet
becomes two.

Seven arms, one document, every arm uploaded to Drive, converted to a Google Doc and exported as PDF:

| arm | change to p49 | Google pages | Google p1 text bottom | p2 carries |
|:--|:--|--:|--:|:--|
| A | none (HEAD) | **2** | 631.7 | footer + the page-anchored stamp |
| B | `w:before` 7027 → 6927 (−5 pt) | **2** | 631.7 | footer |
| C | `w:before` 7027 → 6727 (−15 pt) | **2** | 631.7 | footer |
| D | `w:before` 7027 → 6427 (−30 pt) | **2** | 631.7 | footer |
| E | `w:before` 7027 → 5000 (250 pt) | **2** | 631.7 | footer |
| F | p50 removed, p49 kept | **2** | 631.7 | footer |
| G | p49 AND p50 removed | **1** | 631.7 | — |

Arm G is the proof: with the footer paragraph gone the document is one page and nothing else changes.
Arm F is the control that rules out the trailing empty paragraph. Arms B–E are the dose–response and
they place the threshold: the body ends at **631.7 pt** on an 842 pt sheet, so **210.3 pt** of space
remains, and 250 pt of space-before is already too much. The engine writes **351.35 pt** — 141 pt over.

## Two levers this run also refuted, with numbers

**1. The line box. `-Dp2w.lineRule=autoflow`, LO share5, HEAD vs autoflow, same instrument:**

| document | HEAD | autoflow | Google pages after autoflow |
|:--|--:|--:|:--|
| `10_stamp_as_image` | 5.90 | **15.76** | **2** (unchanged) |
| `365_recipe_card` | 13.84 | 14.75 | **2** (unchanged) |
| `19_hanging_indent_txtpos` | 0.00 | 0.00 (share1 0.19 → 36.21, tone 97.69 → 73.89) | — |
| `eq-display-02` | 9.45 | **45.15** | — |

The line box does not move the page count on the stamp family at all, and it costs the LibreOffice leg
up to 35 share5 points. **The line box is not this class's lever.** That is now measured in Google, not
argued from geometry.

**2. Pitch-in-line. `-Dp2w.pitchinline=1` on `10_stamp_as_image`** — the construct the code already
carries at `DocxWriter:250`, which moves the whole pitch from `w:before` into `w:line`:

```
first word baseline y   HEAD 51.2  ->  pitchinline 38.5   (−12.7 pt)
last word baseline  y   HEAD 796.5 ->  pitchinline 726.2  (−70.3 pt)
```

LibreOffice is NOT unchanged by it, so it is not free on the LO leg either. Refuted on one document in
90 seconds, which is the whole point of testing one document before building for the class.

## What the fix has to be, and what it is not

The footer is page furniture. The engine writes it into the BODY flow because that is where the page
measured it, and it reaches the foot of the sheet by spending `w:before` equal to the remaining height.
Both readers accept that until the remaining height is exceeded — then LibreOffice overflows and Google
reflows. **Any construction whose correctness depends on space-before being allowed to overflow is
one-legged, and this one is.**

The constructs that consume no body flow are the ones both readers honour identically: a real
`<w:footer>` part referenced from `sectPr` (the tree writes `sectPr` with no `footerReference` at all),
or a framed/anchored paragraph. Either is an engine change of real size — `DocxWriter` writes one
`sectPr` and no footer part today — and it needs the full-corpus gate, so it was not attempted in this
slot with 30 minutes left.

**Do not shave the gap.** Arms B–E show that shaving it only moves the threshold; the footer has to stop
being flow.

## Reproduce

```bash
# arm G, the one that proves it (30 s, one Drive round trip)
cd /tmp && rm -rf dx && mkdir dx && cd dx && unzip -q /scratch/work/p2w/out/10_stamp_as_image.docx
python3 - <<'PY'
import re
x=open("word/document.xml",encoding="utf-8").read()
paras=[m for m in re.finditer(r'<w:p\b.*?</w:p>|<w:p/>',x,re.S)]
for i in (50,49):
    s,e=paras[i].span(); x=x[:s]+x[e:]
open("word/document.xml","w",encoding="utf-8").write(x)
PY
zip -q -r -X /tmp/nofoot.docx . && cp /tmp/nofoot.docx /scratch/output/nofoot.docx
# then upload -> GOOGLEDRIVE_CREATE_FILE(mimeType=gdoc, parents=[verify folder]) -> export PDF -> count pages
# measured: 1 page. HEAD: 2 pages.
```

## The census this opens

Every refused document's extra page carried exactly one `drawing`. On this document that drawing is the
page-anchored stamp, which Google re-places on the page its footer went to. So the stamp is a passenger,
not the cause, on at least this document — which corrects the working assumption recorded in
`FIXER-BRIEF.md` that the stamp family's overflow "is a table row and an image".

The next run should take the same seven arms on a document from the `('noimg','drw','txt')` group — 115
of the 190 refusals have no image at all on the extra page — and confirm whether the footer paragraph is
the single mechanism behind the whole 228-row block. If it is, one construct fixes 82 % of the queue.

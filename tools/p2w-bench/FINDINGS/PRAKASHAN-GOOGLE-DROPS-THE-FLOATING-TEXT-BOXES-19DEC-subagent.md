# PRAKASHAN — why Google's import loses the text

Diagnosis only. Nothing in the clone was modified, nothing was committed, the engine was not built.
All work was done on copies under `/scratch/work/PX/`.

Document: `Prakashan_Print_Fidelity_Handbook`
Shipped `.docx`: `benchmarks/gv-auto/Prakashan_Print_Fidelity_Handbook.docx` (4,281,672 bytes, 33 media parts)
Source PDF: `benchmarks/corpus-extra/Prakashan_Print_Fidelity_Handbook.pdf` (3,079,884 bytes, 10 pages)

---

## 0. Provenance — read this before quoting any number below

**The shipped `.docx` is not the build the 18 Dec Google verdict was measured on.**

    $ python3 -c "import hashlib,zipfile; z=zipfile.ZipFile('orig.docx'); \
        print(hashlib.sha256(z.read('word/document.xml')).hexdigest()[:16])"
    204573ac9b714b4c
    benchmarks/gverify/Prakashan_Print_Fidelity_Handbook.json -> "docxml": "e26d74a2601b269a"

I scanned every `.docx` over 500 kB in the clone for the recorded hash (`e26d74a2601b269a`) and found
none: 3 candidates, 0 matches. `find / -xdev -iname "*Prakashan*"` returns only the one `.docx`, the
source PDF, the two verdict JSONs and five FINDINGS write-ups — there is no second build anywhere in
this sandbox. Google's export PDF (`Prakashan_Print_Fidelity_Handbook.refused.pdf`) is **not** in the
repo, so the 11,693 figure is taken from the brief and cannot be re-measured here.

**The "29,331 characters" baseline does not reproduce on the shipped bytes.** No tool in the repo
owns that number (it appears only as prose in the 19 Dec finding and in HANDOFF/LAST-MESSAGE). The
counting method *is* reproducible — the brief's source figure, 23,231, is exactly
`len(page.get_text())` summed over the source PDF — and applying the same method to this `.docx`
gives:

| measurement | command | characters |
|:--|:--|--:|
| source PDF, raw `get_text()` | `pymupdf.open('source.pdf')` | **23,231**  ← reproduces the brief |
| source PDF, whitespace-stripped | same | 19,187 |
| our `.docx`, sum of `w:t` in `word/document.xml` | `analyze.py` | **22,495** |
| our `.docx`, whitespace-stripped | same | 19,211 |
| our `.docx` rendered by LibreOffice, raw text | `soffice --convert-to pdf` | 23,430 |

So this `.docx` holds **22,495** characters of text, not 29,331; the 29,331 is 6,836 above anything
measurable from the file that ships. Everything below is therefore stated against **22,495**, and the
conclusion is checked against the brief's 11,693 rather than assuming it.

---

## 1. Experiment A — the text is not inside the images

Built a copy with **all 33 `word/media/*` parts removed and every `.xml` part kept**
(`analyze.py`):

    $ python3 analyze.py
    EXPERIMENT A: wrote /scratch/work/PX/nomedia.docx
      parts kept   : 9
      media dropped: 33 parts, 4413453 bytes
      xml parts kept: 7 -> ['[Content_Types].xml', 'word/document.xml', 'word/styles.xml',
                            'word/theme/theme1.xml', 'word/settings.xml', 'docProps/core.xml',
                            'docProps/app.xml']
      document.xml identical in both: True (1012954 bytes)
      nomedia.docx size: 57004 bytes (orig 4281672)
      sum(len(w:t.text))                = 22495   (w:t nodes: 1115)

**What this proves.** Remove all 4.41 MB of embedded media and `word/document.xml` is byte-identical
(`True`) and still carries **22,495 characters** — 1.92× Google's 11,693. The text does not live in
the images; the images are 33 raster parts and `document.xml` references them exactly 33 times
(`total a:blip references in document.xml: 33`). So Google is **not** dropping text that is painted
into pictures. It is discarding text that our geometry places somewhere Google will not render.

## 2. Experiment B — where the text lives, structurally

Each `w:t` counted exactly once, bucketed by its innermost enclosing construct (`split.py`,
`boxes.py`). `w:framePr`, `w:pict`, `mc:AlternateContent`, `w:sdt`, `w:object`, headers/footers and
`w:instrText` are all **absent** from this file, so the split is exhaustive:

| construct | raw chars | ws-stripped | `w:t` nodes | of which letters/digits | verbatim in source PDF |
|:--|--:|--:|--:|--:|--:|
| **text box** — `w:txbxContent` inside `w:drawing` | **12,023** | 10,183 | 406 | 9,101 (75.7 %) | **98.4 %** |
| **table cell** — `w:tbl` | 5,740 | 5,078 | 443 | 4,478 (78.0 %) | 90.8 % |
| **plain body paragraph** | 4,732 | 3,950 | 266 | 3,717 (78.6 %) | 83.6 % |
| **TOTAL** | **22,495** | 19,211 | 1,115 | 17,296 | — |

Census of the constructs themselves:

    w:tbl 14   w:tr 80   w:tc 317   w:p 905   w:drawing 502
    w:txbxContent 349   wps:txbx 349   w:framePr 0   w:pict 0
    mc:AlternateContent 0   mc:Choice 0   mc:Fallback 0   w:sdt 0   w:object 0

And every one of the 502 drawings is a **page-anchored, behind-text floating shape** — not one is
inline:

    DRAWINGS: 502 total
      anchor  textbox=True    349 drawings    12023 chars
      anchor  textbox=False   153 drawings        0 chars
      inline with textbox : 0
      anchor with textbox : 349
      anchor positioning: behindDoc=1 relativeFromH=page relativeFromV=page   502 / 502

Each text box holds **one text fragment, absolutely positioned**, and a single line of prose is
split across several boxes — this is the writer placing every PDF run at its PDF coordinate:

    y=131.3pt x= 53.9pt 'Typography and character coverage'
    y=131.3pt x=212.2pt '.'
    y=131.3pt x=214.9pt '.....................................'
    y=131.3pt x=314.9pt '.'
    y=131.3pt x=318.2pt ' 3'
    y=186.2pt x= 60.9pt 'straint. The reader should never no‐'
    y=186.2pt x=216.4pt 'length.'

This is not decoration and not dot leaders: **320 of the 349 boxes contain letters or digits
(11,423 chars)**; only 29 boxes (600 chars) are punctuation/leader-only. 98.4 % of the text-box
characters appear verbatim in the source PDF, so the boxes carry real document text, not
ornamentation.

## 3. The deletion test — which bucket Google keeps

Removed all 349 text-bearing anchored drawings from a copy (`prove.py`), then measured both the XML
and a LibreOffice render:

    removed 349 text-bearing anchored drawings from the copy
      XML w:t chars after removal: 10472 (was 22495)
    LibreOffice render:
      orig.docx    : 23430 chars, 11 pages
      noboxes.docx : 11075 chars, 11 pages
      difference   : 12355 chars

Put beside Google's measured import:

| | characters |
|:--|--:|
| our `.docx`, all text | 22,495 |
| **Google's import of our `.docx`** | **11,693** |
| our `.docx` with the 349 text boxes deleted — LibreOffice render | 11,075 |
| our `.docx` with the 349 text boxes deleted — XML alone | 10,472 |
| loss against the 22,495 I can measure | 10,802 |

Google's 11,693 lands **between the two box-free measurements**, 618 chars (5.6 %) above the
LibreOffice render of the box-free file and 1,221 (11.7 %) above its XML count — the same order of
raw-vs-whitespace slack seen on the source PDF (23,231 raw / 19,187 stripped). Google is keeping
essentially exactly the text that survives when the floating text boxes are deleted.

---

## 4. The single most likely construct

**`w:txbxContent` inside a `w:drawing`/`wp:anchor` shape, anchored `relativeFromH=page`,
`relativeFromV=page`, `behindDoc="1"` — 349 shapes carrying 12,023 characters, 53.4 % of the
document's text, 11,423 of them letters and digits.**

The number that supports it: **12,023 chars in text boxes vs 10,802–17,638 chars lost**, and the
box-free file measuring **11,075 (LibreOffice) / 10,472 (XML)** against Google's **11,693** — a 5.6 %
agreement. Nothing else in the file is large enough to account for the loss: table cells (5,740) and
plain body (4,732) together are 10,472, and Google keeps them.

This is precisely the construct `OWNERSHIP.md` §5 forbids: *"Do not use a construct Google does not
honour. LibreOffice supporting it proves nothing."* LibreOffice honours it — it renders the same
`.docx` at 23,430 characters and 11 pages — and Google does not. Secondary evidence consistent with
that reading: Google's export carries **480 image placements against our 33 media parts** (14.5×),
i.e. its importer is rasterising the floating shapes; 137 of our 153 non-text vector shapes survive
as vector drawings. The `480` does not decompose cleanly into 349 + 33, so I state the rasterisation
as a plausible mechanism, **not** a measured one.

## 5. What measurement would confirm it

1. **The decisive one (needs Google).** Import `nomedia.docx` (all 33 media parts stripped, every
   `.xml` part kept, `document.xml` byte-identical, 57 kB) into Google and export it. Prediction: the
   export still carries ~11,000–11,700 characters — i.e. stripping 4.41 MB of media changes nothing,
   which is Experiment A closed end-to-end in Google rather than by inference.
2. **The attribution one (needs Google).** Import `noboxes.docx` (349 text-bearing anchors removed)
   and export it. Prediction: the export character count is unchanged from the current 11,693
   (±2 %), and the page count drops. If instead the count collapses, the loss is not the boxes.
3. **The one that would overturn this diagnosis.** A build where the same 12,023 characters are
   emitted as plain body paragraphs / table cells (no `w:txbxContent`, no `wp:anchor`) and Google's
   import returns ~22,500 characters. That converts the correlation above into causation and is also
   the fix.
4. **Cheap regression guard, no Google needed.** `gverify.py` already records `chars` per extra page
   (`len("".join(txt.split()))`, gverify.py:453). Add the same census over *all* pages, and fail any
   document whose Google export carries less than, say, 85 % of the `w:t` character count in its own
   `document.xml`. Prakashan would have failed on 18 Dec at 11,693 / 22,495 = 52 %.

---

## Appendix — every command that produced a number in this report

    git clone --depth 1 https://github.com/kavopdf/app /scratch/work/CS
    cp CS/benchmarks/gv-auto/Prakashan_Print_Fidelity_Handbook.docx /scratch/work/PX/orig.docx
    cp CS/benchmarks/corpus-extra/Prakashan_Print_Fidelity_Handbook.pdf /scratch/work/PX/source.pdf
    find . -iname "*Prakashan*"            # 1 docx, 1 pdf, 2 verdict json, 5 findings
    find / -xdev -iname "*Prakashan*"      # same set; no second build anywhere
    python3 -c "hashlib.sha256(z.read('word/document.xml'))..."   # 204573ac9b714b4c vs recorded e26d74a2601b269a
    python3 analyze.py     # Experiment A: media-stripped copy, w:t sum, construct census
    python3 boxes.py       # 502 anchors all behindDoc=1 page/page, 349 with text boxes, 0 inline
    python3 split.py       # per-construct split, source-PDF coverage
    python3 prove.py       # delete 349 anchors -> XML 10,472; LibreOffice 23,430 -> 11,075
    python3 -c "pymupdf ... source.pdf"        # 23,231 raw / 19,187 stripped / 10 pages
    soffice --headless --convert-to pdf --outdir lo orig.docx   # 23,430 chars / 11 pages
    python3 -c "alnum census ..."              # 11,423 of 12,023 text-box chars are letters/digits

Copies created under `/scratch/work/PX/` only: `orig.docx`, `source.pdf`, `nomedia.docx` (57 kB,
no media), `noboxes.docx` (349 anchors removed), `lo/orig.pdf`, `lo2/noboxes.pdf`.
No file in `/scratch/work/CS` was written, moved or deleted.

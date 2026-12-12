# PAGE-COUNT: THE BAND-ROW OVERFLOW HYPOTHESIS, MEASURED AND MOSTLY REFUTED

12 Dec 2026, relay slot (`:10`), engine in tree `30b5fab92ee3657c`, 20 Google / 7 LibreOffice refused.

Row taken: `page-count:newspaper-2col-fullwidth-headline`
(class id `page-count:newspaper-2col-fullwidth-headline`) (pending row 237, attempt 2 -> 3 of 5).
This file also records attempt 4 on the same row: the band-row geometry, measured over all 23.

**CORRECTION, same run.** An earlier draft of this file, and the `--reason` of attempt 3, said the
band row is "placed at 363.89 and 576.6 pt tall, so 940 pt on an 842 pt sheet". The 940 is wrong: the
same call that prints `subTop=363.89` prints `rowTop=169.80`, and the row is written at 169.80.
The two numbers disagree with each other, which is the real finding; the arithmetic built on the wrong
one is withdrawn here and nowhere else.

## 1. The attempt that was taken: the auto line box, live through Drive

Instrument: platform `upload` -> `GOOGLEDRIVE_UPLOAD_FILE` -> `COPY_FILE_ADVANCED` as
`application/vnd.google-apps.document` -> `EXPORT_GOOGLE_WORKSPACE_FILE`; pages read with PyMuPDF.
Variant folder `variant-auto-12dec` (`1iW1LObg-Ev1SdXvEdVKEAFvev0EJt6I0`) inside the corpus folder.
Nothing written to the Drive root, nothing deleted, no corpus document replaced.

| document | src | Google before | Google after `auto` + `autoEm 1.18` | LO before | LO after |
|---|---:|---:|---:|---:|---:|
| newspaper-2col-fullwidth-headline | 1 | 2 | **2** | 2 | 2 |
| newsletter-3col-header-footer | 1 | 2 | **2** | 2 | 2 |
| 041122-Account_Opening_Form | 9 | 14 | **14** | 10 | — |

This **reproduces** the 12 Dec 02:55 round trip in
`FINDINGS/AUTO-LINE-BOX-CLEARS-10-OF-23-AND-REGRESSES-3-12DEC-ExplA-01-fixer.md` on the current
engine: that file records the same two as "refused, unchanged" and 041122 as worse. It is not new
evidence for those three, and the next run must not spend an upload re-taking it.

The construct did reach the documents (it is not a flag that did nothing):

    distinct <w:spacing> values differing head vs auto:   newspaper 12, newsletter 22, 041122 240
    band row w:trHeight:                                  newspaper 11667 -> 11532 tw
                                                          newsletter 11339 -> 11160 tw

And the pitch it controls is already right, which is why it cannot buy these pages:

    Google, body on page 2 : median line gap 12.1 pt
    source, body on page 1 : median line gap 12.4 pt

## 2. What the writer says about its own band — the new number

`-Dp2w.debugRow=1`, newspaper, HEAD:

    ROWBAND   subTop=363.89 subBottom=717.49 bandPt=353.60 mode=0
    ROWHEIGHT rowTw=10776 = 538.80 pt, rowTop=169.80 cols=2 mode=0
    ROWBAND   subTop=363.89 subBottom=717.49 bandPt=353.60 mode=0
    ROWHEIGHT rowTw=11667 = 583.35 pt, rowTop=169.80 cols=2 mode=0

and under `-Dp2w.lineRule=auto -Dp2w.autoEm=1.18`:

    ROWBAND   subTop=363.89 subBottom=717.49 bandPt=353.60 mode=2
    ROWHEIGHT rowTw=11532 = 576.60 pt, rowTop=169.80 cols=2 mode=2

Three things the same call prints that do not agree:

1. **the band is 353.60 pt** (363.89 .. 717.49) but **the row is 576.60 pt** — 223 pt more than the
   band it was measured against;
2. **the row is placed at 169.80**, 194 pt *above* the band's own top, so the overflow arithmetic does
   not follow from the band at all;
3. **auto collapses two rows into one** (HEAD writes 538.80 + 583.35 pt, auto writes 576.60 pt) and the
   single row then fits the model's sheet (169.80 + 576.60 = 746.40 < 842) — while Google still
   renders two pages, with the body beginning at y=228 on page 2 and page 1's body area empty below
   y=288. Google's own masthead+headline is taller than the 169.80 the writer assumed, and
   288 + 576.60 = 864.60 does not fit.

So on this document the page count is set by where the writer *thinks* the band starts, not by the
line box. That is a band-placement defect and it is a different arm from every line-box arm.

## 3. The hypothesis that is now refuted, with a tool that refutes it in one conversion

New instrument: **`tools/p2w-bench/rowband.py`** — runs the engine with `-Dp2w.debugRow=1`, one
document per invocation, and reports every band row's top and height against the sheet height taken
from the source PDF. A row whose `top + height` exceeds the sheet cannot fit its page in any renderer,
which is a page-count refusal found with no upload spent.

    python3 tools/p2w-bench/rowband.py 320_balance_sheet_statutory newspaper-2col-fullwidth-headline
    P2W_PROPS="-Dp2w.lineRule=auto -Dp2w.autoEm=1.18" python3 tools/p2w-bench/rowband.py <docs>

Result over all 23 refused documents, on the default build:

    19 of 23 have NO band row at all
     4 of 23 have band rows (363_warranty_card, 401_trifold_brochure,
                           newsletter-3col-header-footer, newspaper-2col-fullwidth-headline)
     1 of 23 has a band row that overflows its sheet:
           Prakashan_Print_Fidelity_Handbook  over by 5.8 pt (top 214.6 + row 633.2 = 847.7 on 842)

**The band row is not the class's explanation.** For 19 of the 20 Google refusals the page count is
set by plain flow with no band row in the document at all, and only `Prakashan` is a genuine row
overflow. That is worth knowing before anyone builds a band-model change for the whole class.

## 4. The other two rows, same instrument

* `newsletter-3col-header-footer`: the surplus page carries **the running footer alone** — 208
  characters, `Meridian Textiles Ltd. … Page 1 of 1 … Circulation: 4,120 employees`. Body fills
  page 1, footer spills. Same shape as the 10 Dec `76_devanagari_table` measurement. Its band row is
  11160 tw = 558.0 pt at top 188.9 = 746.9 on 842 — fits, so this is a footer-band defect.
* `041122-Account_Opening_Form`: 14 pages before and after, 88 `w:trHeight` rows, no band row.
  Consistent with the 12 Dec 02:55 finding: the multi-sheet forms are a hard-page-break class.

## 5. What the next run should do with the 20

1. **The 10 that `auto` clears are the win and they are already measured** (`320`, `363`, `390`, `59`,
   `bus-timetable`, `price-list-2col-dense-right-aligned`, `price-list-right-aligned-amounts`,
   `script-devanagari-heavy-08`, and the two in the 02:55 file). Land that as a scoped build, not the
   corpus-wide one: `-Dp2w.lineRule=auto` corpus-wide is refused by the google-safe ratchet
   (`w:before-any` 1273 -> 1452) and is not what the evidence supports.
2. **Do not take `newspaper` or `newsletter` to the line box again** — measured twice now, both times
   unchanged, and the pitch is already correct.
3. Use `rowband.py` before any band-model work, and `-Dp2w.debugRow=1` on any single document: the
   disagreement between `subTop` and `rowTop` is printable in one command with no corpus and no Drive.

## 6. Numbers this file may be checked against

    python3 tools/p2w-bench/pagecount.py                     # 20 Google / 7 LO refused, unchanged
    python3 tools/p2w-bench/gverify.py --report | head -4    # 244 verified, 13 pass, 20 refused
    python3 tools/p2w-bench/rowband.py <doc>                 # band rows vs sheet

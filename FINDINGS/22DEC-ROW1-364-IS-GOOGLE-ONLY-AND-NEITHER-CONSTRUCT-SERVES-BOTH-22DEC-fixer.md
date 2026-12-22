# Row 1 `364_event_ticket`: the displacement is GOOGLE-ONLY, and neither line construct serves both renderers

Run: fixer, 22 Dec 2026 (22:21 IST claim). Stage B (both refusal counts 0, 181 pending rows).

## The row

    364_event_ticket   Google 37/42   fails 04_chars_missing, 18_displacement, 23_line_pitch,
                                           45_char_accuracy, 59_shape_anchor
                       LO     41/42   fails 18_displacement

Three prior attempts are already spent on this row, all on the LINE-BOX HEIGHT family
(`ATTEMPTS.json`): a one-line table-cell hairline box, a 1.18 em exact box clamped to the pitch,
and the same box unclamped. All three were reverted. So the mechanism had to be something the
three did not touch.

## What the document actually is

One A4 page, `w:pgMar w:top="1550"` (77.5 pt), 22 top-level flow paragraphs and **88 anchored
drawings** — the ticket frame is drawn as page-anchored shapes; the text is a parallel flow.

Every flow paragraph is `w:lineRule="exact"` with a hairline `w:line` (1–13 twips) and the pitch
carried in `w:before`:

    0.65  52.0  18.0  19.85  10.0  10.0  11.3  11.3  10.0  10.0  11.3  11.3
    10.0  10.0  10.0  10.0  100.1 20.05 15.95 68.0  12.0  0.05     (pt per paragraph)

## The measurement that separates the two renderers

The docx at HEAD was rendered with `soffice` and its text blocks compared to the source PDF:

    block                 source y   LO y    delta
    MERIDIAN LIVE           70.4     70.0    -0.4
    WAREHOUSE SUMMIT       114.8    114.0    -0.8
    Two-day conference     141.9    141.6    -0.3
    TEAR-OFF STUB          330.7    330.4    -0.3
    WS24-4471-0082         347.6    347.2    -0.4
    Terms: entry subject   435.1    434.8    -0.3

**LibreOffice is correct to within 1.6 pt on every block.** It honours `lineRule="exact"` and
advances each paragraph by `before + line/20`.

Google is not:

    med_dy 85.9   worst_dy 245.3   runs_matched 20   n_out 20   budget 2
    out_runs: WS24-4471-0082 +245.3, Terms +140.3, ANANYA RAO +132.6, TEAR-OFF STUB +111.4,
              HALL 3 / GA +105.0, TICKET NO. +95.5

The displacement **grows down the page** (+95 near the top, +245 at the ticket number). That is
cumulative, not a fixed offset: Google does not implement `lineRule="exact"`, so each of the 22
hairline paragraphs advances by more than the pitch the PDF drew, and the error sums. This is the
same mechanism the file already documents at `DocxWriter.java:247`.

## Two attempts, both refuted by measurement

### 1. `-Dp2w.anchorkeep=0` — REFUTED BEFORE ANY GOOGLE CALL

`ANCHOR_KEEPS_FLOW` (`DocxWriter.java:238`) decides whether an anchored box keeps flow space or
resets the flow to the box's own baseline. With 88 anchors in 22 paragraphs it looked like the
candidate. It is not:

    sha256(word/document.xml)  HEAD 3c32945383192769 67135 bytes 88 anchors
                               arm  3c32945383192769 67135 bytes 88 anchors   IDENTICAL

The engine's own census reports `zeroGapAnchored=0` for this page — no anchored box here is in the
zero-gap class the property governs, so the flag has no reach. A property that leaves the document
byte-identical cannot move a check, and this was established in one conversion instead of one
Drive round trip.

### 2. `-Dp2w.lineRule=auto` — REFUTED ON THE LIBREOFFICE LEG

The designed transform (`before' = before + line/20 - 1.15*size`, `line=240`, `auto`) does change
the document (67121 bytes). Rendered with `soffice` and compared again:

    block                 source y   LO@auto   delta
    MERIDIAN LIVE           70.4      68.0      -2.4
    WAREHOUSE SUMMIT       114.8     109.9      -4.9
    ATTENDEE               194.7     181.3     -13.4
    TICKET NO.             218.7     205.4     -13.3
    SEAT / ZONE            218.7     219.6      +0.9

**LO goes from ≤1.6 pt to 13.4 pt.** LibreOffice is the secondary gate and a document that gets
worse there is not landable, so no Google call was spent on the arm.

## What this settles

For this document the two constructs are exact complements: `exact` is right for LibreOffice and
wrong for Google, `auto` is right for Google and wrong for LibreOffice. There is no single
`w:line`/`w:lineRule` pair that serves both, which is why three line-box arms and these two have
all failed on the same row. The remaining route is not a line construct at all: the flow has to
stop being 22 hairline paragraphs — either the text is anchored like the frame already is, or the
pitch is paid in `w:before` alone with `w:line` inside Google's 0.069 em floor at every size on the
page. Neither was attempted here; this run spent its attempts proving the two cheap arms dead.

## Pipeline fix landed alongside (Stage D)

`selfcheck.py` probes every tool with `--help` on every run. `variant-convert.py` took `argv[1]` as
its OUT directory and handed it to `ConvertAll` with `cwd=tools/engine-verify`, so
`variant-convert.py --help` converted **all 244 documents into a directory literally named
`tools/engine-verify/--help`** and exited 0 — selfcheck counted it as healthy, a run committed the
488 junk files (`bc0431fde`), and every later selfcheck re-dirtied the tree with them. Fixed: a
dash-prefixed token is answered as help and writes nothing. Verified: `variant-convert.py --help`
now prints a usage line, exits 0, and leaves the tree clean.

## This is a CLASS, not one document — rows 1 and 2 are the same mechanism

Row 2 `401_trifold_brochure` (Google 35/42, LO 41/42, 0 prior attempts) was diagnosed with the
same method and behaves identically:

    LO block deltas vs source:  -0.4  -0.3  -0.8  -0.4  -0.4  -0.4  -0.3  -0.3   (all <= 0.8 pt)
    Google: med_dy 74.9   worst_dy 99.4   n_out 19 of 19   budget 2

and the construct is the same one:

    document              top-level p   all lineRule=exact   tiny w:line (<20 tw)
    364_event_ticket          22              22                  21
    401_trifold_brochure      31              31                  25

So the row that "no run would ever fix" because "nothing else in this list reaches it" is in fact
reached by every document in this class: **LibreOffice is correct and Google accumulates**, because
Google does not implement `lineRule="exact"` and a flow built from hairline paragraphs advances long
once per paragraph. Fixing the construct fixes both rows and the rest of the class.

## The fourth lever checked and spent

`p2w.pagepos` (`PAGE_POSITION_ON_ANCHOR`, `DocxWriter.java:580`) is the only property that could turn
flow text into page-anchored text. It is **already on at HEAD**: `-Dp2w.pagepos=0` reproduces HEAD
byte-for-byte on both documents (verified, both `True`), so there is no "anchor the text" arm left to
flip — the engine anchors what it chooses to anchor and leaves this text in flow. The remaining route
is therefore an engine change in *what gets anchored*, not a property.

## Third arm recorded

`lineRule=auto` with the em swept — 1.15 → −13.4 pt, 1.18 → −14.9 pt, 1.20 → −15.8 pt at ATTENDEE.
Monotone away from zero, so the LO residual is not an `autoEm` calibration error and no em rescues
`auto` for LibreOffice on this class.

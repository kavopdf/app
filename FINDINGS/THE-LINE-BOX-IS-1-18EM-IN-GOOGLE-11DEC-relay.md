# Google charges `w:before` + 1.18 em per flow line. The hairline is not a line box.

**11 Dec 2026, relay run. Measured, not argued. Three documents, before and after, through Drive.**

## What the corpus looks like on the engine in the tree

The Google store had been describing an engine the tree does not contain since the engine moved on
11 Dec 09:25 (`a461ea39e`). This run re-measured all of it:

    gverify.py --report   244 verified | 13 pass every check | 205 fail at least one | 26 refused
                          on engine 318146e030145fdf: google 244 of 244, libreoffice 244 of 244
    gverify.py --matrix   LibreOffice 64 of 218 clean, Google 13 of 218 clean, both halves on 318146e030145fdf

Before this run: `1 of 244` Google results carried the engine in the tree. Every run since the
engine moved was fixing documents against a table that described different code.

## The measurement that names the defect

`370_offer_letter` is one source page. Google renders it at two. Comparing the two renders line by
line (`PyMuPDF`, distinct word bottoms on page 1):

| gap | source | Google |
|---|---:|---:|
| 1 | 13.8 pt | 23.9 pt |
| 2 | 26.8 | 36.3 |
| 3 | 15.0 | 25.3 |
| 4 | 26.9 | 38.4 |

Every gap is about **+10.5 pt**, on every line, and the page's last ink moves from 602.3 pt to
838.9 pt — the sheet is 842 pt, so four words spill onto page 2.

The engine writes a flow line as `w:before = pitch` plus a hairline `w:line="13" w:lineRule="exact"`
(0.65 pt, under Google's 0.069 em floor). LibreOffice honours `lineRule="exact"`, so for LO the
pitch is `before + 0.65`. Google does not implement exact: it lays its own line box and charges
`w:before` on top. Measured here, that box is **1.18 em** — 12.4 pt at `sz=21` — against the 0.72 pt
the engine's model charges. **11.7 pt per line, on every line, is the page-count class.**

`DocxWriter.java` already says this in the comment above `spacing()` ("Google Docs does not
implement `lineRule=\"exact\"` ... laid by Google at 1.18 em"), and the engine already carries the
construct that answers it: `w:line="240" w:lineRule="auto"` with
`before' = before + line/20 - AUTO_LINE_EM*size`, selected by `-Dp2w.lineRule=auto`.

## Before and after, on three of the 26 refusals

The three documents' `document.xml` were rewritten by hand: every `lineRule="exact"` paragraph got
`w:line="240" w:lineRule="auto"` and `before' = before + 0.069*size - 1.18*size` (floored at zero),
which keeps the height the engine believed it had written and makes it the height Google charges.
Nothing else changed. Then uploaded, converted and exported through Drive.

| document | source pages | Google before | Google after | words after |
|---|---:|---:|---:|---|
| `370_offer_letter` | 1 | 2 (155 + 4) | **1** | 159 of 159 |
| `344_customs_declaration` | 1 | 2 (178 + 11) | **1** | 189 of 189 |
| `360_restaurant_menu` | 1 | 2 (101 + 32) | **1** | 133 of 133 |

Line gaps in the after render track the source: `370` 15.6 / 26.3 / 15.2 against 13.8 / 26.8 / 15.0.
Last ink: `370` 621.5 against 602.3; `344` 780.9 against 753.3; `360` 758.5 against 787.5.

## Why it is not landed in this run

Two things stand between this measurement and a commit, and both are real:

1. **The google-safe gate refuses the construct corpus-wide.** A tree converted with
   `P2W_PROPS="-Dp2w.lineRule=auto"` is refused by `regress.py --check`:
   `041122-Account_Opening_Form: w:before-any 1274 now, the mark has 1273`,
   `w:before-after-pagebreak 8 now, the mark has 5`, `w:before-first-para 1 now, the mark has 0`.
   The detector is reading a changed `w:before` distribution as a new construct. Either the mark is
   re-measured on this construct with its evidence, or the construct is scoped to the pages that
   overrun — that is the next run's first job, and it is a decision on evidence, not a bypass.
2. **The flag is invisible to the engine fingerprint.** `engine_fingerprint("docx")` hashes the
   `.java` sources, not the `-D` flags, so a corpus converted with `lineRule=auto` stamps its rows
   `318146e030145fdf` — the same id as the default build. Any measurement taken that way would say
   "this engine" and describe another one. That is the exact class of lie this pipeline keeps
   paying for, so this run measured the probe **outside** the store (page counts read off the
   exported PDFs) and left the store on the default build.

## What the next run should do, in order

1. Make the flag part of the fingerprint, or write the construct into the tree, so a corpus built
   with it cannot stamp itself as the default engine.
2. Re-mark the google-safe construct for `w:line="240" lineRule="auto"` with the three before/after
   page counts above as its evidence.
3. Convert the corpus, re-measure all 244 through Google (the batch route does the whole corpus in
   about ten minutes), and read the refusal count. If the 26 fall and no clean document becomes
   refused, that is the Stage A fix.

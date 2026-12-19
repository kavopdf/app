# The blank last page is a spacer — and the two overflowed segments are the real debt

19 Dec 2026, relay fixer run (05:19 claim). Row: `page-count:041122-Account_Opening_Form` (STAGE A,
Google refused 3, LibreOffice refused 0). Attempts 195–197 on the class.

Four measurements, all on the bytes this tree ships (`gverify.py --report`: 244 of 244 current on
engine `4c4ab5349244b4f2`), all Google numbers from Google's own export of the document.

## 1. What the 12 pages are made of

`041122` is authored as **nine page segments** by eight explicit `w:br w:type="page"` breaks. Google's
12 pages decompose as **9 segments + 2 overflowed segments + 1 blank page**:

| segment | Google pages | Google ink | LibreOffice ink | over one 842 pt page? |
|:--|:--|--:|--:|:--|
| S1–S6 | p1–p6 | 639 / 648 / 382 / 638 / 259 / 213 | 816 / 824 / 814 / 825 / 825 / 745 | no |
| S7 (Annexure-1, FORM NO.60) | p7, p8 | **1,154.7** | 835.8 | **+313 pt** |
| S8 (Instruction:) | p9, p10 | **848.8** | 786.4 | **+7 pt** |
| S9 (Details of Related Person) | p11 | 828.6 | 780.6 | no |
| — | p12 | 0 | — | **blank** |

LibreOffice carries the same file in 9 pages at 7,250.8 pt of ink; Google spends 4,477.5 pt of the
10,104 pt of page it emits on empty paper. The refusal is not one number: it is one blank page and two
segments that do not fit.

## 2. `w:cantSplit` is inert in Google — measured, and it refutes the recorded arm

All 88 table rows carry `w:cantSplit` and `w:trHeight hRule="atLeast"`. The structural reading (rows 44
and 78 refuse to split, so they invent the p7→p8 and p9→p10 breaks) is **wrong**:

* strip `w:cantSplit` from all 88 rows of the shipped docx (pure XML, no engine build);
* LibreOffice **9 pages** (unchanged);
* Google **12 pages** (unchanged), and the export's **text is identical page by page** on all 12 pages.

So the two invented breaks are not cantSplit's doing. This also refutes the recorded arm at
`ATTEMPTS.json 00_page_count` reason 171, which read "cantSplit OFF → Google 11/12/11, LO 8/8/10": on
today's bytes it is 12/… and LO stays 9. Whatever that arm measured, it was not this construct on these
bytes.

## 3. The blank page IS a spacer, and it costs one page on both forms

Both Account Opening Forms end `… p(drawings) / p(empty spacer, w:before=1819, w:line=781) / tbl / p(drawings)`.
Google's p11 finishes with **11.00 pt of page left** and emits p12 with no ink at all.

Shave that spacer's `w:before` by 120 twips (6 pt):

| document | Google before | Google after | LibreOffice before | after |
|:--|--:|--:|--:|--:|
| 041122-Account_Opening_Form | 12 | **11** | 9 | 9 |
| Account_Opening_Form_Fillable_filled | 12 | **11** | 9 | 9 |

p11's ink moves 789.6 → 783.6, exactly the 6 pt, and no other page moves. This is the first arm on this
row that lowers the Google page count without buying a page anywhere else, and it reproduces on both
forms from the same construct.

**It is not landed.** A writer rule that shaves every document's trailing spacer changes the bytes of
most of the 244, and `grestamp.py --stamp` would then carry no verdict: the whole Google store goes
stale (`OWNERSHIP.md` §4b) in a run that cannot re-measure 244 documents in Google. The rule to write,
next run, with the corpus in hand: *a spacer may not push the paragraph after it off the page — if the
space left on the page is less than one line box, the spacer gives up the shortfall.* Then
`corpus-changed.py --record`, `grestamp.py --stamp`, and the full-corpus regression.

**The dose curve is measured, and it decides how the rule may be written.** The same spacer at −40
twips (2 pt) leaves Google at **12 pages** with p12 still empty (p11 ink 789.6 → 787.6); at −120 twips
(6 pt) it is 11. So the shortfall is between 2 and 6 pt, and any rule that pays it must give up more
than 4.5 pt — above `18_displacement`'s tolerance `clamp(0.35*size, 1.5, 4.5)`. The rule therefore has
to be judged on the other 41 checks as well as the page count, on the full corpus, before it lands.

## 4. `Prakashan` is not a page-count defect at all — Google loses 60 % of its text

The third refusal (11 pages, source 10) is a different failure. Same instrument, same run:

| | source PDF | our .docx | Google's export of our .docx |
|:--|--:|--:|--:|
| characters | 23,231 | 29,331 | **11,693** |
| vector drawings | 1,280 | — | 137 |
| image placements | 300 | 33 media parts | 480 |

Google's import of this document **drops 17,638 of the 29,331 characters in the .docx** — 60 % of the
text — and replaces 1,280 vector drawings with 480 images. The page count is a symptom. Nothing in
`ATTEMPTS.json` has ever measured the text volume of this document's Google export, so every previous
arm aimed at its page count was aimed at a number that is downstream of a content loss.

Not established: *which* construct loses the text (candidate: text clipped inside a cell or a frame
Google re-lays, since 4.4 MB of the docx is embedded media). The next run should export the same file
with the media parts removed and compare the surviving character count — that separates "the text is
inside the images" from "Google clips text that our geometry puts outside its box".

## What this leaves for the next run, in order

1. Land the trailing-spacer rule (§3), full corpus, both renderers: −1 page on both forms, no refusal
   cleared but two documents move from 3 pages over to 2.
2. S7 needs **313 pt** and S8 needs **7 pt**. S8 is one line box — the same class of fix as §3 and worth
   trying first because it is cheap and independent.
3. Stop treating `Prakashan` as a page-count row until §4's text loss is explained.

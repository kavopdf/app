# THE FIVE LIVE GOOGLE REFUSALS ON 562b4558 - census, one measured dose, and two refutations

17 Dec 2026, fixer slot 23:00 IST. Engine in the tree `562b4558250de5d3`. Every number below was
produced by a tool on this pod this run; the command that produced it is beside it.

## 0. First: the corpus was not built, and the report said 2 refusals where the truth is 5

    python3 tools/p2w-bench/gverify.py --report      (cold pod, before the build)
      190 verified | 10 pass every check offered | 178 fail at least one | 2 refused (page count)
      current against the engine in the tree: google 190 of 190, libreoffice 199 of 244
      NOT BUILT HERE: 50 of 244 verdict(s) carry a word/document.xml hash whose .docx is not on this pod

    python3 tools/p2w-bench/corpus-convert.py --ensure      -> 244 converted in 0.6 min (2 workers)
    python3 tools/p2w-bench/gverify.py --report      (after the build)
      244 verified | 13 pass every check offered | 226 fail at least one | 5 refused (page count)
      current against the engine in the tree: google 244 of 244, libreoffice 244 of 244

**The stage decision is made on the second number, not the first.** A run that reads `--report` on a
cold pod plans against 2 refusals; the corpus has 5. `classpick.py` already printed 5 on the same
cold pod because it counts the store and not the current rows - so the two tools disagreed about the
same thing and only one of them was describing the corpus. This is not a bug to patch: `--report`
says `NOT BUILT HERE` and names `corpus-convert.py --ensure`. It is a step a run must take before it
believes either number.

**Live numbers for this run, both gates:**

    google 5 refused of 244 | libreoffice 0 refused of 244 | 244 of 244 current on the tree engine

## 1. The five, and what is on their extra pages - re-measured on THIS engine

`PAGE-COUNT-REFUSALS.json` was a census on engine `19282927258e6ed6`, four engines back. It was
re-rendered this run through Drive (upload -> create Doc -> export PDF -> per-page text/drawing/image
count). Page counts are unchanged; the census is now attributable.

| document | Google pages | source pages | extra pages, and their content |
|---|---:|---:|---|
| 041122-Account_Opening_Form | 12 | 9 | p10 774 ch/5 dr, p11 505 ch/142 dr/665 img, p12 0 ch/1 dr/15 img |
| Account_Opening_Form_Fillable_filled | 12 | 9 | identical census to the row above, page for page |
| Prakashan_Print_Fidelity_Handbook | 12 | 10 | p11 1086 ch/27 dr/19 img, p12 0 ch/1 dr/22 img |
| eq-matrix-05 | 2 | 1 | p2 140 ch/49 w/17 img |
| itr-computation-with-slab-table | 2 | 1 | p2 148 ch/24 w/7 dr - two table rows |

**Character accounting says four of the five are REFLOW, not extra content.**

    041122        source 48828 ch over  9 pages   render 45685 ch over 12   -3143 ch,  +3 pages
    Account_Fillable source 48927 ch over 9       render 45802 ch over 12   -3125 ch,  +3 pages
    Prakashan     source 23221 ch over 10         render 11644 ch over 12  -11577 ch,  +2 pages
    eq-matrix-05  source   628 ch over  1         render   536 ch over  2    -92 ch,   +1 page
    itr           source  2040 ch over  1         render  2109 ch over  2    +69 ch,   +1 page

Four of the five carry FEWER characters on MORE pages, so they did not gain content: Google laid the
same flow taller. On 041122 the engine's own Google model already says so: `AUTOPAGE exact=16742
google=22667 extra=5925 budget=16836` - Google is modelled 5831 tw (291 pt) taller than the sheet on
page 1, and on pages 2, 4, 5, 7 and 8 as well.

**Prakashan is the exception and it is a different defect: it LOSES half its text.** 11644 characters
where the source has 23221, over two MORE pages. Page 1 renders 832 ch against the source's 1854,
page 2 194 against 4232. That is `04_chars_missing` on a document that cannot be scored at all today,
and it must not be read as a reflow. Fixing its page count alone would leave half a handbook gone.

## 2. One measured dose: itr-computation-with-slab-table clears at 600 tw, not at 400

The repo has never carried a dose number for any of these. Measured this run by rewriting the
emitted `word/document.xml` (largest top-level `w:before` first, allowing a gap to reach zero),
publishing the bytes as a release asset, and rendering each in Google:

| dose shaved | Google pages | last-page ink |
|---:|---:|---:|
| 0 (tree) | 2 | 35.6 pt |
| 200 tw | 2 | 35.6 pt |
| 400 tw | 2 | 35.6 pt |
| **600 tw** | **1** | **838.1 of 842 pt** |

Three things follow, and the third is the one that matters:

1. The dose is **between 400 and 600 tw (20-30 pt)** - not 183. `overTw` is 183 on that page, so
   paying the page's own overrun is not enough; Google needs about 3x the writer's own deficit.
2. `GOOGLE_UNDERCOUNT_TW` (1531) over-states this page: the arm's `wantTw` would be 1468 and the page
   clears at 600. A rule that insists on the 1531 boundary refuses a page that can be cleared.
3. **The dose is not reachable the way the arms reach.** The largest top-level gap on that page is
   292 tw and the engine's `shaveGapThatCanPay` refuses a partial payment, so no single gap holds
   600. Clearing it means zeroing the two largest gaps and part of a third - 30 pt of white space
   taken out of a one-page tax computation. That is a visible layout change, not a shave.

**Why it is still not landed.** At 838.1 of 842 pt the page has 3.9 pt of headroom. It is one page
by 3.9 pt on this render, with 30 pt of the document's white space spent to buy it. A document that
becomes scorable and lands 3.9 pt from spilling again is a coin toss the next font change flips, and
I could not measure the LibreOffice leg for it inside this run. Recorded as a measured dose, not as
a fix.

## 3. REFUTED: "the carrier line is what Google inflates"

**Hypothesis.** The engine positions text absolutely with a paragraph per fragment, `w:before` for the
y and `w:line="1"`/`"13"` `w:lineRule="exact"` (0.05-0.65 pt) so the line itself adds no height.
LibreOffice honours that to the twip. If Google clamps an exact line height to the run's natural
height, every fragment gains ~12 pt and the page inflates.

**Evidence for it, on eq-matrix-05.** 55 top-level fragments; the engine's sum is 274.65 pt while
Google's page 1 carries 641 pt of flow after a 72 pt top margin. Consecutive paragraph deltas in the
Google render against the docx's own `w:before`:

    paragraph          docx model    Google render    gain
    "Matrices..."        0.7 pt         83.4 pt         +16.5
    "A general 2x2..."  35.0 pt        134.2 pt         +12.0
    "[ ]"               49.9 pt        161.2 pt         +14.4
    "a"                 58.5 pt        184.1 pt          +9.4

**Refuted, by the corpus.** If the construct were the cause, a document with a larger top-level
carrier deficit would be more likely to be refused. It is not:

    carrier deficit, top-level exact lines below their natural height (1.17 em model)
      416_many_tiny_pages              1199 lines   12385.9 pt   status ok (exempt)
      317_rti_response                   26 lines     283.4 pt   status ok
      script-mixed-indian-07             21 lines     277.8 pt   status ok
      602_bookmarked_annual_report       27 lines     266.7 pt   status ok
      eq-inline-01                       23 lines     262.1 pt   status ok
      eq-matrix-05                       23 lines     253.0 pt   status page_count_refused
      academic-paper-ieee-2col-abstract  26 lines     248.7 pt   status ok

Five documents with the same construct and an equal or larger deficit are not refused. The
construct is common to 228 of 244 documents and the corpus median deficit is 2 pt. **It is not the
discriminator and nothing was built on it.**

**And the cheap repair is refuted too.** Adding `<w:sz w:val="2"/>` to the paragraph mark of every
degenerate exact-line paragraph - the obvious way to make Google's line box 1 pt - was built in two
variants and rendered through Drive:

    eq-matrix-05, top-level paragraphs patched (55):  2 pages  (chars move: 323 / 249)
    eq-matrix-05, every paragraph patched (147):      2 pages  (chars move: 323 / 252)
    eq-matrix-05, tree:                               2 pages  (chars 396 / 140)

The page count does not move and the character split does, so the paragraph mark is not what sets
the line box: the RUN's size is, and the run is real readable text. Shrinking it would make the
document unreadable, so that route is closed rather than untried.

## 4. The one number that is new and cheap to use: the overrun scope is 3 pages in 240

    python3 tools/p2w-bench/overrun-census.py --from /scratch/work/overrun-census.log

    240 document(s) with a FLOW record of 244 in the corpus
    documents with at least one over-budget page: 3
      041122-Account_Opening_Form            page 7 overTw=1   (flow 16842 of 16841)
      Account_Opening_Form_Fillable_filled   page 7 overTw=1   (flow 16842 of 16841)
      itr-computation-with-slab-table        page 1 overTw=183 (flow 17019 of 16836)
    largest overTw anywhere in the corpus: 183

**Any rule scoped on `overTw > 0` reaches three pages in the whole corpus, and two of the three are
pages Google already refuses.** That is the cheapest scope a page-count arm has ever had here, and
it is why `overrun-census.py` is in the tree: producing this table used to cost 16 minutes of a
hand-written shell loop and produced a text file no other tool could read.

**What it does not say.** `overTw` is the writer's own arithmetic. 4 of the 5 refusals have
`overTw <= 0` on every page - the writer believes those pages fit and Google does not. So this
scope is safe and it is not sufficient: the writer's sum and Google's layout are two different
numbers and the four remaining refusals live in the gap between them.

## 5. What the next run should not re-derive

* The corpus must be built before either refusal count is believed (`corpus-convert.py --ensure`).
* itr clears at 600 tw, costs 30 pt of white space, and lands 3.9 pt from the edge.
* The carrier-line hypothesis is refuted corpus-wide - five non-refused documents carry a larger
  deficit. Do not rebuild it.
* Patching the paragraph mark's font size does not move Google's line box. The run's size does.
* eq-matrix-05's flow is 274.65 pt by the writer's model and 641 pt in Google, and its content is
  absolute-positioned text fragments that Google cannot overlap. That one is a construct problem,
  not a shave problem.

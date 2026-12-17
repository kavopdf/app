# 17 Dec — the Google leg can be measured on all 244 in one run, and the auto arm is 7 → 6 with a regression

Fixer slot 16:01 IST, 17 Dec 2026. Stage A (`00_page_count`). Attempt **125**.

## What the live tools said at claim time, copied

    python3 tools/p2w-bench/gverify.py --report | head -4
      244 verified | 13 pass every check offered | 224 fail at least one | 7 refused (page count)
      current against the engine in the tree (cc26032089ec6e51): google 244 of 244, libreoffice 244 of 244
      refused (page count), both gates: google 7 of 244, libreoffice 0 of 244

    python3 tools/p2w-bench/pending.py | head -2
      PENDING (151) - this is the work.

    python3 tools/p2w-bench/classpick.py | head -1
      suggest : 00_page_count

So STAGE A: **Google 7 refused, LibreOffice 0.**

## 1. THE INSTRUMENT GAP IS CLOSED: `tools/p2w-bench/gcheck.py`

Every page-count arm since 13 Dec has been refused on the same sentence:

> the google leg needs 244 Drive exports (a platform `upload` call per file — 244 tool calls this run
> cannot make)                                  (17 Dec 06:53, attempt 105, in the brief's own words)

**That is not true of this sandbox, and it has not been since `gpage.py` measured all 244 page counts
on 16 Dec.** `gverify.py`'s docstring says "a plain script cannot make them", which was true of the
tool it was written for; the same Drive operations are importable and awaitable. `gpage.py` uses them
but counts PAGES only — so the leg that decides a document, the 42 checks on the exported PDF, still
had no full-corpus driver.

`gcheck.py` is that driver. One program, **four Drive calls a document** (upload-from-URL → copy to a
Google Doc → export PDF → delete both), and the PDF goes into `gverify.collect()`, which is the same
entry point `--collect` uses, so it writes the same record `--report` reads.

    gh release create <tag> && gh release upload <tag> /scratch/work/p2w/out/*.docx
    python3 tools/p2w-bench/gcheck.py --tag <tag> --suffix <label> --stems-from <chunk> --jobs 4

Measured this run: 22 documents measured through it, each in 4–8 s at `--jobs 4`, and its verdicts
agree with the store's HEAD verdicts on every document re-measured at HEAD (7 refused, unchanged).

**It also parses the asset before it uploads it**, which `gpage.py` has done since 14 Dec and this
run needed on its second arm: a lost escape in a `w:spacing` string emitted `w:before=163"` and Drive
answered **"Failed to finalize Drive file"** — a message about the transport for a defect in the
document. Two documents were read as an outage before the parse check named the column. That check is
in `gcheck.py` and it should be in anything else that uploads an arm.

## 2. The auto arm, built and measured on all four of its forms

`DocxWriter.java:254` and `:278` were written and left **off** (the 15 Dec scope, never defaulted),
and the brief named the gated `footPart` expression as the candidate. Built in this order, each one
converted with `corpus-convert.py --force` (the toolchain, not a direct `java` call) and measured in
Google:

| # | change | Google |
|--:|:--|:--|
| A | `lineRule` default `exact` → `auto`, `autoScope` default → `single` | 7 → 5 refusals, **and 6 documents gain one `w:before-any`** (`regress.py --check` REFUSED on the mark) |
| B | A + `footPart` `xmlBottomTw` gated on `autoFlowLines()` | the six marks go, corpus total 22488 → 22473; **one row left: `bank-statement-horizontal-rules-only` 57 vs 56**, and it is **newly REFUSED, 2 pages for 1** |
| C | B + `footPart`'s 4 %-of-sheet `before` gate replaced by the measured flow bottom when `autoFlowLines()` | same six cleared, bank-statement **still 2 pages** (58 words over); footer part moved, page not saved |
| D | B + a floored paragraph returns the exact construct instead of `w:before="0" w:line="<pitch>"` | **worse**: bank-statement 172 words over, and `eq-matrix-05` back to 2 pages |

The two clears are real and were re-measured on the toolchain build: **`eq-matrix-05` 2 → 1** and
**`script-devanagari-heavy-08` 2 → 1**, both scored by the 42 checks afterwards (deva 40/47).

**And the cost is one document refused that was not refused before.** So the arm is `7 → 6` with a
regression, which is not a fix, and the engine is reverted.

### Why C and D fail, in the code

* C moves the foot line into `footer1.xml` correctly — the zip carries `word/footer1.xml` after the
  change and not before — and the page still overflows. The overflow is not the foot line; it is 58
  words of body above it.
* D is the **floored-fragment** case the 15 Dec finding already closed: there is no third value.
  Under `exact` a `w:line="9"` fragment is laid by Google at its own full line box (12.98 pt at 11 pt
  measured on 15 Dec), and under `auto` the floor writes the pitch into `w:line` — **both change the
  advance, in opposite directions**, which is why D cost two documents.
* `bank-statement-horizontal-rules-only` is a sheet of horizontal rules whose body paragraphs are all
  floored fragments. It is the one document in the corpus where the auto construct's licence —
  "it leaves the advance unchanged" — has no solution anywhere on the page.

**The next arm on this class must not be a `w:spacing` construct.** What is left is what the 16 Dec
finding named: `330_cad_drawing_sheet` (landscape, 113 page-anchored pictures to 585.8 pt of 595.3)
and `itr-computation-with-slab-table` (3 pt of room in the model, 35 pt over in Google) are the
empty-surplus-sheet / table-band arms, and the three multi-sheet forms are a genuine reflow
(`041122` page 12 carries 0 words and 15 images; page 11 ends at 791.6 of 841.9).

## 3. A refusal can leave the count without being cleared — measured this run, by accident

After the revert, `gverify.py --report` printed **5 refused of 242** where the truth was **7 of 244**.
Nothing had been fixed. Two documents (`330_cad_drawing_sheet`, `itr-computation-with-slab-table`)
dropped out of the denominator because their record was no longer "current":

> 2 record(s) in the store are on an older engine and are queued for re-measure

Their `word/document.xml` does not reproduce byte-identically across two builds of the SAME engine —
the 17 Dec 06:53 run listed 11 such documents (`hand-note-*`, `scan-*`, `300_prescription_rx`,
`330_cad_drawing_sheet`, `price-list-right-aligned-amounts`). So **every corpus rebuild silently
retires their verdict**, and a count read off the store falls with no document fixed.

Both were re-measured through `gcheck.py` at HEAD and are back in the count: **7 refused of 244**.
The defect is real and is the next run's to fix — a "current" test keyed on a byte-identical rebuild
is not available for a document whose build is not deterministic, and the headline should say how
many documents have no current verdict rather than shrinking the denominator.

## Reproduce

    git clone https://github.com/kavopdf/app && cd app && bash tools/install-gate.sh
    # the four arms, each: edit, then
    python3 tools/p2w-bench/corpus-convert.py --force -j 6
    gh release upload p2w-auto-single-17dec-fixer /scratch/work/p2w/out/*.docx --clobber
    python3 tools/p2w-bench/gcheck.py --tag p2w-auto-single-17dec-fixer --suffix <new> \
        --stems 041122-Account_Opening_Form,bank-statement-horizontal-rules-only,eq-matrix-05 \
        --jobs 3
    python3 tools/p2w-bench/regress.py --check

The release `p2w-auto-single-17dec-fixer` holds the arm's 244 `.docx` and is left in place as the
record; nothing is deleted.

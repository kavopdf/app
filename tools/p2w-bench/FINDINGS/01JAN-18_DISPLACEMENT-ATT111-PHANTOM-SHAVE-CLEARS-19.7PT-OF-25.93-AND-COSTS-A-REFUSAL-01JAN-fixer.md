# 18_displacement, attempt 111 — the page-fit SHAVE is paid out of a phantom excess

1 Jan 2027 · fixer run (slot 06:13 IST) · engine `d1526e5dbaae214b` built, measured, **reverted**

## 1. The lead this run started from

`334_patent_document` fails `18_displacement` on ONE run: `Dated this 18th day of March 2024…`
at dy **-25.93 pt** (tolerance 2.45 pt, `worst_over_tolerance` 10.58, `n_out` 2 against a budget
of 2, so clause 3 alone fails it). Attempt 101 diagnosed it and nothing was built.

This run instrumented the writer (`-Dp2w.dbgGap`, added, used, removed — nothing committed) and
found the arithmetic, in the engine's own numbers:

    flowFromBox  pitch=282.71  lastLinePt=0.5865  linePt=0.483  extra=282.21  -> beforeTw 5644
    fitPage      squeeze 0.97146 -> beforeTw 5483
    spacing()    auto construct: before 5332, w:line 240 auto
    SHAVE        over=394 left=0 writtenTw=16436  -> before 5332 -> 4938   <- the last 19.7 pt

The source PDF draws the two lines 282.72 pt apart. The un-squeezed, un-shaved pitch 5493 tw =
274.65 pt plus the reader's own box 8.5 pt is 283.15 pt — the page's own pitch. So the writer had
the gap right and the page-fit machinery took 35.3 pt off it.

## 2. What was built and measured

`DocxWriter.autoLineOverTw(CharSequence pageXml)` — the over-read of `spacingTw()`.

`spacingTw()` reads `w:line` as twips whatever `w:lineRule` says. A paragraph the auto construct
writes `w:line="240" w:lineRule="auto"` is charged 240 twips and the reader lays the FACE's own
box instead (DejaVuSans 1.215 em, DejaVuSerif 1.2002, Arial/Times New Roman 1.1499, Courier New
1.1328) at the `w:sz` it was given: 240 charged against 170 laid on a 7 pt DejaVuSans paragraph.
It is a phantom — the auto construct exists precisely so the reader's advance equals the page's
pitch.

The shave block (`DocxWriter` ~4193) now subtracts that over-read from `over` before `shaveToFit`.
**Nothing else changed** — the squeeze ladder, `fitPage`, the auto box and every spacing site are
untouched. That is what separates this from attempt 107, which corrected the same over-read at the
rewrite pass's `autoTw` and took 5 page-count refusals.

Engine `d1526e5dbaae214b`, 244/244 converted, **15 of 244 `word/document.xml` moved**, all 15
rendered in Google (release `p2w-att111-shaveoverread-1jan`, suffix `att111shave`) and 6 in
LibreOffice.

## 3. Result — Google 46 -> 46, refused 0 -> 1. Reverted.

| document | before | after |
|---|---|---|
| `334_patent_document` | 41/42, `18_displacement` dy **-25.93**, worst_over_tolerance 10.58 | 41/42, dy **-6.23**, worst_over_tolerance 2.54 — **still fails** |
| `041122-Account_Opening_Form` | 9 Google pages = 9 source pages, ok | **13 pages** — a NEW page-count refusal |
| `332`, `353`, `382`, `394`, `403` | 18_displacement failing | 18_displacement still failing |

`SHAVE over=394 left=0 writtenTw=16436` became `SHAVE over=0 left=0 overRead=1621 writtenTw=16830`
and the last `w:before` went 4938 -> 5332.

## 4. What this proves

1. **The shave is real and it is phantom on 20 of the 29 documents that shave.** Sub-agent census
   over all 244 (`-Dp2w.debugBudget=1 -Dp2w.debugFlow=1` on every PDF): 29 documents print a
   `SHAVE` line, 131,102 twips paid in total, median 484 tw, max 58,181 tw
   (`041122-Account_Opening_Form`). 5 of the 29 are in the 46 solo-`18_displacement` set. 20 of 29
   have over-read >= the shaved amount on the first shaving page; 17 on every page.
2. **Removing it does not clear a document.** The residue on 334 is the SQUEEZE (`f=0.97146`,
   5644 -> 5483), not the shave, and the squeeze is attempt 107's refuted lever. So the shave
   correction cannot be landed alone and cannot be landed as a gain.
3. **It costs a refusal.** `041122-Account_Opening_Form` shaves 10,675 tw on its first page with
   5.31 pt of room left below its lowest source baseline; removing the shave puts it at 13 Google
   pages against a 9-page source. 18 of the 29 shaving documents have <= 30 pt of room left.
4. A sub-agent also measured the pairing of `18_displacement` as a possible false positive:
   **0 of the 46** would pass if runs were paired on text AND x, or if ambiguous short/repeated
   tokens were dropped from scoring (control 46/46, `xtol` 46/46, `drop` 46/46, `xtol+drop` 46/46;
   total n_out 3739 -> 2260). The check is charging a real geometric error.

## 5. State after the revert

`DocxWriter` and the 7 `gverify` + 6 `gverify-lo` records restored from git, engine
`0bb317f05f7da4c8` rebuilt, 244/244 reconverted. `gverify.py --report`: 244 verified, **46 clean
on Google**, 80 clean on LibreOffice, **0 refused on both**. `regress.py --check`: PASS.

Attempt recorded in `ATTEMPTS.json` under `18_displacement`, outcome `reverted`.

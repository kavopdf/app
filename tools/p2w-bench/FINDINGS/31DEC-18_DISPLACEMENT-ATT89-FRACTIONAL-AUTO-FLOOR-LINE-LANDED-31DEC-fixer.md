# 18_displacement, attempt 89 (31 Dec 2026): the fractional auto-floor line — LANDED

`53_single_space_body_15_headings` 41/42 -> **42/42 in Google and 42/42 in LibreOffice**.
Google clean **42 -> 43 of 244**, LibreOffice **76 -> 77**, refused 0/0 both.
Engine `6ba4baa7553355bf`, commit `d3d5ece23`.

## 0. Where the run started

Stage C: `gverify.py --report` google 0 refused / libreoffice 0 refused, `snapshot.py` CLEAR
(68 frozen, 0 still open), gate open, class `18_displacement` (49 solo documents).
`.txt` 243 of 244, its own goal met.

## 1. The defect

`spacing()`'s AUTO **floor** branch (`b = beforeTw + lineTw - boxTw < 0`) writes the pitch
itself as `w:line` with `lineRule="auto"`, on the assumption that a reader advances
`w:line/20` points — i.e. that one line is 1.2 em of the type.

Google Docs does not: it advances `(w:line/240) x r_face x size`, where `r_face` is the face's
own line box. Measured on a real Google render (release `p2w-probe-line200-31dec`, suffix
`l200auto31dec`, a 56-paragraph probe plus the real document):

| written | Google advance at 10 pt | in em |
|---|---:|---:|
| `w:line=240 auto`, Arial | 11.4995 pt | 1.1499 |
| `w:line=240 auto`, Times New Roman | 11.4995 pt | 1.1499 |
| `w:line=200 auto`, both faces | 9.5825 pt | 0.95825 |

exactly `(w:line/240) x 1.1499 x size`, linear in size (19.165 pt at 20 pt; `w:216` gives
10.349 pt). So a floored paragraph advances **0.958 x the pitch** the page drew and the error
accumulates one line after another.

On `53_single_space_body_15_headings`: nine TNR 10 pt paragraphs at `w:before=0 w:line=200`
(the source pitch is 9.98 pt); Google lays 9.5825, **-0.3975 pt a line**, and that ramp is its
whole 18_displacement — worst 4.83 pt against a 3.5 pt tolerance, n_out 7, budget 2, clause-3
clean (1.4x).

## 2. The construct

`lineOut = round(240 * pitchTw / (r_face * size * 20))` in the floor branch, for Arial and
Times New Roman (`r_face = 1.1499`, both also 1.15 em in LibreOffice, so the two renderers move
the same way). `53` writes `w:line=209` instead of 200: Google lays 10.01 pt, LibreOffice
10.01 pt, against a 9.98 pt source pitch — measured 42/42 in both.

## 3. Scope, set by three measurements (not by guess)

The construct is right and it is disruptive where the "pitch" is not a line height, so it was
narrowed twice, each time on a full Google render of every document the arm moved:

| arm | scope | moved | Google result |
|---|---|---:|---|
| att89 | every floor line, Arial/TNR | 49 | **8 better, 3 worse** |
| att89b | pitch/size in 0.90–1.15 em | 18 | **8 better, 2 worse** |
| att89c | + correction ≤ 20 twips | 2 | 1 better, **55 loses displacement** |
| **att89d (landed)** | **+ size ≥ 10 pt** | **1** | **1 better, 0 worse** |

The losers, and what each one taught:

* `newspaper-2col-fullwidth-headline` — a 23 pt headline written `w:line=441` is corrected to
  200: the reader's advance falls 48.6 -> 22 pt a line and the document gains `26_text_overlap`.
* `70_magazine_drop_cap_photo_caption` — was **42/42 clean**; a 9.2 pt line written 208
  corrected to 236 (+1.4 pt a line) took it off clean. Its other floor lines are a drop cap
  (pitch 0.03–0.08 em), which is a spacing device, not a line height.
* `payslip-label-left-amount-right` — gains `47_margins` at pitch 0.79 em.
* `55_sidebar_box_beside_body` — at 9.5 pt the same construct costs it displacement
  (runs out 36 -> 38, worst 10.30 -> 11.00 pt) and buys no check. That is the 10 pt floor.

## 4. The measurement that landed

1 of 244 `word/document.xml` moved (`53_single_space_body_15_headings`, docxml
`1bcbbb4b3d989d73`). Google 41/42 -> 42/42 CLEAN, LibreOffice 41/42 -> 42/42 CLEAN.
Google clean 42 -> 43 of 244, LO 76 -> 77, refused 0/0 both.

`benchmarks/gate.py --budget 250` OK (243/243 measured on the tree engine),
`regress.py --check` PASS, `txt-gate/regress-txt-gate.sh` PASS, `selfcheck.py --save` clean.

## 5. What this leaves

* The construct is one general defect fixed, not a class closed: 48 documents are still one
  check from clean, all on 18_displacement.
* **The same defect is untouched for every other face and size.** The floor line is still
  written as a raw twip pitch for DejaVuSerif (1.2002 em Google / 1.1641 LO — the two readers
  disagree, so re-scaling it moves LO the wrong way), DejaVuSans (1.215 / 1.1641), the
  Computer Modern and Noto faces, and for Arial/TNR below 10 pt where the measurement above
  says it costs a document. A face whose two readers agree is the only one this construct can
  serve, and there are 44 documents carrying a fractional auto line.
* The three superseded arms' Google records were rolled back to the committed store before the
  landing; the only new records in the store are the two for 53.

# The anchored text box is why 45 documents lose their text in Google

Run: fixer, 04 Dec 2026, slot 00:59 IST. All numbers below are measured on this pod, on the tree at
`a5b58673`, engine `e2e92d44fae74de4`, with the Google loop (upload -> copy to gdoc -> export pdf ->
`verify_google.py`). The Google export is the only renderer used for any verdict in this file; the
LibreOffice store was not consulted.

---

## 1. The result in one line

**Every scored document whose `.docx` contains a `<wps:txbx>` text box fails `04_chars_missing`, and not
one of them is clean. Replacing those text boxes with ordinary runs recovers every lost character
(1305 -> 1937 chars on `65_two_col_full_width_figure_caption`, source 1932) and clears
`04_chars_missing`, `45_char_accuracy`, `18_displacement` and `59_shape_anchor` on the same document.**

The construct is the text box, not the anchor's layering, not the row pitch, not the carrier paragraph.

## 2. The population — a clean separation, from the committed store

Read from `benchmarks/gverify/*.json` (235 scored rows) joined to the `.docx` in
`/scratch/work/p2w/out` on `<wps:txbx>` count in `word/document.xml`.

| group | scored | clean | fail `04_chars_missing` |
|:--|--:|--:|--:|
| contains at least one `<wps:txbx>` | **45** | **0 (0 %)** | **45 (100 %)** |
| contains none | 190 | 60 (32 %) | 22 (12 %) |

- 51 of the 243 `.docx` in the cache carry a text box; 1410 boxes in total.
- 13 983 `<wp:anchor>` elements across the corpus, and **every one** carries `behindDoc="1"`.
- The 22 documents without a text box that still fail `04_chars_missing` are a different, smaller defect
  and are not explained by this finding.

45 documents is 100 % of the text-box population and 25 % of every open document (176 open). The
leverage table prices `04_chars_missing` at **13.1 clean documents**; that number is only reachable
through this construct.

## 3. What is actually missing, on one document

`65_two_col_full_width_figure_caption`, source PDF 1932 chars, Google export 1305 chars — 627 lost,
113 of 331 words. The missing strings are exactly the contents of the anchored boxes:

- `Figure 1. Yield index by shade removal treatment, 2019-20 to 2023-24 (control = 100)` — the caption
- the chart's axis labels: `25 per cent`, `50 per cent`, `75 per cent`, `70 80 90 100 110 120`, `2019-20 … 2023-24`
- `The practical implication is that light thinning, repeated every third year, …` — a body paragraph
- `Journal of Plantation Science • Volume 41, Number 2 • A full width figure inside a two column page` — the foot

Each is a `<w:t>` inside `<wps:txbx><w:txbxContent>` inside a `<wp:anchor>` inside a carrier `<w:p>`.
The engine already documents this in `DocxWriter.java:412-416` and attributes it to `behindDoc`.

## 4. Four variants, measured in Google, one document, one page

Source PDF `/scratch/work/p2w/corpus/65_two_col_full_width_figure_caption.pdf`. Every row is a real
Google export, scored by `verify_google.py` with the variant's own `.docx` passed as `--docx`.
Baseline is the committed store's verdict for the unmodified document.

| # | what was changed | render chars | checks | verdict |
|:--|:--|--:|--:|:--|
| 0 | **baseline**, as the store has it | 1305 | **35/42** | 04, 13, 17, 44, 45, 59, 60 |
| 1 | carriers merged 25 -> 1 (`merge-anchor-carriers.py`) | 1305 | **35/42** | identical set — the merge has **no** Google effect |
| 2 | `behindDoc="1"` -> `"0"` on all 74 anchors | 1305 | **35/42** | identical — `behindDoc` is **not** the switch |
| 3 | `<wp:anchor>` -> `<wp:inline>` on all 74 | 1305 | **32/42** | identical text loss, **plus** page 1 -> 2 |
| 4 | `mc:AlternateContent` with a VML `<v:textbox>` fallback on all 25 boxes | 1305 | **35/42** | identical — Google takes the Choice and drops the text |
| 5 | text hoisted into plain `<w:r><w:t>` runs, 0 drawings left | **1937** | 33/42 | **04, 45, 18 GONE**; 59 abstains; new 26, 28, 47, 32 |

### Row 1 — the carrier merge is not a document mover

`merge-anchor-carriers.py` folded 24 carriers on this document (25 -> 1, 9101 -> 8876 bytes) and the
Google verdict did not move by one check. The merge is already wired into `convert_one()` and
`convert_shard()` in `corpus-convert.py`; what was still open was the cache key, which could not see the
post-processor move. That patch is correct and is saved at
`FINDINGS/carrA-02-carrier-merge-key-v2-04DEC.patch`, **not landed** — it moves no document, and landing
it makes every key and the corpus stamp stale by design, paying a full 244-document reconversion for a
guard. It is a guard against a future false-clean, not progress on the goal.

### Rows 2, 3 and 4 — the engine's own hypothesis is refuted

`DocxWriter.java:412` says the loss is a `behindDoc` problem. It is not: flipping all 74 anchors to
`behindDoc="0"` changed nothing. Neither does making them inline, and neither does offering a VML text box as the
`mc:Fallback`. **Google Docs does not read the text of a `wps:txbx` at all** — not anchored, not
inline, not through the fallback.

### Row 4 — the VML fallback is refuted too

Wrapping each drawing in `mc:AlternateContent` with a `mc:Fallback` carrying a VML
`<v:shape><v:textbox>` around the same `w:txbxContent` changed nothing: 35/42, 1305 characters.
Google reads the `mc:Choice` (DrawingML) and discards the text. Every route that keeps the shape is
closed.

### Row 5 — the mechanism, proven

Replacing the whole `<w:r>` that holds each `<w:drawing>` with `<w:r><w:t>` carrying the box's text —
74 runs replaced, 0 drawings left, no nested runs — gives a Google export of 1937 chars against the
source's 1932, and the checks the text-box construct was failing go quiet:

- `04_chars_missing` — **gone** (was source 0 / render 535)
- `45_char_accuracy` — **gone** (was 100 / 66)
- `18_displacement` — **gone**; it is not in the failure list of row 5 at all
- `59_shape_anchor` — **abstains** ("15 anchored run(s) unjudged"), no longer fails
- `44_header_footer` — 4 / 2 -> 4 / 3, still fails
- `13_text_colours` — still fails, and now by more (`#595959 -12.8 %` vs `-11.7 %`)

and it introduces four new failures, because the hoist is crude — every box's text is dumped into the
flow at the carrier's position, so lines land on top of each other:

- `26_text_overlap` render 7, `28_clipped_at_edge` render 6, `47_margins`, `32_stroke_lines`

33/42 is **two worse** than 35/42. That is the honest number: the construct is proven, the placement is
not done.

## 5. What the fix is, and what it is not

The fix is **not** a flag on the drawing. It is: stop emitting body text as a `wps:txbx`, and place that
text in the flow the way the engine already places a line — `w:before` + `w:line` + `w:ind` on an
ordinary paragraph. The engine already has this pattern and uses it in exactly one band:

> `inFootBand()` (`DocxWriter.java:423-430`) — "in the bottom tenth the gap is spent as space and the
> foot stays text — which Google reads, and which the reader can edit."

That is the same trade this finding asks for, one band wider. The engine's comment records that the
anchor rule exists to stop the flow drifting when a gap is wider than the flow may spend; a paragraph
carrying `w:before` = that gap is the construct that keeps both properties.

`anchorShape()` (`DocxWriter.java:5628` region, the `wps:txbx` at `:5727`) is the writer to change. The
placement arithmetic is the work, not the discovery — a crude hoist already recovers 100 % of the text
and clears four checks, so the remaining failure mode is purely `w:before`/`w:line` bookkeeping.

## 6. What this run did not settle

- Whether the hoist can be placed without `26_text_overlap` and `28_clipped_at_edge`. Row 5's four new
  failures are placement artefacts of a crude edit; a placed hoist has not been built. Every route that
  keeps the shape is now closed (rows 1-4), so the placed hoist is the only route left.
- Whether `44_header_footer` and `13_text_colours` need anything beyond the hoist. On row 4 both still
  fail, so the 45 documents are not automatically clean once the text is readable — the ceiling is 45
  documents **losing** `04_chars_missing`, not 45 documents becoming clean.
- Why 22 documents with no text box still fail `04_chars_missing`.

## 7. Probe hygiene

Fourteen Drive objects were created by this run and all fourteen were deleted by it:
`PROBE-65-{merged,behind0,hoist,hoist2,hoist3,inline,vml}.docx` and
`P2WMEAS-65-{merged,behind0,hoist,hoist2,hoist3,inline,vml}`.
Nothing else in Drive was touched, and no corpus `.docx` in Drive was replaced. No file was deleted from
the repository.

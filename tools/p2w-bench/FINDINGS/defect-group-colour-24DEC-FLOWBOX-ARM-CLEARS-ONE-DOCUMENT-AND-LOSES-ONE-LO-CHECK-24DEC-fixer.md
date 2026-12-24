# 24 DEC — `defect-group:colour`, attempt 1 of 6: the flow-text arm

**Stage B, frozen row `defect-group:colour` (0 attempts -> 1 of 6).**
Engine in the tree at the start and the end: `f909929be1cbc03c`.

## What was tried

Google's importer does not export the text of an anchored `wps:wsp` text box at all
(`FINDINGS/21DEC-GOOGLE-DOES-NOT-EXPORT-TEXTBOX-TEXT-AT-ALL-21DEC-agent.md`;
`FINDINGS/TXBX-CAN-BE-REPLACED-BY-FLOW-TEXT-PROVEN-25NOV.md` Test 2: the same string is in
Google's text layer as flow text and absent as a box). `13_text_colours` fails **34** documents in
Google and **1** in LibreOffice (stores read today), so the box is the obvious suspect.

The change, property-gated, in `DocxWriter.anchorBox()`:

```java
if (System.getProperty("p2w.flowBox") != null) { flowFromBox(sb, p, b, ctx); return; }
```

`flowFromBox()` is the writer's own flow-text path for a box — the same line as a paragraph.
No property, no byte change.

## What was measured

* Built (7 s); corpus converted with `P2W_PROPS=-Dp2w.flowBox=1` — 244 documents, engine
  `e033a520680c87ca`, 3.5 min.
* `word/document.xml` sha256 against HEAD's build: **5 of 244 moved, 239 byte-identical**.
  Moved: 041122-Account_Opening_Form, 20_numbered_list_separate_column_txtpos,
  Account_Opening_Form_Fillable_filled, admit-card, table-across-page-break-repeated-header.
* Measured before and after in Google and LibreOffice
  (`gcheck.py --tag p2w-flowbox-24dec --suffix fb24 --build-from /scratch/work/p2w/out`,
  5 of 5 scored):

| document | Google before | Google after | LibreOffice before | LibreOffice after |
|---|---:|---:|---:|---:|
| 20_numbered_list_separate_column_txtpos | 36/42 | **42/42 CLEAN** | 42/42 | 42/42 |
| admit-card | 42/47 | 43/47 | 46/47 | **45/47** |
| 041122-Account_Opening_Form | 26/47 | 26/47 | 29/47 | 29/47 |
| Account_Opening_Form_Fillable_filled | 24/47 | 24/47 | 28/47 | 28/47 |
| table-across-page-break-repeated-header | 44/47 | 44/47 | 45/47 | 45/47 |

## Why it is not landed

**A document got worse.** `admit-card` loses `59_shape_anchor` in LibreOffice (46/47 -> 45/47).
That is the secondary gate and the rule is absolute, so the arm is reverted: source restored,
engine rebuilt (`f909929be1cbc03c`), corpus build restored from the pre-arm copy, the Google and
LibreOffice stores restored from HEAD (`git checkout -- benchmarks/gverify benchmarks/gverify-lo`).
`regress.py --check` PASS.

## What attempt 1 proved about the row

**`anchorBox()` is not the path the colour row is written through.** Of the 34 documents that
fail `13_text_colours` in Google, only **one** (admit-card) is touched by this arm at all. The
coloured stamp text goes out through `anchorAt()` / `frameOf()`, not through `anchorBox()`, so no
change to `anchorBox` can clear the colour row. The next attempt must start at `anchorAt()`.

## For the next run

* The gain is real and one document wide: `20_numbered_list_separate_column_txtpos` becomes clean
  on **both** renderers. The cost is one check on one document (`admit-card`, LO
  `59_shape_anchor`), caused by 4 of its 14 anchored boxes becoming flow text. A narrower gate
  (which boxes) would need a structural condition, not a document id.
* Release `p2w-flowbox-24dec` holds the 5 arm .docx assets — the only surviving copy of the bytes
  these numbers describe.

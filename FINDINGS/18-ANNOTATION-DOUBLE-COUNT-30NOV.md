# The `.txt` annotation door is 83 characters, not 30 — and it is two defects, not one

**30 Nov 2026, fixer slot 12:16 IST. Engine docx `f4ce54f257d15f1c`, txt `94a1bbbf417eb7d0`.**
Every number below was measured in this slot on this pod. No number is carried over without saying so.

## 1. What the 29 Nov finding said, and what it is worth now

`FINDINGS/29NOV-RELAY-THREE-CARRIED-CLAIMS-RE-VERIFIED-AND-ONE-FALSIFIED.md` §2 measured
`600_reviewed_invoice_with_annotations` as failing `t12_word_invention` by **exactly the sticky
note's 30 characters** (`RateforHSN8536confirmedwithPO.`), and named one remaining door: stop the
comment body reaching the `.txt`.

At HEAD the surplus is **83 characters**, not 30. Measured:

```
$ python3 tools/p2w-bench/verify_txt.py benchmarks/corpus-extra/600_reviewed_invoice_with_annotations.pdf \
      /scratch/work/p2w/out/600_reviewed_invoice_with_annotations.txt
600_reviewed_invoice_with_annotations.tx  8/12 applicable, 7 passed, 4 abstained  FAIL
    t12_word_invention         source=785         txt=83
```

Character-multiset difference, source `_src_text()` against the `.txt`, whitespace stripped:

| string | non-space chars | in the page's text? | copies in `.txt` | copies in source |
|:--|--:|:--|--:|--:|
| `Rate for HSN 8536 confirmed with PO.` | 30 | **no** | 1 | 0 |
| `Checked against PO 4471. Quantity on line 3 raised from 20 to 25.` | 53 | **yes** | **2** | 1 |
| `Approved` | 8 | yes | 1 | 1 |

30 + 53 = **83**. Nothing is missing (`sc - tc` is empty), so all 83 are inventions.

So the sticky note is 30 of the 83. The other **53 are a second copy of a sentence the page already
draws** — and that half is new since the 29 Nov measurement.

## 2. The two annotation subtypes, read off the PDF

```
$ pymupdf: page 0 annotations
(8, 'Highlight')  content ''            rect [295, 221, 461, 237]
(9, 'Underline')  content ''            rect [ 47,  70, 199,  83]
(11,'StrikeOut')  content ''            rect [347, 123, 548, 137]
(0, 'Text')       content 'Rate for HSN 8536 confirmed with PO.'                      rect [523,132,539,148]
(2, 'FreeText')   content 'Checked against PO 4471. Quantity on line 3 raised from 20 to 25.'  rect [48,384,378,414]
(13,'Stamp')      content 'Approved'                                                   rect [377,384,517,420]
```

A `Text` annotation is a sticky note: it draws **no** text, so its `/Contents` is not on the page.
A `FreeText` and a `Stamp` draw their words through `/AP /N`, so their text **is** on the page and
the glyph walk reads it as page text. The two subtypes need opposite treatment, and the writer
currently gives both the same one.

## 3. Where the duplication comes from — one guard, missing from one of two loops

`PdfToWord.java:934-966`, the path that runs when the page already has text (`chars >= MIN_TEXT_CHARS`):

```
928   List<String> apDrawn = new ArrayList<>();
929   readAnnotationAppearances(doc, pdPage, page.height, glyphs, rules, apDrawn, report);
...
935   String flat = pageOwn;                       // the page's OWN text, content stream only
939   List<String> outside = new ArrayList<>(formValuesOf(pdPage));
940   for (String v : outside) {
946       if (flat.contains(v...)) continue;
947       if (drawnByAppearance(apDrawn, v)) continue;      <-- guard present
...
956   for (Run ar : annotationRuns(pdPage)) {
957       if (flat.contains(ar.text...)) continue;          <-- NO drawnByAppearance guard
```

The `outside` loop (form values) asks both questions: is this text already the page's own, **and**
does an annotation appearance already draw it. The `annotationRuns` loop asks only the first. For a
`FreeText` or a `Stamp` the first question answers *no* — `flat` is the content stream, and the
words arrive through `/AP /N`, not through the content stream — so the run is appended, and the page
now carries the sentence twice: once from the appearance it already read, once from this loop.

**This is the mechanism, and it is one line.** `drawnByAppearance(apDrawn, ar.text)` belongs in the
`annotationRuns` loop for the same reason it is in the `outside` loop two lines above.

It also explains why the size moved from 30 to 83: the printing types were only read into
`apDrawn` by the 26 Nov `txt-meta-annotation` work (`annotationRuns` gained `/FreeText` and
`/Stamp`), so before it there was no second copy to make.

## 4. What each half is worth — measured, not estimated

I took the `.txt` as it stands, deleted the three annotation-derived paragraphs at its top
(`Rate for HSN 8536…`, `Checked against PO 4471…`, `Approved`), and re-verified. This is the
expected *after* number for a patch that skips annotation-derived paragraphs in the `.txt`:

```
$ python3 tools/p2w-bench/verify_txt.py .../600_reviewed_invoice_with_annotations.pdf /tmp/600-noannot.txt
600-noannot.txt   8/12 applicable, 8 passed, 4 abstained  PASS
```

**`600_reviewed_invoice_with_annotations` becomes CLEAN.** It is the only document whose sole
failure is `t12`, so the `.txt` table goes **209 → 210 of 214**.

The `drawnByAppearance` one-liner alone removes 53 of the 83 and leaves the document failing by the
sticky note's 30 — so it moves no document on its own. It is still the correct fix for a real
fidelity defect (the same sentence twice in the `.docx` as well as the `.txt`), but it is not the
change that pays.

## 5. The patch, precisely — and why it did not land in this slot

The paying form needs a marker on `Para` so `TxtWriter` can skip annotation-derived paragraphs:

1. `PdfToWord.Para` — one new `public boolean fromAnnotation;` (there is no existing field that
   distinguishes these paragraphs; `top == 0` is set by both annotation loops *and* by the
   empty-page fallback, so it cannot be used).
2. `PdfToWord.java:940-965` — set `p.fromAnnotation = true` in **both** supplementary loops (the
   `outside` loop and the `annotationRuns` loop), and add the missing
   `drawnByAppearance(apDrawn, ar.text)` guard to the second.
3. `PdfToWord.java:968-984` — the empty-page fallback loop (`chars < MIN_TEXT_CHARS`) must **not**
   set the flag: there the annotation text IS the page's only text and the `.txt` must keep it.
4. `TxtWriter.write` — skip a `Para` whose `fromAnnotation` is true.

**The cost, and it is the reason this is a finding and not a commit.** `Para` lives in
`PdfToWord.java`, and `corpus-convert.py:134` excludes only `TxtWriter.java`
(`DOCX_EXCLUDES = ("TxtWriter.java",)`). A change to `PdfToWord.java` therefore moves the **docx**
engine fingerprint, which makes all 214 `.docx` stale and forces the full restamp: re-convert
(~440 s measured 29 Nov) + `p2w.py` to 213 of 213 (which currently stops at 204 — see
`PENDING.md` item 3) + the Google score pass (~23-43 min). That is 50 minutes before `rank.py` can
publish, against a slot that had 60 minutes left when the diagnosis was complete. A half-finished
restamp is worth less than the finding, so the finding is what this slot leaves.

**The order the next slot should take:** land the `p2w.py` completion fix first (it is the gate that
refuses the stamp), then this patch, in the same slot, with the corpus already warm.

## 6. The other four failing `.txt` documents are not this construct

Re-verified in this slot, at HEAD:

| document | verdict | fails |
|:--|:--|:--|
| `600_reviewed_invoice_with_annotations` | 7/8 | `t12` — the 83 characters above |
| `041122-Account_Opening_Form` | 7/10 | `t06_encoding` (127 unnameable glyphs in the **source**), `t09_page_furniture` (29 expected, 125 found), `t12` (11 surplus, 8 missing — a swap, not an invention) |
| `Account_Opening_Form_Fillable_filled` | 7/10 | the same triple |
| `601_fillable_admission_form` | 6/7 | `t01_word_accuracy` 97.6 — the page draws `General` / `3` / `3` and the `.txt` carries `General` but neither `3` |
| `Prakashan_Print_Fidelity_Handbook` | 7/11 | `t01`, `t03`, `t07`, `t12` |

`041122`'s `t06` is a source-side limit, not a writer fault: 127 of its 47,477 glyphs cannot be
named from the font dictionaries (`glyph_truth.unnameable = 127`, `from_glyphs = 0`). A writer cannot
carry a character the page never named.

## 7. The population is one document — measured over all 214 PDFs

A census of every corpus PDF for the three annotation subtypes whose text can reach the writer:

```
pdfs scanned: 214 | docs with FreeText/Stamp/Text: 1
by subtype: {'FreeText': 1, 'Stamp': 1, 'Text': 1}
  600_reviewed_invoice_with_annotations ['FreeText', 'Stamp', 'Text']
```

**One document of 214.** `600_reviewed_invoice_with_annotations` is the only file in the corpus that
carries a `/FreeText`, a `/Stamp` or a `/Text` annotation at all. So:

* the `drawnByAppearance` one-liner can change nothing anywhere else, and
* this patch on its own buys **1 document for a ~50-minute restamp** — a poor trade alone, and the
  reason it should be bundled, not run.

**The bundle the next slot should spend its restamp on, with the corpus warm:**

| change | documents it makes CLEAN | state |
|:--|--:|:--|
| `PATCHES/ROW-BORDER-PAIR-GUARDED-30NOV.patch` | 2 (`303_discharge_summary`, `342_packing_list`) | measured in Google 30 Nov, 46/47 → 47/47 both |
| this annotation patch | 1 (`600_reviewed_invoice_with_annotations`, `.txt`) | after-number measured here, 8/8 PASS |
| `PATCHES/DETERMINISTIC-ZIP-TIME-30NOV.patch` | 0 | changes no document's bytes; makes the next restamp cheap |
| `PATCHES/P2W-COMPLETE-213-30NOV.patch` | 0 | the gate's third leg has no producer without it |

Three clean documents for one restamp, and the fourth makes every restamp after it cheaper.

## 8. Two after-numbers measured, and one obvious repair refuted

Both were run in this slot, against the `.txt` as it stands, by editing the file and re-verifying —
the same method as §4, so the number is what a writer change would produce, not a guess.

**(a) The `drawnByAppearance` one-liner alone, simulated.** Delete only the duplicated `Checked
against PO 4471…` sentence, keep the sticky note and the stamp:

```
600-oneliner.txt   8/12 applicable, 7 passed, 4 abstained  FAIL
    t12_word_invention         source=785        txt=30
```

30, exactly `83 − 53`. It confirms the decomposition and it confirms the one-liner is worth **0
documents** by itself. Correct change, wrong half of the prize.

**(b) `601_fillable_admission_form`, the obvious repair, refuted.** The page draws `General` / `3` /
`3`; the `.txt` carries `General` and neither `3`, so `t01_word_accuracy` reads 97.6 against a 99 %
gate. Appending the two `3`s at the end of the `.txt`:

```
601-with3.txt   7/12 applicable, 6 passed, 5 abstained  FAIL
    t02_position               source=23         txt=87
```

`t01` clears and `t02_position` breaks. **The digits have to arrive at the point the page draws them,
not at the tail** — so 601 is not one append away, and the work it needs is the widget-appearance
text placed at its own page point, which is the same walk `pending.py` item 4 names.

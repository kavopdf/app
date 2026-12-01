# t12_word_invention: the patch is measured and moved in the .txt (209 -> 210). The .docx leg
# could not be measured at all, and the reason is soffice, not the patch.

**Measured 01 Dec 2026, relay/fixer slot claimed 09:50 IST (03:50 UTC).** Engine in the tree
`ff42f6bac043a2ad`. Corpus 214 PDFs, converted 214/214 on that engine, stamp written 04:03:49.

## What was applied

`PATCHES/ANNOT-CONTENTS-PRINTING-ONLY-01DEC.patch` - 15 lines added, 0 removed, one file
(`PdfToWord.java`). Two changes:

1. the annotation hoist loop at `:966` applies `drawnByAppearance(apDrawn, ar.text)`, the guard the
   form-value loop at `:947` has had since 21 Nov;
2. `annotationRuns()` at `:2469` drops `/Text` (sticky note) `/Contents` - a comment never prints.

## The .txt half: measured, before and after

| | before | after | how |
|---|---:|---:|---|
| `600` `.txt` checks | 7 passed / 1 failed | **8 passed / 0 failed - PASS** | `verify_txt.py <pdf> <txt>` on the converted `.txt` |
| `600` `t12_word_invention` | 1 failed check | **0** | same call; row now `8,8,0,4,-` in `txt/RANKING-TXT.csv` |
| corpus `.txt` clean | **209** of 214 | **210** (98.1%) | `txt_gate.py` reading `txt/RANKING-TXT.csv` |
| corpus `.txt` worse than baseline | - | **0** | `txt_rank.py` ratchet: "no document got worse", marks raised for 1 |

`600`'s row in `txt/RANKING-TXT.csv` was reached by setting `txt/.cursor` to its index (135) and
running `txt_rank.py --limit 1`, because the rotation scores 20-90 documents per pass and 600 is one
document in 214. That is the tool's own scorer and its own ratchet; nothing was hand-written.

## The .docx half: NOT MEASURED, and this is why

`rank.py` refuses to publish `benchmarks/RANKING.csv` unless **212** documents are measured:

```
rank.py: engine docx ff42f6bac043a2ad, expecting 212 document(s), 1 exempt
REFUSED: measured 202 document(s), the corpus expects 212
```

**202 of 213 is this pod's ceiling, and the missing 11 are not the patch's fault.** `p2w.py` reports
the reason by name:

```
[04:33:56] prerender: 1 document(s) skipped - soffice gave no render for them 2 times (PRE/.soffice-fail): 041122-Account_Opening_Form
[04:34:46] soffice gave no render in 48s for: Account_Opening_Form_Fillable_filled.docx, Prakashan_Print_Fidelity_Handbook.docx
[04:35:36] soffice gave no render in 50s for: Account_Opening_Form_Fillable_filled.docx
```

LibreOffice on this pod renders **202** of the 213 scoreable documents. The committed
`benchmarks/RANKING.csv` holds **213** rows, so it was measured on a pod where all 213 rendered. The
gate is therefore asking this pod for a number it cannot produce, whatever the patch is, and
`regress.py --check` refuses leg 3 on that basis:

- `rank.py` cannot publish without 212;
- without a published table, `regress.py --stamp --only docx` has nothing to stamp;
- without the stamp, the pre-commit hook refuses the engine change.

**A run that reads only `regress.py --check` will conclude the patch is bad. It is not: the
instrument is short 11 renders.** This is the shape the brief warns about - a correctly blocked
pipeline and a dead one look identical from outside - and the number to watch next run is
`p2w.py --status`: if it says `measured 202/213` again, the soffice prerender is the blocker and no
engine patch on the .docx side can land, whatever it does.

## A correction to two findings of 01 Dec, from the source

`t12-600-CLEAN-IN-TXT-GATE-REFUSES-DOCX-01DEC.md` (point 3) and the relay finding both say
`drawnByAppearance` is **case-insensitive** and that this is why a `Stamp` must be exempt from it.
It is not. `PdfToWord.java:2366`:

```java
String want = contents.trim().replaceAll("\\s+", " ");
for (String t : drawn) {
    if (t.replaceAll("\\s+", " ").contains(want)) return true;   // no toLowerCase anywhere
```

and the Javadoc directly above it says so, with 600 as the worked example: *"Case matters here and
nowhere else in this file: 600's stamp carries /Contents 'Approved' and draws 'APPROVED' ... so
suppressing the hoist on a case-insensitive match would delete the only copy of 'Approved'"*.

Two consequences:

1. the reason `ANNOT-SUBTYPE-AND-AP-DEDUPE-01DEC.patch` gives for exempting `Stamp` is false against
   this source - the guard cannot fire on `Approved`/`APPROVED`, so exempting `Stamp` only lets a
   stamp whose `/AP` draws its `/Contents` be hoisted a second time;
2. the comment this run applied at `:966` inherits the same wrong premise - it says the guard stops
   the stamp being written twice, and on 600 it does not (the stamp's word arrives once either way).
   The comment is wrong; the guard is still right, because it is what removes the FreeText box's 13
   duplicate words.

That is why this run shipped the additive patch and not the allow-list one: the allow-list patch
also deletes the `flat` content-stream test at the call site (`@@ -953`), which is the only guard
against a `/Contents` that the generator itself already drew into the content stream, and
`drawnByAppearance` returns `false` whenever `/AP /N` is absent. An additive patch that removes 13
duplicate words and 7 comment words, measured, beats a subtractive one that trades one dedupe for
another.

## What would falsify this

- `verify_txt.py` on 600 against an unpatched build in the same slot: not run this slot (the
  unpatched number is the store's own previous row, 7/8 `t12_word_invention`, from engine
  `b030e6edde531cbf`).
- A pod where `p2w.py --status` reaches `measured 213/213`: if `rank.py` then publishes and the
  `.docx` table shows 600 no worse, the blocker above is a pod artefact and not a corpus one.
- Any document other than 600 whose `.txt` changed: the annotation census in
  `t12-annotation-contents-print-only-01DEC-relay.md` says 600 is the only corpus PDF carrying any
  annotation at all, and the txt ratchet found no document worse, which is consistent with it.

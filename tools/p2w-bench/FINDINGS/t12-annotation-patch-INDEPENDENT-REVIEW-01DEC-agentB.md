# Review: ANNOT-CONTENTS-PRINTING-ONLY-01DEC.patch

Independent read-only review of the 2-hunk patch to `PdfToWord.java` against the shipped
source, `TxtWriter.java`, `verify_txt.py` and the relay note. No build, no `javac`, no corpus
conversion was run; `/scratch/input` was not modified.

All line numbers below are the **shipped, pre-patch** numbers in
`agentpkg/PdfToWord.java` unless marked "(post-patch)". The patch itself applies cleanly
(`git apply --check` passes, both hunk line counts are internally consistent, 15 added /
0 removed).

---

## Verdict

**NOT SAFE TO LAND as titled.** It is safe for the one document it was measured on and is a
genuine no-op for documents with no annotations, but the change is titled and justified as
"annotation /Contents printing only", and in that respect it is wrong in three ways that the
measurement cannot see:

1. it enforces the printing-only rule in only one of the two places that hoist `/Contents`;
2. it moves a FreeText box's text off a guaranteed path (`/Contents`, an exact PDF string)
   onto a best-effort path (glyph decode of `/AP /N`, wrapped in `catch (Throwable ignored)`);
3. it decides "already drawn" by a **case-sensitive, cross-annotation, substring** match
   against a flat per-page list of appearance strings, which both under-matches (duplicate
   survives) and over-matches (text lost).

The document class that breaks: **a PDF whose FreeText box's `/AP /N` does not reproduce its
`/Contents` character-for-character** — a wrapped/truncated appearance, a differently-cased
appearance, a box with no `/AP` at all (viewer synthesises it from `/DA` + `/Contents`), or an
`/AP` whose font decodes badly. In the "no `/AP` / unreadable `/AP`" sub-case the box's visible
words can disappear from both the `.docx` and the `.txt`.

---

## What the patch actually changes

**Change 1** — `readPage`, hoist loop, inserted between `:959` and `:960`:

```java
for (Run ar : annotationRuns(pdPage)) {                      // :956
    if (flat.contains(ar.text...toLowerCase(Locale.ROOT))) { // :957  content-stream test
        continue;
    }
    if (drawnByAppearance(apDrawn, ar.text)) continue;       // added
    Para p = new Para(); p.runs.add(ar); p.top = 0;          // :960-963
    page.blocks.add(p); report.paragraphs++;
}
```

**Change 2** — `annotationRuns`, inserted at `:2463` (between the widget `continue` and
`String c = ann.getContents();`):

```java
if ("Text".equals(ann.getSubtype())) continue;               // added
```

Both insertions are inside `if (chars >= MIN_TEXT_CHARS)` (guard at `:934`,
`MIN_TEXT_CHARS = 12f` at `:806`). That guard is the single most important fact in this
review: **every finding below that is about "the fix does not apply" traces back to it.**

---

## A. Can change 2 lose text a reader does see? Which subtypes print `/Contents`?

**Direct answer: no, change 2 alone does not lose page-visible text — and it does not fix the
fault either. It is under-inclusive, not over-inclusive.**

What `/Contents` is per PDF 32000-1 §12.5.6.2: the annotation's text, "displayed when the
annotation is opened". Only `FreeText` uses it as the text the page draws; for every markup and
comment subtype it is a note shown in a panel/popup, not page text. So:

| subtype | `/Contents` printed on the page? | after this patch |
|---|---|---|
| `FreeText` | **yes** — it is the box's text (also normally re-drawn in `/AP /N`) | still hoisted (change 1 may suppress) |
| `Stamp` | the `/AP` graphic prints; `/Contents` is an author description, and many generators duplicate the drawn words into it | still hoisted |
| `Text` (sticky note) | no — icon on the page, body in a panel | **skipped** (change 2) |
| `Popup` | no — it is the panel, and it is an on-page *window* when open | still hoisted |
| `Caret`, `Ink`, `Line`, `Square`, `Circle`, `Polygon`, `PolyLine`, `FileAttachment`, `Highlight`, `Underline`, `Squiggly`, `StrikeOut` | no — comment bodies | still hoisted |

Consequences a reviewer must raise:

1. **The rule is not "printing only"; it is "not `Text`".** Thirteen-plus non-printing subtypes
   still have their `/Contents` hoisted to the top of the page as an 11 pt body paragraph
   (`:960-964`). The patch removes 7 invented words from one document and leaves the identical
   fault in place for every other comment subtype. The correct allow-list already exists in
   this file — `annotationContentsOf` at `:2491` (`if (!"FreeText".equals(ann.getSubtype()))
   continue;`) — it is simply dead (see D).
2. **A `Popup` sibling defeats the fix.** Acrobat creates a `/Text` and a `/Popup` together and
   some generators copy the note text into the popup's `/Contents`. On such a file the note
   body is still hoisted (once instead of twice), so the patch's own headline claim — "a sticky
   note never prints" — is false for that document. Not a loss; a non-fix.
3. **The subtype blacklist is the wrong discriminator.** The PDF already states whether an
   annotation prints: `/F` bit 3, `PDAnnotation.isPrinted()`. Nothing in this file ever reads
   it (no occurrence of `isPrinted`/`PRINTED` in `PdfToWord.java`). A hardcoded `"Text"` test
   will be wrong for the first file that sets `Print` on a note or clears it on a stamp, and it
   silently ignores `NoView`.
4. `"Text".equals(ann.getSubtype())` is null-safe (a missing `/Subtype` yields `false`), so no
   NPE. Fine.
5. Where change 2 *would* lose text: a page with an **open popup** whose body the reader does
   see on the page, and any workflow that prints notes ("Document and markups"). Both are
   editorial calls, not defects — but they should be stated in the patch, not asserted as
   "never prints".

## B. Can change 1 wrongly skip a FreeText box whose `/AP` draws different words?

**What `drawnByAppearance` compares (`:2357-2370`):**

```java
String want = contents.trim().replaceAll("\\s+", " ");
for (String t : drawn)
    if (t.replaceAll("\\s+", " ").contains(want)) return true;
```

- It is a **case-sensitive `String.contains`** — a substring test, not equality, not a word or
  multiset test. Whitespace runs collapse to one space on both sides; case is deliberately not
  folded (the javadoc at `:2350-2356` explains why: 600's stamp says `/Contents` "Approved"
  and draws "APPROVED", and `50_annotation_text` wants the `/Contents` string).
- `drawn` is a **flat, per-page list of every annotation's appearance text**, not keyed by
  annotation. `readAnnotationAppearances` (`:2239`) appends one concatenated string per
  annotation at `:2323`, and `drawnByAppearance` loops over all of them. There is no notion of
  *which* annotation drew the words.

**Is `apDrawn` populated for FreeText at all?** Yes, in the ordinary case: `:2254` skips
only hidden annotations and widgets, so a FreeText with a stream `/AP /N` (what Acrobat writes)
is read, its glyphs appended at `:2320`, and its text appended at `:2323`. It is *not*
populated when the box has no `/AP`, has a state-dictionary `/AP`, has a null `/Rect` or
non-positive `/BBox`/`/Rect` (`:2257-2270`), or when anything in the read throws — the whole
per-annotation body is wrapped in `catch (Throwable ignored)` (`:2400-2402`).

**Yes, it can wrongly skip.** Two distinct failure modes:

- **Over-match (text lost).** `contains` is a substring test against *all* annotations' text. A
  FreeText whose `/Contents` is a short common string — "OK", "Yes", "N/A", "Total", "Approved"
  — is suppressed if *any other* annotation on the page drew that string inside longer text
  (a stamp drawing "Approved by Finance", a signature block drawing "Total"). That is harmless
  only if the box's own words are in the document from its own `/AP`. When they are not — no
  `/AP`, unreadable `/AP`, `/AP` whose text is drawn as an image — the box's visible text is
  now added **zero** times (see C). Concretely: FreeText `/Contents` "Approved" with no `/AP`
  (a viewer synthesises the appearance from `/DA` + `/Contents`, so the reader does see it)
  plus a Stamp whose `/AP` draws "Approved by Finance" → the FreeText's words vanish.
- **Under-match (duplicate survives).** `drawn` text is built by concatenating per-glyph
  `tp.getUnicode()` with **no separator inserted** (`:2319-2323`; `g.text = tp.getUnicode()` at
  `:2111`). A `/AP` that draws a wrapped box over two lines contributes "...4471.Quantity..."
  with no space at the break, while `want` normalises the `/Contents` newline to a space → no
  match → the duplicate the patch exists to remove stays. The same happens for a truncated
  render, an `/AP` that appends an ellipsis, a differing case, or a ligature/`fi` decode
  difference (the relay itself documents `fi` → U+FFFD on two corpus forms). So the patch fixes
  the 13-word FreeText duplicate **only** when the appearance happens to reproduce the
  `/Contents` exactly, in the same case, with a space at every line break. That is not a
  property the patch asserts or tests, and on 214 documents only one carries a FreeText box, so
  nothing else will catch it.
- The "`/AP /N` is an icon" case is *not* a loss path for change 1 (empty `drawn` → no skip) —
  but it is a hole in change 2's justification; see the extra findings.

## C. Is there a path where the `/Contents` is added zero times and only the appearance shows the words?

**Yes — and that is exactly the path change 1 creates. Whether the `.docx` keeps the visible
text depends entirely on the appearance read, which is best-effort.**

The mechanism that makes the patch sound: `readAnnotationAppearances` appends the appearance's
glyphs into the **page's own glyph list** (`glyphs.add(g)` at `:2320`), positioned into
`/Rect` (`:2300-2318`), and `readPage` then flows that list through `toLines` (`:1039`) into
`page.blocks` for both writers. So for an ordinary FreeText box, the words are in the `.docx`
once, at the right place, in the right colour and size.

The cases where the appearance copy does **not** reach the `.docx`, leaving zero copies once
change 1 suppresses the `/Contents`:

1. **`/AP` throws, or draws nothing** (`:2400-2402` swallows it). Zero glyphs, no `drawn` entry
   from that annotation — but a *different* annotation's `drawn` entry can still satisfy
   `drawnByAppearance` and suppress the `/Contents`. Net: zero copies.
2. **`/AP` draws its text as an image** — `readAnnotationAppearances` merges only
   `apRules.shapes` (`:2341`); it never merges `apRules.pictures`, although `Rules` has a
   `pictures` list and `attachPictures` (`:6745`) would take it. An image-flattened appearance
   contributes no glyphs and no picture. (This is also why change 2's comment "The appearance
   reader above already draws the icon" is not true in general — a note icon that is an image
   XObject is dropped today.)
3. **The page is below the text gate** — `chars` is computed at `:897-898` **before**
   `readAnnotationAppearances` appends appearance glyphs at `:2320`, so appearance text never
   counts toward `MIN_TEXT_CHARS`. A page whose only readable text is a FreeText box takes the
   `chars < MIN_TEXT_CHARS` branch (`:968`) and **returns at `:1019` before `toLines` ever
   runs**: the appearance glyphs appended at `:2320` are silently discarded. That page's words
   then come from `annotationTextOf` (`:2376`), which has **no subtype filter and no
   `drawnByAppearance` guard** — i.e. the sticky-note body is hoisted there anyway. So on a
   scanned page with review comments, change 2 does nothing and the fault it names persists.
   (No text is lost in this branch, because `/Contents` is still read — but the fix is absent
   where it matters most, and the appearance's ink is drawn while its words are not.)
4. **A rotated FreeText** — appearance glyphs are flagged `rotated` unless the rotation is
   within `|tx| > 0.9f && |ty| < 0.03f` (`:2307-2317`); rotated lines are pulled out by
   `stampLines` (`:3720`) and placed at the end of the page rather than at the box. Not a loss,
   but the position the patch's comment promises is not delivered for a tilted box.

So the honest statement is: *the `.docx` keeps the visible text only when the appearance stream
was read successfully and drew real glyphs.* The patch converts a guaranteed, exact-string copy
into a best-effort, decoded copy, and does it inside an exception handler that fails silently.

## D. Other things a reviewer should flag

1. **The printing-only rule now exists in three contradictory forms in one repo.**
   `annotationContentsOf` `:2491` → FreeText only. `annotationTextOf` `:2380-2396` → every
   annotation, unfiltered. `verify_txt.py:748-760` → FreeText **and** Stamp (`_ty not in (2,
   13)`), added to the source truth only when the content stream did not already carry it.
   `annotationRuns` + change 2 → everything except `Text`. Four answers to one question. The
   `.txt` and the checker must agree on this or `t01`/`t12` will disagree with the writer.
2. **`annotationContentsOf` (`:2475-2497`) is dead code** — grep finds exactly one occurrence,
   the declaration; nothing calls it. It encodes the *correct* allow-list rule, and its javadoc
   at `:2488-2490` ("its appearance stream is not the page's content stream, so /Contents is
   the only place the engine can read it from") became false when
   `readAnnotationAppearances` was added. The patch adds a second, differently-shaped filter
   beside a dead correct one instead of reviving it. Land one rule or the other, and delete the
   other.
3. **`report.paragraphs` accounting is consistent but the claim around it is not.** The skips
   are `continue`s before `report.paragraphs++` (`:952`, `:964`), and the second counting site
   (`:1661`) only counts blocks that came from `ordered`, which the hoisted paragraphs never
   join — so no double count and no negative delta. However the relay's statement that "the two
   lines removed from the `.txt` are exactly the two paragraphs removed from the `.docx`" is
   not generally true: `TxtWriter.pageOrderByColumn` rebuilds the block list from paras that
   have lines on one side of a gutter (`TxtWriter.java:307-316`, `sideLines` returns `null` when
   `p.lineX == null` at `:340`). A hoisted paragraph has `runs` and `top` but **no `lines`**, so
   on any page where the two-column pass fires, hoisted annotation paragraphs are dropped from
   the `.txt` while the `.docx` still writes them. That is a pre-existing `.txt`/`.docx`
   divergence that this patch's measurement does not exercise and its fix does not address.
4. **Ordering: the hoisted paragraph is a top-of-page 11 pt black paragraph, not the page's
   text.** `p.top = 0` (`:950`, `:962`) and the block is appended before the page's own body, so
   whatever change 1 does *not* suppress is still written above the page's first real line, at
   the wrong size and (if `appearanceStyle` found nothing, `:2411-2451`) the wrong colour. After
   this patch a page can carry a mixed model: the FreeText's words in place (from the
   appearance) and the Stamp's caption at the top — the patch improves one and leaves the other
   misplaced. If the goal is "printing only, where it is printed", the hoist itself is the
   defect.
5. **Colour/size guarantee moves to a second source.** The suppressed `Run` carried
   `appearanceStyle(ann)` — colour and a size scaled by `/Rect` ÷ `/BBox` (`:2440-2450`). After
   the patch the FreeText's style comes only from `applyColours` on the scratch page (`:2619-
   2647`), which resolves colour by geometric matching (`colourAt(g.px, h - g.py, ...)`). That
   is normally right, but it is a different, positional mechanism; `13_text_colours` on a
   coloured FreeText box is worth re-measuring rather than assuming.
6. **`drawnByAppearance` is also applied to form values** (`:947`) and now to annotation runs,
   but the two call sites differ in what they pass: `v` is a `/V` value with no `/Rect`
   relationship to the annotation whose text matched. The cross-annotation substring match in B
   applies there too.
7. **Documents with no annotations: genuinely unchanged.** `readAnnotationAppearances` returns
   at `:2248` when `getAnnotations()` is empty; `formValuesOf`/`annotationRuns` return empty
   lists; `drawnByAppearance` returns `false` on an empty list (`:2358`). No allocation, no
   reordering, no count change. This is the one part of the patch's claim I could confirm by
   reading alone, and it matches the census (1 of 214 documents carries an annotation).
8. **The low-text branch is the same bug, unfixed.** See C.3: `annotationTextOf` has neither the
   subtype filter nor the `drawnByAppearance` guard, and on that branch appearance glyphs are
   discarded before use. The patch's own comment ("this loop was the one place it was missing")
   is wrong: there are two more places, `annotationTextOf` and the dead `annotationContentsOf`.
9. **The patch's comment block is unverifiable where it is most confident.** "The appearance
   reader above already draws the icon" is false for image appearances (C.2); "a stamp whose
   /AP /N prints APPROVED and whose /Contents says Approved passed it and was written twice" is
   correct and matches `drawnByAppearance`'s case-sensitivity; the 15-line insertion carries
   four paragraphs of measured narrative for a change whose general correctness rests on one
   file.
10. **`verify_txt.py` will not catch the regressions this patch can introduce.** Its source
    truth for annotations is the `/Contents` **string** (`:748-760`) — it never reads an
    appearance stream (only widget `/AP`s, `:715-731`). After change 1 the `.txt` carries the
    *appearance-decoded* text instead. If the two differ by one character (case, ligature,
    line-break, ellipsis, a dropped trailing period), `t12` improves while `t01` (lost words) /
    `t03` (characters) regress, and on 214 documents there is exactly one annotated file to
    notice it on. The checker and the patch now disagree about where a FreeText's truth comes
    from; that disagreement should be resolved in the checker first.

---

## What must be measured before this lands

1. `git apply` + build + `verify_txt.py` on 600, plus **the `.docx` half** the relay left
   unmeasured (`05_chars_extra` was the last Google-run failure on that file).
2. A synthetic FreeText box, four variants, `.docx` and `.txt` word-for-word: (a) `/AP` exactly
   equal to `/Contents`; (b) `/AP` truncated, `/Contents` full; (c) `/Contents` "Approved" with
   `/AP` drawing "APPROVED"; (d) a two-line `/AP` vs a one-line `/Contents`, to test the
   missing-separator under-match. Plus (e) the same box with **no** `/AP` and a stamp drawing
   its `/Contents` as a substring — the over-match case in B.
3. A sticky note on a page with **< 12 characters** of content text, to show whether change 2 is
   meant to apply there (today it does not).
4. A `.docx` check on a coloured FreeText box for `13_text_colours` (finding D.5).
5. A two-column page carrying an annotation, to expose the `.txt`/`.docx` divergence in D.3.

## Limitations of this review

- Everything above is read from the four shipped files. No corpus, no PDFs, no built engine, so
  no claim here is a measurement of engine output; where I reason about what a viewer draws
  (FreeText with no `/AP`, popup windows, `/F` Print semantics) that is from the PDF spec, not
  from this repo.
- The vendored PDFBox (`com.tom_roush.pdfbox`) is not in the package, so I could not confirm
  that `PDAnnotation.isPrinted()` exists in that version; the recommendation is to use it, and
  that needs checking against the vendored jar.
- `verify_txt.py`'s `50_annotation_text` check is named in the relay and in
  `drawnByAppearance`'s javadoc, but no check with that name appears in `verify_txt.py`'s check
  table (`:221`, `:237` list `t01`-`t13`). Where that check lives is **not stated** in the
  package.

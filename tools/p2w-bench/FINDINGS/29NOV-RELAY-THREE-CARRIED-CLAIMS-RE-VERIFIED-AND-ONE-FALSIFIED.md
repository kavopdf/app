# Three carried claims re-verified against HEAD, and one hypothesis falsified with a measurement

**29 Nov 2026 · relay fixer slot 02:22 → · HEAD `main` · engine built from source this slot,
fingerprint `b030e6edde531cbf`, corpus stamp `a05b20eb05fe0fc8`**

This slot landed no engine change. What it did produce is a correction of three things the pending
list and the last report tell the next run to do, one of which is impossible and one of which is
already done. All three are checkable at HEAD by reading the line numbers below.

The pod was cold: 214 corpus PDFs, the JDK, the AAR/libs and the engine were built from nothing, and
the corpus converted in four slices (53 + 53 + 53 + 6, 0 failures, 448 s of conversion). `regress.py
--check` PASSES on this tree. So the slot did not end at a blocked gate.

---

## 1. The `59-C` item ("first thing to do, worth 15.1 clean documents") describes a function that no
longer exists in that form

`FINDINGS/18-60-59-THREE-CLASSES-ROOT-CAUSED-AND-THE-LEVER-THAT-CANNOT-REACH-1900-fixer.md` §3 and §6
say: `_box_moved` "compares **extent** … and never compares **position**", that "a box that keeps its
size but slides 40 pt is `False` (not moved) today", and that adding a position term takes `59` from
**2/45 to 44/45** — "the single cheapest large move on the board".

At HEAD, `_box_moved` is `verify_google.py:2471-2505`, and its body is:

    if _class_count(a, gshapes) == 0:
        return False
    return _class_count(a, gshapes) >= _class_count(a, sshapes)

It does not compare extents at all, and it does not compare a centre tolerance. It asks whether the
page still has **as many shapes of the source box's size class** as the source had — which is a
position test in the only sense that survives a re-primitivised table, and it is the answer to the
M1/M1b construct the function's own docstring records. The "extent only" form the 25 Nov note
describes was replaced before that note's advice was carried forward.

**Consequence for the next run:** do not open `59-C` as written. The 2/45 → 44/45 number was measured
against the old function and says nothing about this one. `59_shape_anchor` still fails 50 of 206
documents today (2 of them fail it alone: `48_form_coloured_border_coloured_values`,
`50_invoice_coloured_total_row`), and it is still worth 15.6 clean documents per
`classpick.py --leverage` — but the lever is unknown again, not known-and-cheap.

## 2. The annotation `/Contents` instrument fix has already landed; only the comment-body door is open

`FINDINGS/annotation-contents-hoist-guard-25NOV-relay.md` ends with: "the fix therefore belongs in the
instrument, not the engine: the txt source side should add each annotation's `/Contents` to its source
character multiset". That is done. `verify_txt.py:735-760` already adds `/Contents` for **FreeText (2)**
and **Stamp (13)**, with the widget duplicate guard beside it, and its comment says why the other
subtypes stay out:

> ONLY THE PRINTING TYPES ARE ADDED. /Text (a sticky note) and the markup types … draw no text: their
> /Contents is a comment … Those stay out, so the 7 words a sticky note contributes on 600 stay
> invented - the true answer for that document until TxtWriter stops emitting comment bodies.

So `600_reviewed_invoice_with_annotations` still fails `t12_word_invention` by exactly the sticky
note's **30 characters** (`RateforHSN8536confirmedwithPO.`), and the only remaining door is the one
the comment names: stop the comment body reaching the `.txt`.

**Where that door is, precisely - and it is NOT the txt-only door it looks like.** `PdfToWord.java:956-966`
appends every `annotationRuns(pdPage)` run as a body paragraph with no subtype filter, and `TxtWriter`
walks the same `result.blocks`. `scope.py`'s METHOD_FORMAT maps `PdfToWord.writeTxt` to `txt`, which
makes that method look like the cheap place to do it. It is not: at HEAD `PdfToWord.writeTxt`
(`:10013-10015`) is one line, `TxtWriter.write(result, out)`, and it never sees a `PDPage`. The only
place that can tell a comment paragraph from a form-value paragraph is the loop that builds it, in
`PdfToWord.pageText()` - i.e. `PdfToWord.convert()`, scope **both**. So the change needs a field on
`Para`, set where the block is appended, and read by `TxtWriter`. Do **not** filter in
`annotationRuns` itself: it also removes the string from the `.docx`, where `50_annotation_text`
(`verify_google.py:1747-1756`) asks for it and `05_chars_extra` currently counts it - a trade that
cannot be settled without a Google render.

**What that costs, stated as the price of the only honest route:** scope `both` means `scope.py --prove`
must convert the whole corpus to `.docx` with the patched engine and byte-compare it against HEAD's
output to earn the "the .docx cannot move" claim (which it should earn: `DocxWriter` never reads the
new field). That is four corpus slices (~450 s measured this slot) on top of the `--force` `.txt`
re-convert. A slot with ~40 minutes of conversion budget can do it; this one had the diagnosis at the
end of its own conversion budget, not the start.

**What it is worth, honestly:** 1 document (`.txt` 209 → 210 of 214), and it costs a `--force`
re-convert of the whole corpus `.txt` plus a 214-document re-verify, because
`corpus-convert.py:136` excludes `TxtWriter.java` from the cache key
(`FINDINGS/TXT-CACHE-EXCLUDES-TXTWRITER-SO-A-TXT-FIX-MEASURES-AS-NOTHING-28NOV.md`; `--force` is the
documented answer). This slot had the diagnosis and not the 16 minutes of conversion, and an
unmeasured change is worth nothing, so it was not started.

## 3. The 8 page-count refusals are two signatures, and the obvious explanation is wrong

`benchmarks/gverify/*.json` at HEAD: 206 `ok`, **8 `page_count_refused`**, 50 clean of the 206. The
eight are unscorable — not failing, invisible to every number in the report.

| document | pages | want | the extra page carries |
|:--|--:|--:|:--|
| `05_round_company_seal_curved_text` | 2 | 1 | 0 words, 1 drawing, 29 images |
| `401_trifold_brochure` | 2 | 1 | 0 words, 1 drawing, 21 images |
| `60_page_border` | 2 | 1 | 0 words, 1 drawing, 16 images |
| `350_question_paper` | 2 | 1 | **1 word, 8 chars**, 1 drawing, 1 image |
| `itr-computation-with-slab-table` | 2 | 1 | 6 words, 39 chars, 6 drawings, 2 images |
| `041122-Account_Opening_Form` | 11 | 9 | 579 + 125 words |
| `Account_Opening_Form_Fillable_filled` | 11 | 9 | 579 + 125 words |
| `Prakashan_Print_Fidelity_Handbook` | 11 | 10 | 170 words, 851 chars |

Four of the eight add a page that holds **no text at all** — one drawing and 16-29 images. That looks
like a picture flowing past the page box, so I measured it, and it is not:

**Measured, from the built `.docx` (`wp:anchor` → `wp:positionV` + `wp:extent`, twips/12700 to pt,
page height from `w:pgSz`):**

| document | page h | largest anchored picture | offset | bottom | over the page |
|:--|--:|--:|--:|--:|--:|
| `05_round_company_seal_curved_text` | 841.9 | 177.6 | 551.2 | 728.8 | **−113.1 pt** |
| `60_page_border` | 841.9 | 796.3 | 22.8 | 819.1 | **−22.8 pt** |
| `401_trifold_brochure` | 595.3 | 595.3 | 0.0 | 595.3 | **−0.0 pt** |
| `350_question_paper` | 841.9 | — (one 7.5 × 0.01 in rule) | — | — | — |

Every picture's bottom is inside the page box, and every one is `behindDoc="1"` with
`relativeFrom="page"`. The overflow hypothesis is dead. `401_trifold_brochure` is the one case that is
even suspicious: a 280.6 × **595.3** pt picture on a **595.3** pt landscape page — exactly the page
height, bottom on the page's last point. If Google's importer rounds a page-height anchor up by one
layout unit, that is a second page with 0 words and 21 images, which is what the export shows. That is
a hypothesis, not a measurement, and it is testable in one Google round trip on one document.

The other four (2, 6, 579 and 170 words) are real text overflow and are a different defect.

## 4. What is true about the board at HEAD (read from the store, not from prose)

- 206 of 214 scored in Google, **50 clean**, 8 refused, 0 unmeasured on this engine.
- Failures by check: `18_displacement` 108, `60_text_column_right_edge` 59, `04_chars_missing` 54,
  `59_shape_anchor` 50, `45_char_accuracy` 33, `13_text_colours` 32.
- **31 documents fail exactly one check.** 19 of those fail `18_displacement` alone; 5 fail `60` alone;
  3 fail `47_margins` alone (`380_runbook_terminal_output`, `392_statistical_console_output`,
  `table-of-contents-dot-leaders`); 2 fail `59` alone; 1 `32_stroke_lines`; 1 `26_text_overlap`.
  That set of 31 is where "one document clean" is cheapest, and 12 of them are one check away from
  clean on a class that is not `18`.

## 5. Falsification, stated before the claim was made

| claim | what would prove it wrong | what I measured |
|:--|:--|:--|
| `59-C` as written is stale | a `_box_moved` at HEAD that compares extents or a centre tolerance | `verify_google.py:2494-2496` is a size-class count comparison; no extent, no centre |
| the `/Contents` instrument fix is unlanded | `/Contents` for FreeText/Stamp already in the source side | `verify_txt.py:735-760`, present at HEAD |
| the 4 zero-word extra pages are a picture overflowing the page | any picture whose `offset + height > page height` | worst case 22.8 pt **inside** the page; the only near miss is exactly on it |
| the engine in the tree is the one the tables describe | a fingerprint mismatch | `regress.py --check` PASS, `b030e6edde531cbf` built from HEAD |

## 6. What the next run should take

1. `401_trifold_brochure`'s page-height anchor — one Google round trip, one document, and if it moves
   the page count the same construct is worth checking on the other three zero-word refusals.
2. The `.txt` sticky-note door in §2 — 1 document, `--force` re-convert, no engine ambiguity.
3. Not `59-C` as written, and not the `18` cell-`w:before` branch.

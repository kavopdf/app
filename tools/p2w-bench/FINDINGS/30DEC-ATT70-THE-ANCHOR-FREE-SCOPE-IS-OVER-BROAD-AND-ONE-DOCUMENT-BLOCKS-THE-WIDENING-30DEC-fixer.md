# attempt 70 (30 Dec) — the box-exact arm's ANCHOR-FREE scope is over-broad; the widening is blocked by one document

Stage C, class `18_displacement`. Engine at HEAD `5ff76e96bfc1f1db` before and after. Nothing landed:
`regress.py --check` refused both builds on its displacement clause and the engine was reverted.

## 1. What was measured about the scope

`DocxWriter.write()` gates the box-exact arm and the Arial auto-box arm on

    !documentXml.contains("wp:anchor")

The comment says the scope exists because attempt 55 cost `312_affidavit_stamp_paper` its
`59_shape_anchor`. Measured this run on the 244 HEAD builds in `/scratch/work/p2w/out`:

| quantity | value |
|---|---:|
| documents carrying a `wp:anchor` | **228 of 244** |
| of those, every anchor `positionV relativeFrom="page"` | **228 of 228** |
| of those, any anchor carrying text (`<w:t>`/`<a:t>` inside the anchor) | **52** |
| of the 51 solo-18 documents, anchored but text-free | **49** |

`312_affidavit_stamp_paper` carries 32 anchors, 28 of them wps text boxes **with text**. The
predicate that excludes it is "an anchor carries text", not "an anchor exists": the old scope
excludes 176 documents for a property none of them has.

## 2. Build 1 — widened scope, both arms (engine 76a56d75f3257b35)

`!documentXml.contains("wp:anchor")` -> `!anchoredText(documentXml)` (new helper: true when any
`wp:anchor` block contains `<w:t>` / `<w:t ` / `<a:t>`).

- 9 of 244 `word/document.xml` moved: 415_inline_images, 600_reviewed_invoice_with_annotations,
  370_offer_letter, 405_sheet_music_lyrics, 315_gazette_notification, 360_restaurant_menu,
  316_contract_with_schedules, checkbox-blank-05, 365_recipe_card.
- LibreOffice, measured with `gverify.py --lo` on all 9: **checkbox-blank-05 42/42 -> 39/42**
  (lost 18_displacement, 47_margins, 59_shape_anchor); 600_reviewed_invoice 39/44 -> 40/44
  (+47_margins); the other 7 unchanged. The paragraphs that moved in checkbox-blank-05 are
  **Arial** (`w:line=240 auto` -> exact), i.e. the regression is the **Arial auto-box arm**
  (attempt 56's 2.2 pt lift), not the box-exact arm.

## 3. Build 2 — the Arial arm back to anchor-free, only the box-exact arm widened (a182817ab0ad7b9e)

- 6 of 244 moved: 370_offer_letter, 405_sheet_music_lyrics, 315_gazette_notification,
  360_restaurant_menu, 316_contract_with_schedules, 365_recipe_card.
- LibreOffice: all 6 unchanged (370 47/47, 405 42/42, 315 41/42, 360 39/42, 316 46/47, 365 41/42).
- Google (release `p2w-att70-anchtext-30dec`, suffix `att70anchtext30decA`), before -> after:

| document | checks | n_out | worst_dy |
|---|---|---:|---:|
| 405_sheet_music_lyrics | 37/42 -> **38/42** (+46_text_crossing_rule) | 27 -> 21 | 9.5 -> 8.8 |
| 316_contract_with_schedules | 46/47 -> 46/47 | 30 -> 19 | 34.3 -> 9.8 |
| 370_offer_letter | 46/47 -> 46/47 | 26 -> 24 | 15.8 -> 10.7 |
| 365_recipe_card | 41/42 -> 41/42 | 17 -> 16 | 17.4 -> 16.7 |
| 315_gazette_notification | 42/42 -> 42/42 (stays clean) | 0 -> 0 | 3.0 -> 3.3 |
| **360_restaurant_menu** | 39/42 -> 39/42 | **64 -> 65** | 93.0 -> 92.1 |

`regress.py --check` **REFUSED**: "360_restaurant_menu runs out 64 -> 65, worst 93.00 -> 92.10 pt
— a fidelity cost that buys a check is allowed; one that buys nothing is not."

## 4. Build 3 — the widened scope capped at <= 18 pt at both box-exact sites (ea419a578d227cdd)

360_restaurant_menu's one changed paragraph is a 24 pt DejaVuSerif Heading1 (sz 48, `w:line=240
auto`); 365_recipe_card's is a 20 pt one. The cap is applied at both `boxExactExactEm` (exact
branch) and `boxExactFace` (auto branch), and the anchor-free scope is left untouched.

- 6 of 244 moved: 364_event_ticket, 370_offer_letter, 405_sheet_music_lyrics,
  315_gazette_notification, 316_contract_with_schedules, 401_trifold_brochure.
- LibreOffice: all 6 unchanged.
- Google (release `p2w-att70-cap18-30dec`, suffix `att70cap18_30decA`):
  405 37/42 -> 38/42 again; 316 n_out 30 -> 19, worst 34.3 -> 9.8; 370 26 -> 24, worst 15.8 -> 10.7;
  **364_event_ticket n_out 18 -> 19, worst 14.4 -> 38.1** (38/42 -> 38/42, no check gained);
  401_trifold_brochure n_out 19 -> 19, worst 15.7 -> 36.0; 315 clean stays clean.
- `regress.py --check` **REFUSED** on 364_event_ticket (18 -> 19, no check gained).

## 5. What is left for the next run

The widening is real: 405_sheet_music_lyrics gains a Google check, 316 goes 30 -> 19 out-runs
(worst 34.3 -> 9.8) and 370 26 -> 24, with no LibreOffice movement at all. What blocks it is
**one** document per build:

- 360_restaurant_menu — a 24 pt DejaVuSerif Heading1 through the AUTO branch (`w:line=240 auto`),
  excluded by the <= 18 pt cap.
- 364_event_ticket — a 20 pt DejaVuSans Heading1 (sz 40) through the EXACT branch: HEAD writes
  `w:before=554 w:line=486 exact` and the widened build writes `w:before=1027 w:line=13 exact`
  (pitch 1040 preserved, the hairline moved from `w:line` to `w:before`). The cap at 18 pt did
  not stop it, so the `size` this site sees for that paragraph is NOT its 20 pt `w:sz` — that is
  the question to answer before the next build. 401_trifold_brochure is the same shape (sz 40,
  DejaVuSans, worst 15.7 -> 36.0 with n_out unchanged).

Do not rebuild the whole scope again: the measured next step is to find the `size` the exact
branch passes for a 20 pt DejaVuSans Heading1, and to exclude the display-heading documents
(364, 401) as the cap already excludes 360 and 365.

## 6. Numbers this run leaves

- Engine unchanged: `5ff76e96bfc1f1db`; corpus rebuilt at HEAD (244/244).
- Google clean 39 of 244, LibreOffice clean 76 of 244, refused 0/0, .txt 243 of 244 — no move.
- Attempt recorded in ATTEMPTS.json on `18_displacement` as `reverted`, moved 6, google 1.

## 7. Build 4 — exclude `w:txbxContent` (engine 1aa6357807196fee): 364 and 401 still move

Two sub-agents answered the open question differently and neither answer survives measurement:

- Sub-agent 1: the 20 pt DejaVuSans Heading1 goes through `DocxWriter.java:7938` (`flowFromBox`)
  -> `spacing()` plain exact branch, `size = 20.0f`, and `w:before=1027 w:line=13` is the form
  written when the ARM IS OFF (pitch 1040 = 1027 + 13 = 554 + 486 preserved). If that is right
  then HEAD's 554/486 for 364 means HEAD had the arm ON for 364, i.e. the widened predicate is
  not what changed it - the <= 18 pt CAP is (the cap fires at HEAD-eligible documents too).
- Sub-agent 2: `w:txbxContent` separates the keepers from the two losers - 405/316/370 carry 0,
  364 carries 1 and 401 carries 5.

Measured (build 4: `!documentXml.contains("w:txbxContent") && !anchoredText(documentXml)`, the
<= 18 pt cap at both box-exact sites, Arial arm back to anchor-free):

- 6 of 244 moved: 364_event_ticket, 370_offer_letter, 405_sheet_music_lyrics,
  315_gazette_notification, 316_contract_with_schedules, 401_trifold_brochure - **364 and 401
  still move**, so excluding `w:txbxContent` does not stop them.
- The cap is the thing that moves 364: build 2 (no cap) did not move it, builds 3 and 4 (cap) do.
  That is consistent with sub-agent 1: HEAD already writes 364 as 554/486 (the box-exact form),
  and the cap turns the arm off there, which costs the document its 18_displacement run
  (n_out 18 -> 19, worst 14.4 -> 38.1).

So the cap must NOT be applied to a document the HEAD predicate already admitted
(`!documentXml.contains("wp:anchor")`): the widened scope is the new set only. That is the
one-line change the next run should make - gate the cap on `!documentXml.contains("wp:anchor")`
evaluated on the same first-pass bytes as the HEAD predicate, not on `!anchorFreeDoc`.

Build 4 was reverted like builds 1-3. Engine is back at `5ff76e96bfc1f1db`, corpus 244/244
rebuilt at HEAD, stores restored to HEAD.

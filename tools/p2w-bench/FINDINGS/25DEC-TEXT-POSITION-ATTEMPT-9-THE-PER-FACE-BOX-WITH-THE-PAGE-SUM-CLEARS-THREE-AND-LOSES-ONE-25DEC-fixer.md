# 25 Dec — `defect-group-big:text-position`, attempt 9 of 10 — the per-face auto box WITH the page-sum term: 3 gained, 1 lost, 0 refusals

**Row:** `defect-group-big:text-position` (8 attempts at the start of this run -> 9).
**Outcome: REVERTED.** Three documents become clean in Google and one clean document stops being
clean, so the arm is refused by OWNERSHIP ("no document gets worse").

## The arm

The one thing attempt 6 said the per-face table still needed
(`24DEC-AUTOEM-KEYED-ON-THE-FACE-…`: "the rewrite abandons because its own page sum is taken from
`AUTO_LINE_EM`; the sum has to be taken with the same per-face constant it was written with").

* `DocxWriter.autoEmFor(face)` — a `-Dp2w.autoEmFace="Face=em,..."` table (empty by default).
* `spacing(...)` gains a `String face` overload; `boxTw = round(autoEmFor(face) * size * TWIPS_PER_PT)`.
* the four call sites pass the face (`firstFace(p.runs)`, `firstFace(b.runs)`, the cell's `face`,
  `cp.face`).
* `autoFaceDeficitTw(pg)` added to `autoTw` at the page loop (`int autoTw = spacingTw(pg) +
  autoFaceDeficitTw(pg);`) so the abandon test compares like with like.

Arm props: `-Dp2w.autoEmFace=DejaVuSerif=1.2002,Courier New=1.1328` (the typo boxes measured on
20 Dec: DejaVu Serif 1.2002, Courier New 1.1328, Arial 1.15 = the tree's constant).

## Measured

* No property: byte-identical to the product on 3 checked documents (310, 313, legal-pleading-us-01).
* Corpus with the arm (variant-convert + corpus-convert --ensure, engine `5aecd97c0d2ca269`):
  **30 of 244 word/document.xml moved**.
* Google, all 30 measured through `gcheck.py` (release `p2w-autoemface-25dec`, suffix
  `autoemface25dec`), against the committed HEAD records:

      gained clean (3):  310_court_judgment 41/42 -> 42/42
                         313_power_of_attorney 41/42 -> 42/42
                         321_auditors_report 41/42 -> 42/42
      lost clean (1):    315_gazette_notification 42/42 -> 41/42
      lost a check (2):  303_discharge_summary 46/47 -> 45/47
                         312_affidavit_stamp_paper 37/42 -> 36/42
      gained a check (2): 352_certificate_ornate_border 37 -> 38, 371_experience_certificate 36 -> 37,
                         405_sheet_music_lyrics 37 -> 38
      page-count refusals: 0 of 30

So the page-sum term did what attempt 6 said it would — attempt 6's 5 page-count refusals are gone
(0 of 30 here) — and the 3 gains are the same 3. What it does not do is keep
`315_gazette_notification` clean: that document is DejaVuSerif 28 + DejaVuSans 9 and loses a check.

**Narrowing does not rescue it.** All three gained documents are pure DejaVuSerif (30/30/34 runs);
315 is also DejaVuSerif (28 runs). Dropping the Courier New entry would change nothing for 315.
A document-level "one face only" scope would keep 3 and lose 0, but it is a scope fitted to the one
document that fails, not a rule the mechanism gives.

## Reverted

Engine source restored, rebuilt, corpus reconverted at HEAD, the 30 re-measured at HEAD.

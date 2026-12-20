# Why nothing moved: no document became clean this run

**Stage B** (google refusals 0 of 244, libreoffice 0 of 244, pending 185). One row worked:
`regression:06_rect_paid_stamp_red_transparent`, attempt 4 of 5 — and it was an ARM, not a reading:
a real engine change, built, converted, and rendered in Google on every document it touched.

It moved nothing because **the arm was refuted by measurement and reverted in the same run**:

* `p2w.lineFloor=1` (floor a floored auto line box at one em, `DocxWriter.java:412` — the 20 Dec
  finding's section 5c, verbatim) changed the bytes of **63 of the 68** documents that carry a floored
  line.
* All 63 were rendered in Google through the real Drive loop (`gcheck.py` against release
  `p2w-arm-linefloor-20dec-fixer`, 63 assets, instrument `gverify.collect()`).
* **9 documents lost a check**, **11 were REFUSED** (page count changed — they are page-count clean
  today), 6 gained a check, 37 were unchanged.

Two rules refuse that, and neither admits a trade: hard rule 4d (19 Dec — no document gets worse on
any check, ever) and the final order's stage A (a refusal means the page the user opens is the wrong
number of pages; refusals are 0 today and this arm makes them 11). So the change came out: the engine
was rebuilt to `52aee07e3fb0f26f`, the corpus re-converted (244), `regress.py --check` prints **PASS**,
and the tree was pushed.

**What this run bought is a third refutation of the same lever.** The 15 Dec variant (the floored line
as a full line) cleared 3 LO refusals and made 6 Google ones; the 16 Dec variant (the floor's unit
corrected from twips to 240ths) improved 9 and worsened 2; this one is 9 worse / 11 refused / 6 better.
Three variants, three trades — the record is in
`FINDINGS/20DEC-06_rect_paid_stamp_red_transparent-THE-FLOORED-LINE-BOX-ARM-IS-REFUTED-9-WORSE-11-REFUSED-20DEC-fixer.md`
section 7, which a fourth run must read before building a fourth variant.

**The one thing that would have changed the answer**: measuring the 63 in Google is what made this a
refutation instead of a "probably fine" patch. A run that had landed it on the row-1 hand-edit evidence
(37/42 → 39/42) would have put 11 refusals and 9 worse documents into the corpus.

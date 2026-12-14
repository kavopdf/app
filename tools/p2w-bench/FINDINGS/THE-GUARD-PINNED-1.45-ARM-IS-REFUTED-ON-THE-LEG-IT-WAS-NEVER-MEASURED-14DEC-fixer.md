# THE GUARD-PINNED 1.45 ARM IS REFUTED ON THE LEG IT WAS NEVER MEASURED ON

**14 Dec 2026, fixer slot, engine `ee5a5b45773ee07f` at HEAD. One arm applied, built, measured on
all 244 through Drive, compared against HEAD, REVERTED. Nothing landed. Google refused 15 -> 13
and 73 of 244 documents got worse on the 42-check Google leg.**

This closes the instruction the 13 Dec relay left in `BLOCKERS.md` ("apply
`PATCHES/auto-box-1.45-guard-pinned.patch`, expect Google 18, LO 6"). That instruction is now
wrong and is corrected in `BLOCKERS.md` by the same commit as this file.

---

## 1. What was applied

`PATCHES/auto-box-1.45-guard-pinned.patch`, unmodified, `git apply --check` clean at offsets 0-135.
Two pieces:

* `AUTO_LINE_EM` default 1.15 -> 1.45;
* the rewrite-abandon guard's discriminator moved to its own constant `GUARD_BOX_EM` (1.15), so
  raising the box can no longer make the guard read a correct rewrite as "paid nothing";
* plus the media/shape/anchor state restore in the abandon branch that the patch also carries.

Built clean (`build-engine.sh`, 8 s). Corpus converted in 93 s on engine `0eab45bb26c720ff`.

## 2. The change reproduces exactly

`word/document.xml` hashed against a HEAD build of the same corpus:

    185 of 244 documents changed

which is the same 185 the 13 Dec relay recorded. The arm is reproducible; the disagreement is not
about the bytes.

## 3. The Google page count, measured on all 244 through Drive

244 renders (`gpage.py`, fresh suffixes `g145a`/`g145b`/`g145c`, each upload under its own name,
every Drive copy deleted afterwards), page count read off Google's own PDF export and compared with
the source PDF's page count:

    Google refused   15 -> 13

| document | HEAD render | arm render | source | |
|---|---:|---:|---:|---|
| `363_warranty_card` | 2 | **1** | 1 | CLEARED |
| `59_landscape_mixed_portrait` | 3 | **2** | 2 | CLEARED |
| `041122-Account_Opening_Form` | 14 | 12 | 9 | still refused, closer |
| `Account_Opening_Form_Fillable_filled` | 14 | 12 | 9 | still refused, closer |
| `Prakashan_Print_Fidelity_Handbook` | 19 | 13 | 10 | still refused, closer |
| the other 10 refusals | unchanged | unchanged | | still refused |

**0 documents moved from correct to refused on page count.** That number is solid: all 244 renders
were read, and the 231 non-refused documents render at their source page count.

## 4. The leg nobody measured: the 42 checks

`gvbatch.py --renders <244 Google exports> --engine 0eab45bb26c720ff`, then every record's `failed`
list diffed against the committed HEAD store (`git show HEAD:benchmarks/gverify/<name>.json`), over
the 229 documents that carry a check list on both sides:

    worse   73
    same   143
    better  13

The rises are the ones the construct predicts - the page is written with a 1.45 em line box instead
of 1.15, so every line is taller and every vertical position moves. The three checks that appear on
almost every rising document are `23_line_pitch`, `18_displacement` and `59_shape_anchor`; the
per-check totals over all 73 were not tabulated before the arm's store was restored to HEAD, and
this file does not carry a count it did not take.

Worst movers, HEAD failed-count -> arm failed-count:

| document | HEAD | arm | checks that rose |
|---|---:|---:|---|
| `checkbox-mixed-07` | 1 | 4 | 23_line_pitch, 43_within_10pt_x, 47_margins |
| `11_stamp_with_signature_image` | 5 | 8 | 18_displacement, 23_line_pitch, 59_shape_anchor |
| `43_red_stamp_over_black_text` | 4 | 7 | 18_displacement, 23_line_pitch, 59_shape_anchor |
| `371_experience_certificate` | 6 | 8 | 23_line_pitch, 60_text_column_right_edge |
| `352_certificate_ornate_border` | 5 | 7 | 59_shape_anchor, 60_text_column_right_edge |
| `newsletter-3col-header-footer` | 2 | 4 | 23_line_pitch, 59_shape_anchor |
| `eq-fraction-03` | 9 | 10 | 46_text_crossing_rule |
| `script-tamil-01` | 8 | 9 | 43_within_10pt_x |

The clean count reads **13 -> 0**: not one document passes every check offered under this arm.

## 5. The control that makes the refutation trustworthy

A diff of two stores is only evidence if the instrument agrees with itself. Four HEAD `document.xml`
files were re-exported through Drive in this pod under fresh names and re-scored with the same
`verify_google.py`, then compared with the committed store:

| document | re-scored in this pod | committed store | |
|---|---|---|---|
| `newsletter-3col-header-footer` | 2: 18_displacement, 26_text_overlap | identical | SAME |
| `checkbox-mixed-07` | 1: 18_displacement | identical | SAME |
| `11_stamp_with_signature_image` | 5: 04_chars_missing, 13_text_colours, 17_matched_runs, 35_rotation, 45_char_accuracy | identical | SAME |
| `363_warranty_card` | 6: 01_page_count + 5 | store row is a refusal, no list | expected |

Three of three reproduce to the check name. So the 73 rises are the arm, not the instrument.

## 6. What this refutes, and what it does not

**Refuted.** "Guard-pinned 1.45 clears 2 Google and 1 LibreOffice refusal with nothing worse"
(`FINDINGS/GUARD-PINNED-1.45-CLEARS-2-GOOGLE-1-LO-13DEC-relay.md`, `BLOCKERS.md` 13 Dec 02:20).
The 13 Dec measurement was **Google page count + LibreOffice `share@5`**, and it never scored the
42-check Google leg. Measured on that leg, the arm costs 73 documents and 13 clean documents to
clear 2 refusals. The page-count half of the 13 Dec number is right; the "nothing worse" half is a
statement about a leg that was not measured.

**Not measured, and not needed.** The LibreOffice leg was not re-measured this run. Google is the
primary renderer and it refutes the arm on its own, so a LO number would not change the decision.

**Not refuted.** `AUTO_LINE_EM = 1.45` as a value. What is refuted is applying it to every page at
once. The two documents it clears are cleared by the *box*, and the 73 it costs are paid by the
*same box* on pages that did not need it. A scoped form would have to discriminate those pages, and
§5 of `FINDINGS/THE-OVERRUN-IS-EXACT-ON-ONE-PAGE-AND-COSTS-FOUR-ON-THE-REST-13DEC-relay.md` already
records that no separator found so far splits them with a margin worth a rule.

## 7. Where the class stands after this run

    Google refused      15   (was 20 on 13 Dec, 16 this morning)
    LibreOffice refused  6
    Google clean        13 of 244
    LibreOffice clean   66 of 229 measured pairs

`page-count:363_warranty_card` reaches 5 of 5 attempts and is SKIPPED by the rule. It is not fixed:
the only arm that clears its page count costs 73 documents elsewhere.

## 8. The next thing to try, stated as a test

Not another blanket box. The one unmeasured lever the inventory names and nobody has run is the
**row-height construct**: what Google charges a cell line box written `w:line="9" lineRule="exact"`.
`probe-rowpitch.py`, `probe-trheight.py` and `probe-cellbox.py --google` all exist and none has a
number in the repo. Ten of the 13 remaining refusals are documents whose surplus sheet carries
between 13 and 442 pt of text, i.e. they are over by a row or two, not by a line box.

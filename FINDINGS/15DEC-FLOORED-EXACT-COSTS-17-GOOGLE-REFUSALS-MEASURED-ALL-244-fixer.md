# The floored box declared `exact` costs 17 Google refusals — measured on all 244, not on six

**15 Dec 2026 · fixer slot (claim 00:55 IST) · STAGE A · `[page-count]` rows · engine in tree
`ee5a5b45773ee07f` (arm built as `4697bf80f0f0c3d0`, reverted, nothing landed)**

## The numbers this run started on, read from the tools

```
gverify.py --report : 244 verified | 13 pass every check offered | 216 fail at least one | 15 refused (page count)
                      on the engine in the tree (ee5a5b45773ee07f): google 244 of 244, libreoffice 244 of 244
                      refused (page count), both gates: google 15 of 244, libreoffice 6 of 244
gverify.py --matrix : LibreOffice 68 of 229 pass every check | Google 13 of 229
pending.py          : PENDING (230) - 220 closeable by a patch, 11 blocked on a Google measurement
classpick.py        : refused, PENDING FIRST
```

Both refusal counts are above zero, so STAGE A is the only work and `[page-count]` the only row.

## What was in hand, and why it looked like the best unlanded arm in the repository

`FINDINGS/14DEC-FLOORED-BOX-DECLARED-EXACT-CLOSES-4-LO-AND-1-GOOGLE-MEASURED-NOT-LANDED-relay.md`
built this arm on 14 Dec and measured it on **6 of the 15** Google-refused documents and 6
LibreOffice rows. It found LibreOffice refusals **6 → 2**, Google `newspaper-2col-fullwidth-headline`
**2 → 1**, and "nothing got worse in Google on the six measured". It reverted only because
`regress.py --check` would not accept a 77-document blast radius measured on a sample. Its own
closing line was: *"Land this arm, and it needs only the measurement it does not have: the
full-corpus LibreOffice leg … and the Google page count on the 77 changed documents."*

This run took that measurement. The arm does not survive it.

## The arm

`DocxWriter.spacing()`'s auto branch floors a paragraph whose pitch is under one line box, and wrote
the floored value under `w:lineRule="auto"`, where `w:line` is **240ths of a line**, not twips:

```java
int lineOut = 240;
if (b < 0) { lineOut = (int) Math.max(1L, (long) beforeTw + lineTw); b = 0; autoFloorHits++; }
return "... w:line=\"" + lineOut + "\" w:lineRule=\"auto\"/>";
```

The floored value is the pitch **in twips**, so 13 twips was declared as 13/240 of a line. The arm
declares the floored box `exact`, where the same number is twips again, and leaves the non-floored
box at `auto`:

```java
int lineOut = 240;
boolean floored = false;
if (b < 0) { lineOut = (int) Math.max(1L, (long) beforeTw + lineTw); b = 0; floored = true; autoFloorHits++; }
return "... w:line=\"" + lineOut + "\" w:lineRule=\"" + (floored ? "exact" : "auto") + "\"/>";
```

Built clean (`build-engine.sh`, 7 s). Arm engine `4697bf80f0f0c3d0`.

## The LibreOffice leg — reproduced exactly, on this engine

`gverify.collect_lo` equivalent run locally (soffice → PDF → page count against the source), the six
refused documents, arm against the store's HEAD row:

| document | source | HEAD pages | arm pages | |
|---|---:|---:|---:|---|
| `78_mixed_english_devanagari_line` | 1 | 2 refused | **1** | **CLEARED** |
| `legal-indian-court-03` | 2 | 3 refused | **2** | **CLEARED** |
| `script-tamil-01` | 1 | 2 refused | **1** | **CLEARED** |
| `newspaper-2col-fullwidth-headline` | 1 | 2 refused | **1** | **CLEARED** |
| `041122-Account_Opening_Form` | 9 | 10 refused | 10 refused | unchanged |
| `Account_Opening_Form_Fillable_filled` | 9 | 10 refused | 10 refused | unchanged |

**LibreOffice refusals 6 → 2.** The 14 Dec number reproduces to the page.

## The Google leg — all 244 documents, through Drive, this engine, unique names

Every one of the 244 `.docx` was uploaded from a release asset built by this arm
(`p2w-floorx-15dec`), converted to a Google Doc, exported to PDF and counted against its source.
244 of 244 measured, 0 unmeasured.

**Google refusals 15 → 31.** One document cleared; **seventeen became refused that were not refused
before**:

| cleared | | newly refused | | |
|---|---|---|---|---|
| `newspaper-2col-fullwidth-headline` | 2 → 1 | `12_stamp_across_page_break` | 4 pages for 2 | |
| | | `350_question_paper` | 2 for 1 | |
| | | `353_admit_card` | 2 for 1 | |
| | | `382_architecture_diagram` | 2 for 1 | |
| | | `78_mixed_english_devanagari_line` | 2 for 1 | |
| | | `bank-statement-horizontal-rules-only` | 2 for 1 | |
| | | `eq-fraction-03` | 2 for 1 | |
| | | `eq-mixed-06` | 2 for 1 | |
| | | `gst-invoice-3line-items` | 2 for 1 | |
| | | `legal-indian-court-03` | 3 for 2 | |
| | | `legal-pleading-us-01` | 3 for 2 | |
| | | `legal-pleading-us-02` | 3 for 2 | |
| | | `newsletter-3col-header-footer` | 2 for 1 | |
| | | `payslip-label-left-amount-right` | 2 for 1 | |
| | | `script-tamil-01` | 2 for 1 | |
| | | `table-of-contents-dot-leaders` | 2 for 1 | |
| | | `text-held-twice-shadow-text` | 2 for 1 | |

The 15 documents that were already refused stay refused; two of them got worse
(`041122-Account_Opening_Form` 12 → 13, `Account_Opening_Form_Fillable_filled` 12 → 13).

## Why the 14 Dec sample looked safe, and the mechanism the sample could not see

The 14 Dec finding concluded that *"Google ignores `exact` and lays its own line height either
way"*, so the arm could move LibreOffice without moving Google. **That sentence is false, and the
full corpus proves it.**

Google does honour a small `w:line` under `lineRule="auto"`: 13/240 of a line is a very short
paragraph, and Google lays it short. Declaring the same box `exact` does not give Google a short
paragraph — it gives it no declaration at all, because Google does not implement `exact`, so it
falls back to a full line box of its own. **The floored paragraph gets taller in Google by exactly
the amount it gets shorter in LibreOffice.**

That is the whole trade, and it is a per-paragraph cost that compounds down the page — which is why
17 documents cross a page boundary and only one crosses back.

The three LibreOffice-only refusals pay it hardest: `78_mixed_english_devanagari_line`,
`legal-indian-court-03` and `script-tamil-01` are documents Google renders correctly **today**, and
the arm refuses all three. A change that buys 4 LibreOffice refusals with 17 Google ones is the
trade `OWNERSHIP.md` §4 forbids in one line: *"a change that clears LO and adds Google ones is not
a fix."*

## Verdict

**Reverted, nothing committed to the engine.** `git checkout -- DocxWriter.java`, rebuilt, corpus
re-converted, `.stamp` back on `ee5a5b45773ee07f`, `regress.py --check` PASS on the full corpus.

`page-count-lo` and `page-count` rows this refutes: the floored-box-as-`exact` arm is now closed at
document-wide scope on all 244, not sampled.

## What this row now knows that it did not

1. **The floored box is not a LibreOffice-only lever.** It is a straight trade of one LibreOffice
   line against one Google line, per floored paragraph, and Google has 17 documents' worth of
   margin to lose and LibreOffice has 4.
2. **A six-document Google sample cannot decide this class.** The sample was drawn from the 15
   documents already refused, and every one of the 17 new refusals is a document that was **clean**
   — outside the population the sample looked at. A refusal-count arm must be measured on the
   documents that are *clean today*, because that is the population that can be lost.
3. **The 42-check instrument is not needed to refute a page-count arm.** A page count needs the
   upload, the convert and the export, and nothing else: 244 documents measured in four calls of
   ≤285 s at `--jobs 12`, ~3.2 s a document, against the ~50 s a document the 14 Dec finding
   quoted for the four-call `gpage.py` shape. The Google leg is affordable; it was the instrument's
   concurrency and its chunking that made it look otherwise.

## What would overturn this

A Google render that lays a floored `exact` paragraph at the same height it lays the floored `auto`
one — i.e. a document where the floored paragraphs do not change Google's page count at all. None of
the 17 newly refused documents has that shape, and any future arm of this family must be measured on
the 229 documents that are clean today, not on the 15 that are refused.

## Proving the mechanism, not just the correlation

The claim above is that the newly refused documents are refused **because** they carry floored
paragraphs. Checked directly against the `.docx` in the tree (`w:line="N" w:lineRule="auto"` with
`N != 240` — the construct the arm rewrites as `exact`):

| document | `auto` boxes | floored | | document | `auto` boxes | floored |
|---|---:|---:|---|---|---:|---:|
| `12_stamp_across_page_break` | 42 | 3 | | `legal-indian-court-03` | 96 | 24 |
| `350_question_paper` | 70 | 35 | | `legal-pleading-us-01` | 106 | 9 |
| `353_admit_card` | 21 | 5 | | `legal-pleading-us-02` | 69 | 19 |
| `382_architecture_diagram` | 23 | 13 | | `newsletter-3col-header-footer` | 103 | 33 |
| `78_mixed_english_devanagari_line` | 31 | 10 | | `payslip-label-left-amount-right` | 7 | 2 |
| `bank-statement-horizontal-rules-only` | 56 | 19 | | `script-tamil-01` | 41 | 25 |
| `eq-fraction-03` | 56 | 42 | | `table-of-contents-dot-leaders` | 54 | 31 |
| `eq-mixed-06` | 65 | 54 | | `text-held-twice-shadow-text` | 17 | 3 |
| `gst-invoice-3line-items` | 16 | 4 | | | | |

**17 of 17 carry at least one floored box. None of them is a document the arm could not reach.** So
the refusal is not a rendering accident on a document the change never touched; every one of the
seventeen has the construct the arm rewrites.

**The magnitude is not fully explained for one document, and that is recorded rather than smoothed
over.** `12_stamp_across_page_break` goes 2 pages → **4** on three floored boxes, and three extra
line boxes cannot add two sheets on their own. The plausible reading is a cascade — a page that was
exactly full loses one line to the next sheet, which was also full — but it was not measured, and a
future run should measure that document's page fill before quoting this finding as a complete
account of the arm's damage. Everything else is consistent with one line per floored box.

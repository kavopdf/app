# Surplus-sheet census of the 15 Google page-count refusals

**What this is.** One row per document that `benchmarks/gverify/*.json` records as `page_count_refused`
(a render at more pages than its source), with the LibreOffice verdict joined from
`benchmarks/gverify-lo/*.json`, and one verdict on what the surplus sheet carries: **(a) empty**,
**(b) real content**, or **(c) not established from the repository**.

**How it was produced.** Repository cloned read-only at `--depth 1` of `kavopdf/app` into
`/scratch/work/CS`. Nothing was built, converted, uploaded, edited or pushed. Every page count below is
read out of the JSON store; every census value is quoted from the file that records it. No count, page
number or census value in this document was estimated.

**Which store.** The current verdicts are on engine `ee5a5b45773ee07f` (`benchmarks/gverify/*.json`,
`benchmarks/gverify-lo/*.json`, 244 records each). Two older censuses are quoted where they are the only
record of a surplus page's contents, and each is labelled with its engine/date because it was taken on a
different build and therefore describes a different render.

**Convention for the verdicts.** A row is **(a)** when a recorded census shows the surplus sheet carries
no body content — the counts are quoted. A row is **(b)** when the repository names or counts the content
(words, characters, or the body element itself). A row is **(c)** when the only recorded quantity is an
aggregate height of text ink with no count and no naming of what the ink is — those rows are *not* claims
that the sheet is empty, and each says what would settle it.

---

## 1. The table — 15 documents refused in Google

`src` = source PDF pages (`want` in the JSON), `G` = Google pages (`pages`), `LO` = LibreOffice pages
(`checks.01_page_count.render`). A **LO** figure in bold is a LibreOffice refusal as well
(`gverify-lo/<name>.json` → `"status": "page_count_refused"`).

| # | Document | src | G | LO | Verdict | Evidence used |
|--:|:--|--:|--:|--:|:--|:--|
| 1 | `041122-Account_Opening_Form` | 9 | 12 | **10** | **(b) real content** | `benchmarks/gverify/041122-Account_Opening_Form.json` → `extra_pages`: page 10 `words 143, chars 624, drawings 5, images 0`; page 11 `words 125, chars 259, drawings 142, images 665`; page 12 `words 0, chars 0, drawings 1, images 15`. Two of the three surplus sheets carry body text; the third carries no words and 15 images. |
| 2 | `300_prescription_rx` | 1 | 2 | 1 | **(b) real content** | `FINDINGS/REFUSALS-SEPARATE-INTO-TWO-MECHANISMS-AND-401S-SURPLUS-IS-EMPTY-13DEC-relay.md`: "Google puts its 2-line disclaimer (31.9 pt) on sheet 2" — `surplus 31.9`. |
| 3 | `330_cad_drawing_sheet` | 1 | 2 | 1 | **(b) real content** | `FINDINGS/WHY-GOOGLE-BREAKS-EARLY-341-330-401-12DEC-geneA-01-fixer.md`: "only 2 of its 8 rows fit and the remaining 6 (17 words) spill past the 8.8 pt left below the last rule at 586.5 pt"; 13DEC map `surplus 132.2`. |
| 4 | `363_warranty_card` | 1 | 2 | 1 | **(b) real content** | `FINDINGS/AUTO-BOX-RAISE-TRADES-2-FOR-11-12DEC-relay.md`: "The surplus is 16 words on Google's page 2 - an overflow, not a break"; 13DEC map `surplus 442.2`. |
| 5 | `401_trifold_brochure` | 1 | 2 | 1 | **(a) EMPTY** | `tools/p2w-bench/FINDINGS/PAGECOUNT-MISMATCH-30NOV.md`: "gverify `extra_pages` = `{"words":0,"chars":0,"drawings":1,"images":21}`" and "Google's page 2 carries **21 of the document's 26 anchored drawings with zero words**". Corroborated on the 13 Dec render by `tools/p2w-bench/FINDINGS/401-SURPLUS-SHEET-IS-EMPTY-AND-NOT-THE-TAIL-PARAGRAPH-13DEC-fixer.md`: page 2 carries "**nothing** — 0 characters, 1 block, a 0.5 pt wide mark at x 0.0, y 0.5-1.1 pt", and the 13DEC map's `surplus 0.0` pt. |
| 6 | `59_landscape_mixed_portrait` | 2 | 3 | 2 | **(a) EMPTY of body — a counter, not content** | `FINDINGS/THE-AUTO-CONSTRUCT-WAS-NOT-SCOPED-TO-THE-PAGE-11DEC-relay.md`: "The surplus sheet carries no body: its 14 words are `SVIT · Civil · Engineering · • · Site · visit · report · • · Page · 2 · (landscape) · Page · 2` — the landscape page's **running header**, placed alone at the very top of sheet 3." The only words on the sheet are the running header, which is itself a page counter ("Page · 2"). 13DEC map `surplus 13.4`. |
| 7 | `Account_Opening_Form_Fillable_filled` | 9 | 12 | **10** | **(b) real content** | `benchmarks/gverify/Account_Opening_Form_Fillable_filled.json` → `extra_pages`: page 10 `words 143, chars 624, drawings 5, images 0`; page 11 `words 125, chars 259, drawings 142, images 665`; page 12 `words 0, chars 0, drawings 1, images 15` (the filled variant of row 1; identical census). |
| 8 | `Prakashan_Print_Fidelity_Handbook` | 10 | 13 | 10 | **(b) real content** | `benchmarks/gverify/Prakashan_Print_Fidelity_Handbook.json` → `extra_pages`: page 11 `words 365, chars 1721, drawings 14, images 11`; page 12 `words 151, chars 735, drawings 25, images 19`; page 13 `words 19, chars 117, drawings 10, images 22`. `THE-THREE-BIG-FORMS-ARE-PLUS-THREE-NOT-PLUS-FIVE-AND-IT-IS-0-3PT-PER-BOX-DRIFT-14DEC-agent.md`: "the surplus sheet carries **46.4 pt**" of "real 8 pt body/foot text". |
| 9 | `bus-timetable-station-left-times-right` | 1 | 2 | 1 | **(c) NOT ESTABLISHED** | Only an aggregate is recorded: 13DEC map `surplus 114.4` pt of text ink (`Gtot 956.4` vs `LOtot 686.8`). No words/characters/drawings/images count and no naming of the content exists for this document. `tools/p2w-bench/FINDINGS/SURPLUS-SHEET-CENSUS-THE-NEWSPAPER-ROW-IS-11667-TWIPS-AND-CANNOT-SPLIT-15DEC-subagent.md` measured only the **LibreOffice** render (1 page = source 1 page) and states "there is no locally reproduced second page to attribute". |
| 10 | `eq-matrix-05` | 1 | 2 | 1 | **(b) real content** | `FINDINGS/REFUSALS-SEPARATE-INTO-TWO-MECHANISMS-AND-401S-SURPLUS-IS-EMPTY-13DEC-relay.md`: "on `eq-matrix-05` Google lays 1035.8 pt of text where LibreOffice lays 496.6 — 2.09x, and the surplus page holds 193.8 pt of the equation matrix". |
| 11 | `itr-computation-with-slab-table` | 1 | 2 | 1 | **(b) real content** | `tools/p2w-bench/FINDINGS/PAGECOUNT-MISMATCH-30NOV.md`: "gverify `extra_pages` = `{"words":6,"chars":39,"drawings":6,"images":2}`"; `FINDINGS/THE-PINNED-GROWTH-IN-THE-LADDER-CLEARS-ONE-AND-COSTS-TWELVE-12DEC-relay.md`: "on `itr` the squeeze returned five of the eight lines that had spilled". 13DEC map `surplus 107.6`. |
| 12 | `newspaper-2col-fullwidth-headline` | 1 | 2 | **2** | **(b) real content** | `tools/p2w-bench/FINDINGS/SURPLUS-SHEET-CENSUS-THE-NEWSPAPER-ROW-IS-11667-TWIPS-AND-CANNOT-SPLIT-15DEC-subagent.md`: "**What the surplus sheet actually carries: the entire two-column article body.** Page 1 holds only the masthead, kicker, headline, standfirst, byline, photo and its caption (7 text blocks, content ending at y = 350.50 pt); page 2 holds all **51 body paragraphs** (27 in the left cell, 24 in the right cell, rendering as 8 text blocks) plus the repeated static footer." |
| 13 | `price-list-2col-dense-right-aligned` | 1 | 2 | 1 | **(c) NOT ESTABLISHED** | Only an aggregate is recorded: 13DEC map `surplus 135.9` pt of text ink. No count of words/drawings/images and no naming of the content. |
| 14 | `price-list-right-aligned-amounts` | 1 | 2 | 1 | **(c) NOT ESTABLISHED** | Only an aggregate is recorded: 13DEC map `surplus 199.0` pt of text ink. The surplus-sheet census sub-agent measured this document too, but only its **LibreOffice** render, which is 1 page = source 1 page, and wrote "The surplus is **Google-only**; no mechanism is named" (`SURPLUS-SHEET-CENSUS-…-15DEC-subagent.md`, verdict 2). |
| 15 | `script-devanagari-heavy-08` | 1 | 2 | 1 | **(b) real content** | `tools/p2w-bench/FINDINGS/401-SURPLUS-SHEET-IS-EMPTY-AND-NOT-THE-TAIL-PARAGRAPH-13DEC-fixer.md`: page 2 carries "**one line** — 73 characters, the exercise line `अभ्यास: उपर्युक्त शब्दोंं को तीन बार लिखिए…`". |

**Tally: (a) 2, (b) 10, (c) 3.**

Sources for the `surplus` figures quoted above: `FINDINGS/REFUSALS-SEPARATE-INTO-TWO-MECHANISMS-AND-401S-SURPLUS-IS-EMPTY-13DEC-relay.md`
(the `tools/p2w-bench/refusal-map.py` map, 16 rows, engine `a8562a56bb5e7cb3`), whose `surplus` column is
the height of **text ink on the surplus page** — it establishes that a sheet is not empty, not what the
sheet says.

---

## 2. Three questions, answered from the files

**1. How many of the Google refusals are the SAME document also refused in LibreOffice?**

**3 of 15.** `benchmarks/gverify-lo/*.json` carries `"status": "page_count_refused"` on exactly 6 of its
244 records — `041122-Account_Opening_Form` (src 9, render 10), `Account_Opening_Form_Fillable_filled`
(src 9, render 10), `newspaper-2col-fullwidth-headline` (src 1, render 2), plus `78_mixed_english_devanagari_line`
(src 1, render 2), `legal-indian-court-03` (src 2, render 3) and `script-tamil-01` (src 1, render 2). The
first three are Google refusals; the last three are not (all three are `"status": "ok"` in
`benchmarks/gverify`). So the overlap is 3, and 12 of the 15 Google refusals are **Google-only** — the
surplus sheet exists in Google's render and in no other renderer's.

**2. Of the Google-only refusals, how many have any surplus-page census recorded at all?**

**1 of 12 has the store's own census; 9 of 12 have some recorded statement of what the surplus page
carries.** In `benchmarks/gverify/*.json`, `extra_pages` exists on only three records in the whole store —
the two `Account_Opening_Form` variants (which are LO-refused, i.e. not in this population) and
`Prakashan_Print_Fidelity_Handbook`. The `superseded` block carried by 12 of the 15 has **no**
`extra_pages` key, and the three records without a `superseded` block have no census either (checked on
all 15). Counting the FINDINGS record as well, 9 of the 12 Google-only
refusals have a statement of content: `300_prescription_rx` (2-line disclaimer), `330_cad_drawing_sheet`
(6 rows, 17 words), `363_warranty_card` (16 words), `401_trifold_brochure` (0 words / 0 chars / 1 drawing
/ 21 images), `59_landscape_mixed_portrait` (14 words, quoted), `Prakashan_Print_Fidelity_Handbook`
(words/chars/drawings/images per page), `eq-matrix-05` (193.8 pt of the equation matrix),
`itr-computation-with-slab-table` (6 words / 39 chars / 6 drawings / 2 images), `script-devanagari-heavy-08`
(one line, 73 chars). The remaining **3 — `bus-timetable-station-left-times-right`,
`price-list-2col-dense-right-aligned`, `price-list-right-aligned-amounts` — have only a pt-of-ink figure**
(114.4 / 135.9 / 199.0) and no census of what the ink is.

**3. Which of them have a source page count of 1 (the population where a single extra sheet is the whole
defect)?**

**10 of the 12 Google-only refusals, and 11 of all 15.** `want` = 1 for `300_prescription_rx`,
`330_cad_drawing_sheet`, `363_warranty_card`, `401_trifold_brochure`,
`bus-timetable-station-left-times-right`, `eq-matrix-05`, `itr-computation-with-slab-table`,
`price-list-2col-dense-right-aligned`, `price-list-right-aligned-amounts`, `script-devanagari-heavy-08`
— and, outside the Google-only population, `newspaper-2col-fullwidth-headline` (also LO-refused). The two
Google-only refusals that are not single-sheet are `59_landscape_mixed_portrait` (`want` 2, `pages` 3 —
one extra sheet on a 2-sheet source) and `Prakashan_Print_Fidelity_Handbook` (`want` 10, `pages` 13). The
four non-single-sheet documents in the whole 15 are those two plus the two 9-sheet forms
(`041122-Account_Opening_Form`, `Account_Opening_Form_Fillable_filled`, `want` 9, `pages` 12).

---

## 3. What the census does and does not cover — three caveats a reader needs

**(3.1) The store's page counts for the three multi-sheet forms are contested inside the repository.**
`benchmarks/gverify` records `pages` = 12, 12, 13 for `041122-Account_Opening_Form`,
`Account_Opening_Form_Fillable_filled` and `Prakashan_Print_Fidelity_Handbook`, and this table quotes
those, as instructed. `FINDINGS/REFUSAL-MAP-OF-THE-15-GOOGLE-REFUSALS-15DEC-agent.md` §0.1 records a
14 Dec re-render on the tree engine that returned **14 / 14 / 19** and re-rendered `041122` five times
("14, 14, 14, 14, 14"), while two other 14 Dec runs on the same bytes carry 12 / 12 / 13. Both numbers
are in the repository and the map does not choose between them. The `extra_pages` census quoted in rows 1,
7 and 8 belongs to the **12 / 12 / 13** render, so on the 14 / 14 / 19 render the surplus is larger and
the per-page census would differ.

**(3.2) Two of the census rows come from an older engine.** The `extra_pages` values quoted for
`401_trifold_brochure` and `itr-computation-with-slab-table` are copied from
`tools/p2w-bench/FINDINGS/PAGECOUNT-MISMATCH-30NOV.md`, taken on engine `f4ce54f257d15f1c` (30 Nov) — a
different build, whose page counts also disagree with today's store on other documents (that table shows
`041122-Account_Opening_Form` at 11 pages; today's store says 12, the 14 Dec re-render says 14). They are
the repository's only recorded census for those two documents, and they are labelled as such in the table. The 13 Dec re-measurements
quoted alongside them (`surplus 0.0` for 401; `surplus 107.6` for itr) are on a later engine and agree
with them in shape.

**(3.3) The two "empty" verdicts are not the same kind of empty.** `401_trifold_brochure` is empty by
census — 0 words, 0 characters, 1 drawing, and that drawing is a 0.5 pt mark at the top-left corner.
`59_landscape_mixed_portrait` is empty of **body**: its sheet carries 14 words, all of them the landscape
page's running header, which is where the page counter ("Page · 2") lives. If a reader wants "empty" to
mean literally no marks of any kind, 401 qualifies and 59 does not; if "empty" means "no content, only
furniture", both do.

---

## 4. What would close the three (c) rows

One measurement, applied three times: the `extra_pages` census that `benchmarks/gverify/*.json` already
carries for three documents — per surplus page, `words`, `chars`, `drawings`, `images` — taken on the
surplus page of the Google export of `bus-timetable-station-left-times-right`,
`price-list-2col-dense-right-aligned` and `price-list-right-aligned-amounts`. The procedure is written
down and was run for four documents by
`tools/p2w-bench/FINDINGS/SURPLUS-SHEET-CENSUS-THE-NEWSPAPER-ROW-IS-11667-TWIPS-AND-CANNOT-SPLIT-15DEC-subagent.md`
(read the last page's block list and full text), and the cheaper form of it is the one
`401-SURPLUS-SHEET-IS-EMPTY-AND-NOT-THE-TAIL-PARAGRAPH-13DEC-fixer.md` used: export the Google PDF,
then read page 2's characters, blocks and ink. Nothing in the repository substitutes for it: an aggregate
of 114.4 / 135.9 / 199.0 pt of text ink tells a reader the sheet is not blank, and nothing more.

# 17 Dec — the auto construct, scoped to a one-sheet source, clears two of the seven Google refusals; the gate will not let it land this run

Fixer slot 06:53 IST, 17 Dec 2026. Stage A (`00_page_count`). Two sub-agents were started in the
first ten minutes; one returned the arm inventory in `page-count-arms.md` (47 KB) and its L1–L5
ranking is quoted where used.

## What the live tools said at claim time, copied

    python3 tools/p2w-bench/gverify.py --report | head -4
      244 verified | 13 pass every check offered | 224 fail at least one | 7 refused (page count)
      current against the engine in the tree (cc26032089ec6e51): google 244 of 244, libreoffice 244 of 244
      refused (page count), both gates: google 7 of 244, libreoffice 0 of 244

    python3 tools/p2w-bench/pending.py | head -2
      PENDING (152) - this is the work. Do not take a new class until it is empty.

    python3 tools/p2w-bench/classpick.py | head -1
      suggest : 00_page_count

So STAGE A: **Google 7 refused, LibreOffice 0**. The seven, with the source's own sheet count:

| document | Google pages | source sheets | surplus page carries (census) |
|:--|--:|--:|:--|
| `041122-Account_Opening_Form` | 12 | 9 | p10 143 words, p11 142 drawings/665 images, p12 0 words |
| `Account_Opening_Form_Fillable_filled` | 12 | 9 | identical to the above |
| `Prakashan_Print_Fidelity_Handbook` | 12 | 10 | p11 170 words, p12 0 words / 22 images |
| `330_cad_drawing_sheet` | 2 | 1 | p2 0 words, 1 drawing, 1 image |
| `eq-matrix-05` | 2 | 1 | p2 49 words, 1 drawing, 17 images |
| `itr-computation-with-slab-table` | 2 | 1 | p2 24 words, 7 drawings |
| `script-devanagari-heavy-08` | 2 | 1 | p2 13 words, 1 drawing |

## The measurement that was missing: Google's own ink, per page

Every previous run quoted a page *count*. This run read the exported PDF's block extents, so the
surplus is a height and not a guess. Instrument: `/scratch/work/measure7.py` (kept in the finding
for the next run — it is 90 lines, uses `GOOGLEDRIVE_UPLOAD_FILE` → copy-to-Google-Doc → export PDF,
and deletes everything it made).

    document                      pages  page1 ink (top..bottom)   page2 ink
    eq-matrix-05                     2    83.4 .. 801.0            89.4 .. 205.5   (116 pt of content)
    itr-computation-with-slab-table   2    20.1 .. 834.2            18.2 ..  53.6   ( 35 pt)
    script-devanagari-heavy-08        2    66.9 .. 812.8            66.5 ..  83.6   ( 17 pt)
    330_cad_drawing_sheet             2    22.8 .. 583.4 (595 pt)  22.4 .. 106.7
    041122-Account_Opening_Form      12    ... p11 ends 791.6      p12  9.0 ..  11.2 (2 pt — a counter)

And the engine's own model, read off `-Dp2w.debugBudget=1` (BUDGET line, last page of each):

    eq-matrix-05   written=8447  budget=16836   -> the model claims 419 pt of room; Google overflows
    itr-...        written=16773 budget=16836   -> 3 pt of room; Google overflows by 35 pt
    devanagari-08  written=12791 budget=16836   -> 202 pt of room; Google overflows by 17 pt
    330_cad        written=11339 budget=11904   -> 28 pt of room; Google overflows

So all seven are the same shape: **the model believes the page has room, so no arm fires on a page
Google is already refusing.** That is ARMMAP-17DEC's conclusion, and this run confirms it on the
live exports.

## Attempt 105 — the arm that works: the auto construct, scoped to a one-sheet source

`DocxWriter.java:277` already carries `autoScopeOk()`, and its javadoc records the 15 Dec
measurement: the auto construct cleared 7 of 13 refusals and made three worse, and the three worse
are the multi-sheet sources. The scope was written and then left **off** — the default is
`p2w.lineRule=exact` and `p2w.autoScope` unset, so the tree ships the arm that does nothing.

Converted by the corpus tool, not by hand:

    P2W_PROPS="-Dp2w.lineRule=auto -Dp2w.autoScope=single" \
        python3 tools/p2w-bench/corpus-convert.py --force -j 6
      244 converted in 1.5 min (6 workers) - cached for engine 5fcb316a549fca47

Google page count, measured through Drive on the exported PDF:

| document | exact (HEAD) | auto + autoScope=single | |
|:--|--:|--:|:--|
| `eq-matrix-05` | 2 | **1** | CLEARED |
| `script-devanagari-heavy-08` | 2 | **1** | CLEARED |
| `041122-Account_Opening_Form` | 12 | 12 | unchanged — `word/document.xml` **byte-identical** to HEAD |
| `Account_Opening_Form_Fillable_filled` | 12 | 12 | unchanged, byte-identical |
| `Prakashan_Print_Fidelity_Handbook` | 12 | 12 | unchanged, byte-identical |
| `330_cad_drawing_sheet` | 2 | 2 | unchanged |
| `itr-computation-with-slab-table` | 2 | 2 | unchanged |

**7 refused -> 5 refused.** The scope is doing exactly what its javadoc claims: the three multi-sheet
sources are not touched at all (verified by hashing `word/document.xml`, not by reasoning).

**The clears lose no text.** Same instrument, both exports:

    eq-matrix-05                2 pages 441 chars 158 tokens   1 page 441 chars 158 tokens
    script-devanagari-heavy-08  2 pages 1058 chars 185 tokens  1 page 1058 chars 185 tokens
    tokens present in the 2-page render and absent from the 1-page render: none

## Why it is not committed: the gate refuses, and it is right to

    python3 tools/p2w-bench/regress.py --check
      ENGINE CHANGED (docx): table measured on cc26032089ec6e51, the tree is 58a77cb752ce3d25
                 An unmeasured change is not a pass. Re-measure, then --stamp.
      google-leg : 83 of 244 results carry the engine in the tree, 161 do not
      lo-leg     : 73 of 244 results carry the engine in the tree, 171 do not
      docx: no document got worse, and no new one joined the debt
      325_demat_holdings_statement: w:before-any 81 now, the mark has 80 for this document
      326_itr_computation: w:before-any 70 now, the mark has 69 for this document
      333_datasheet_spec_tables: w:before-any 140 now, the mark has 139 for this document
      381_incident_report_timeline: w:before-any 63 now, the mark has 62 for this document
      403_crossword_puzzle: w:before-any 28 now, the mark has 27 for this document
      bank-statement-horizontal-rules-only: w:before-any 57 now, the mark has 56 for this document
      REFUSED.

Three separate blockers, and none of them may be argued around:

1. **The corpus is not measured on the new engine.** OWNERSHIP §4b. The google leg needs 244 Drive
   exports (a platform `upload` call per file — 244 tool calls this run cannot make) and the lo leg
   needs 171 renders.
2. **`w:before-any` rises by exactly 1 on six documents.** That is the google-safe construct mark,
   and a detector is evidence: it says the auto construct adds one `w:before` per document on these
   six. Loosening the mark to fit the change is forbidden; the mark has to be understood first.
3. The engine fingerprint moves, so the table's stamp is invalid until 1 and 2 are done.

**The engine was reverted and the corpus reconverted with the reverted engine, so the tree is
`cc26032089ec6e51` again and `regress.py --check` prints `PASS`.** The measured patch is preserved
below verbatim; it is two default values.

## The exact patch, preserved

    --- a/app/src/main/java/com/kavopdf/app/engine/DocxWriter.java
    +++ b/app/src/main/java/com/kavopdf/app/engine/DocxWriter.java
    @@ -251,7 +251,7 @@
     private static final int LINE_MODE = lineMode();
     private static int lineMode() {
    -    String v = System.getProperty("p2w.lineRule", "exact");
    +    String v = System.getProperty("p2w.lineRule", "auto");
         if ("auto".equals(v)) return 2;
         if ("autoflow".equals(v)) return 1;
         return 0;
    @@ -275,7 +275,7 @@
     private static int docSourcePages = -1;
     private static boolean autoScopeOk() {
    -    if (!"single".equals(System.getProperty("p2w.autoScope"))) return true;
    +    if (!"single".equals(System.getProperty("p2w.autoScope", "single"))) return true;
         return docSourcePages == 1;
     }

(The full file with the measurements written into the javadoc was saved on the pod as
`/scratch/work/DocxWriter.AUTO-SCOPED.patch.java`; a sandbox does not survive, so the two-line diff
above is the artefact that matters.)

## Attempts 106 and 107 — refuted, and how they were refuted

**106, `fitreserve` 96 -> 300.** The javadoc at `DocxWriter.java:2983` argues 300 twips is measured
("bank-statement-5-pages ... 300 renders 5") while the default is 96. On Google's renderer 300 is a
regression: 041122 12->14, Fillable 12->14, Prakashan 12->19, and eq-matrix's page 2 gets *fuller*.
The reason is in the same file at 3022: `shaveToFit()` takes the LARGEST `w:before` on the page, and
on these forms that is the top gap — shaving it translates every line down.

**107, four construct arms.** `lineRule=auto`; `auto+autoScope=single`; `pitchinline=1`;
`auto+autoBox=advance+autoFirst=0`. Every one clears `script-devanagari-heavy-08` 2->1; none moves
`eq-matrix`, `itr` or `330`; plain `auto` and `pitchinline` take the multi-sheet forms to 14/19 and
19/20. `pitchinline=1` is the documented fix for "170 of the 191 refusals" and it is the worst of the
four on this set — so that claim does not hold on these documents.

**A caveat that must travel with 106 and 107:** those five arms were converted with a direct
`java -cp out ConvertAll <shard> <out>` on a symlink directory, which skips the OCR-sidecar step
`corpus-convert.py` performs. Their `041122` and `330` bytes are **not** the bytes the corpus tool
produces (041122: 4,026,209 vs 3,989,019 characters of `word/document.xml`), so their counts are
recorded as measured but are not comparable to the baseline. Only attempt 105 used the toolchain.
A conversion outside `corpus-convert.py` is not the corpus.

## A second finding: 11 of 244 committed `.docx` bodies do not reproduce, and six of them are empty

    python3 tools/p2w-bench/corpus-convert.py --force -j 6      # full toolchain, OCR sidecars
    compare each word/document.xml sha256 against benchmarks/DOCX-HASHES.json
      233 reproduced, 11 differ

The eleven, with the committed hash on the left:

    hand-note-mixed-03         2578c1fe0dd6   -> 6a723157ec8c
    hand-note-plain-02         2578c1fe0dd6   -> d5444252e19c
    hand-note-ruled-01         2578c1fe0dd6   -> c38a32707b87
    hand-note-stamp-04         2578c1fe0dd6   -> 9aedc66bf985
    scan-form-clean-05         2578c1fe0dd6   -> c25d739096a9
    scan-receipt-07            2578c1fe0dd6   -> 56169c8f5559
    scan-tilted-08             2578c1fe0dd6   -> c8c8c667df60
    scan-form-shadow-06        8f7437115641   -> 30fe780af4aa
    300_prescription_rx        a553f8f6e3cd   -> 261823fb6024
    330_cad_drawing_sheet      5d4c76ee7069   -> b16da2fd4d54
    price-list-right-aligned-amounts fdf2a9e2384e -> 95ce900d5860

**Seven documents share the byte-identical committed hash `2578c1fe0dd6…`.** Seven different
documents cannot have the same body; that is the hash of a document with no content. `pod-prep.sh`
records the cause in its own words — before the OCR sidecar step existed, "8 documents
(`hand-note-*` and `scan-*`) had a zero-byte `.txt`", and the same run wrote the same empty body.
So the committed baseline for those seven documents is an **empty document**, and any score the
table carries for them is a score for nothing. This is not this run's regression and this run did not
change it; it is why `330_cad_drawing_sheet`'s structural numbers move when the corpus is rebuilt.

## What the next run should do, in order

1. **Land attempt 105.** It is two default values and it is worth 2 of the 7 refusals. Before
   committing it, do the two things this run could not:
   * re-measure the google leg on the new engine (244 exports; `measure7.py` generalises — one
     `upload` call per file is the cost) and the lo leg (`gverify.py --lo-stale`);
   * explain the six `w:before-any` +1 marks. If the auto construct genuinely writes one extra
     `w:before` per document on those six, the mark is correct and the change must carry a justified
     deepening; if it is a counting artefact, prove it before touching the mark.
2. **Then** take the three multi-sheet forms (`041122`, `Fillable`, `Prakashan`) — they are one
   mechanism and it is not a shave. Their surplus page carries 0 words and 15–22 page-anchored
   images, and page 11 of 041122 ends at 791.6 pt of 841.9 with a 2.2 pt block on page 12. That is a
   trailing anchored-shape carrier paragraph on a page that is already full; the construct that
   removes it is the writer's, not a dose.
3. `330_cad_drawing_sheet` and `itr-computation-with-slab-table` remain at 2 pages under every arm
   tried. `330` is landscape with 113 page-anchored pictures reaching 585.8 pt of a 595.3 pt sheet;
   `itr` is 3 pt from full in the model and 35 pt over in Google.

## Reproduce

    git clone https://github.com/kavopdf/app && cd app && bash tools/install-gate.sh
    P2W_PROPS="-Dp2w.lineRule=auto -Dp2w.autoScope=single" \
        python3 tools/p2w-bench/corpus-convert.py --force -j 6
    # upload each of the 7 to Drive, copy to a Google Doc, export the PDF, count pages:
    #   measure7.py --keys keys.json    (kept in this finding's text; 4 Drive calls per document)
    python3 tools/p2w-bench/regress.py --check

---

## CORRECTION, same run, after trying to prove attempt 105 wrong

The section above says the gate blocked a good patch on measurement grounds. A second sub-agent was
set on the six `w:before-any` rows, and **the mark is right and the patch is wrong.** This is the
correction; read it before touching the patch.

Measured on a control build (`lineRule=exact`, engine `cc26032089ec6e51`) and a test build
(`lineRule=auto` + `autoScope=single`, `5fcb316a549fca47`), 244 documents converted in each, both
through `corpus-convert.py --force`:

* the mark rises on **seven** documents, not six — `314_tender_rfp_boq` was missing from the gate's
  list because that list came from the patched-source engine, and it rises there too;
* in all seven the **paragraph count of `word/document.xml` rises by exactly 1** and the mark rises
  with it. `w:spacing … w:before=` matches exactly one element per `<w:p>` in both builds, 22497 and
  22488 respectively, so this can only be a new paragraph and never an attribute added to an old one;
* the new paragraph is the **foot-band line**, and under `exact` it is not in the body at all — it is
  `word/footer1.xml`, with the section carrying `<w:footerReference>` and `w:footer` = 998–1598 tw.
  Under `auto` it stays in the body carrying its full gap: 314 5922 tw, 325 8691, 326 5969, 333 5711,
  381 7301, 403 5548, and `bank-statement-horizontal-rules-only` 0 (that one is a floored
  `w:line="9" auto` paragraph and is the only genuine over-count).

Mechanism, from the code: the whole Google-overrun rewrite block is gated at `DocxWriter.java:2517`
on `!autoFlowLines()`, and the foot-gap shave lives inside it (`FOOTERGAP grow=1920 gave=1920` on
325 under exact; **neither line prints** under auto). `footPart()` (3219) then refuses the move
because its test at 3283 includes the foot paragraph's own `before`:

    int xmlBottomTw = spacingTw(xml.substring(0, paras.get(pick)[0])) + before + 240;
    if (flowBottomTw > 0 && xmlBottomTw > flowBottomTw - footLineTw) return xml;

`spacingTw(prefix)` is identical in both modes (6440 on 325), so the whole difference is the unshaved
gap. The construct that survives is the one `footPart()`'s own javadoc says it exists to remove: "a
space-before larger than the room left on the sheet is laid by LibreOffice (it overflows the sheet)
and answered by Google with a page break".

So attempt 105 as measured ships six one-sheet documents with a 277–365 pt body gap where a section
footer used to be. **The two clears are real and the cost is real**, and the cost is the defect the
gate exists to catch — not a measurement formality.

**The next change, measured in a copy of the clone and not applied to the tree:** gate that test on
the mode, because the move deletes the gap it is measuring:

    int xmlBottomTw = spacingTw(xml.substring(0, paras.get(pick)[0]))
            + (autoFlowLines() ? 0 : before + 240);

Measured with the ungated form of that expression: under auto the six rises disappear (314 82→81,
325 81→80, 326 70→69, 333 140→139, 381 63→62, 403 28→27), the corpus total falls 22488 → 22473, and
`footPart` moves the foot paragraph on 15 more documents (100 → 115 carry a footer part); one row
remains over the mark, `bank-statement-horizontal-rules-only 57` against 56. Under `exact` the
ungated form moves 8 documents — which is why the expression must be gated: gated, the exact branch
is today's expression verbatim. The gated form was **not** converted and diffed, so it is a candidate
and not a measurement.

`bank-statement-horizontal-rules-only` must be handled on its own evidence — fix the floored
`w:before="0" w:line="9" auto` paragraph so the line falls back in the foot band, or re-mark that one
document through `google_safe.py --mark --reason` with the export that shows the line where the
source drew it. What is not admissible is widening the pattern to skip `w:before="0"` in the same
change that needs the number to move.

Attempt 105's row in `ATTEMPTS.json` stands as recorded (2 of 7 cleared, not landed); this
correction is why it must not be landed alone.

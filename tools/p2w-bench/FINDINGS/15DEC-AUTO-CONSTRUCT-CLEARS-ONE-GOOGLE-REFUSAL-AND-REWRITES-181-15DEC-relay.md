# 15 DEC (relay) — THE SCOPED AUTO CONSTRUCT CLEARS ONE GOOGLE REFUSAL AND REWRITES 181 DOCUMENTS. NOT A TRADE.

**Stage:** A. **Slot:** claimed 13:23 IST after force-releasing a claim that never beat (see
`A-CLAIM-WITH-NO-BEAT-HELD-THE-SLOT-23-MINUTES-15DEC-relay.md`).
**Engine in the tree:** `514ec5c664d0e998`. Every number below was printed by the tool named beside it.

---

## 1. Why this arm was taken

`FINDINGS/THE-AUTO-CONSTRUCT-WITH-THE-READERS-OWN-ADVANCE-CLEARS-SIX-GOOGLE-REFUSALS-15DEC-fixer.md`
(engine `877bcc93804498a0`) measured the scoped auto construct clearing **6 of 13** Google refusals and
did not land it, because landing it as the default needs the full-corpus regression re-earned
(`score-slice.py` ~43 min). It shipped **gated and OFF**:

    -Dp2w.autoBox=advance   -Dp2w.autoFirst=0   -Dp2w.autoScope=single

`DocxWriter.java:320` (box), `:338` (page-first term), `:277`-`:282` (`autoScopeOk()`). The engine has
moved twice since that measurement, and the store's own Google counts moved with it (14/14/19 on
`877bcc93`, 12/12/13 on `514ec5c6`), so the arm was re-measured on **this** engine rather than trusted.

## 2. What was measured, and with what

| leg | tool | scope |
|---|---|---|
| build | `bash tools/p2w-bench/build-engine.sh` + `ConvertAll` on a shard | 244 documents, arm props |
| Google page count | `tools/p2w-bench/gpage-local.py --keys` (platform `upload` → Drive → copy-to-Doc → export → PyMuPDF) | **7 arm + 7 head, one controlled pair each** |
| LibreOffice page count | `soffice --headless --convert-to pdf` + PyMuPDF | the 13 refusals, both legs |
| byte identity | `sha256(word/document.xml)` | 244 documents, arm vs head |

The head leg is **built and measured by this run**, not read out of `benchmarks/gverify`, so the pair
describes the same harness on both sides.

## 3. Result, in Google, on the seven documents whose bytes the arm changes

| document | source | HEAD (measured here) | arm | verdict |
|---|---:|---:|---:|---|
| 363_warranty_card | 1 | 2 | **1** | **CLEARED** |
| 300_prescription_rx | 1 | 2 | 2 | unchanged (page-2 ink 41.8 → 41.2 pt) |
| 330_cad_drawing_sheet | 1 | 2 | 2 | unchanged (143.0 → 122.8 pt) |
| bus-timetable-station-left-times-right | 1 | 2 | 2 | unchanged (114.4 → 68.2 pt) |
| itr-computation-with-slab-table | 1 | 2 | 2 | unchanged, **and worse**: 110.1 → 131.1 pt on page 2 |
| price-list-2col-dense-right-aligned | 1 | 2 | 2 | unchanged (135.9 → 138.8 pt) |
| price-list-right-aligned-amounts | 1 | 2 | 2 | unchanged (199.0 → 196.8 pt) |

The other six refusals (`041122`, `Account_Opening_Form_Fillable_filled`,
`Prakashan_Print_Fidelity_Handbook`, `59_landscape_mixed_portrait`, `eq-matrix-05`,
`script-devanagari-heavy-08`) are **byte-identical** under the scope, so their Google counts cannot
move: **Google refusals 13 → 12.**

LibreOffice page counts are **identical on all 13** for both legs (`041122` 10, `Fillable` 10,
`Prakashan` 10, `59_landscape` 2, the rest 1) — the construct is advance-neutral for a reader that
honours `lineRule`, as the 15 Dec finding claimed. LO refusals stay 5.

## 4. Why it is not landed

`sha256(word/document.xml)`, all 244, arm vs head: **185 documents change** (181 once the four
documents whose head hash differs only because this harness omits `_merge_carriers()` are excluded —
see §5). One Google refusal is bought with 181 rewritten documents, and the one document whose spill
the arm was supposed to fix (`itr`) puts **21 more points of ink** on its second sheet.

Under "no document gets worse" that has to be settled by the full gate on 181 documents plus a
full-corpus Google re-measure, and the prize is one refusal. Refuted as a trade, not as a measurement.
Recorded as `page-count:price-list-2col-dense-right-aligned` attempt 3, outcome `reverted`.

**The lesson for the next run:** the "6 cleared" was true of engine `877bcc93` and is **1 cleared** on
`514ec5c6`. An arm's measured value is a property of the engine it was measured on, and two engine
moves in a day is enough to spend it.

## 5. A harness trap this run hit, worth knowing

Converting with `ConvertAll` directly and comparing against `/scratch/work/p2w/out` shows four
documents "changed" when nothing changed: `corpus-convert.py:740` calls `_merge_carriers(docx)` **after**
`ConvertAll` on every path, and the merge is a no-op on all but `041122` (179 carriers folded),
`Account_Opening_Form_Fillable_filled` (181), `Prakashan_Print_Fidelity_Handbook` (368) and
`eq-matrix-05` (32). A raw-`ConvertAll` build is not the corpus build. Both legs of this measurement
were merged where the pipeline merges before the hashes were compared, and the seven documents in §3
are among the nine where the merge folds nothing — which is why their hashes match the cache exactly
and the Google numbers above describe the shipped bytes.

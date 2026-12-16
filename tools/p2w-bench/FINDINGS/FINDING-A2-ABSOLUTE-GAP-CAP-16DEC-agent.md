# A2 — THE ABSOLUTE-GAP CAP, BUILT AND MEASURED: THE GATE IS CLEAN, THE ARM IS INERT ON ITS OWN TARGET

**16 Dec 2026 · bounded engine experiment · engine in tree `fa0f38ef1` (fingerprint `7cef7b3b4a2da27c`)**
Nothing was pushed, committed, released or claimed. No slot was claimed or released. `gpage-local.py`
and every Google Drive tool were not run — every page count below is LibreOffice.

**One line:** the `-Dp2w.gapcap=1` build is byte-identical to HEAD with the property off (244/244), and
with it on it changes **2 of 244** documents and **not** `330_cad_drawing_sheet` — because the gap on
330 is not written where this arm looks. **The arm is refuted on its own stated criterion** ("refuted
if 330's gap is written unchanged"). No document got worse: LibreOffice page counts are unchanged on
all four named documents and on both documents the arm touches.

---

## 1. The rule, as built

The spec's own smallest correct edit (`THE-ABSOLUTE-GAP-SHAVE-ARM-SPEC-16DEC-relay.md` §2.3), gated
behind a new property, in `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`:

```java
private static final boolean GAPCAP = "1".equals(System.getProperty("p2w.gapcap"));
private static final int ABSGAP_RESERVE_TW =
        Integer.parseInt(System.getProperty("p2w.absgapreserve", "0"));
...
if (GAPCAP && gapAfterBlock && !ctx.inColumn) {
    int roomTw = ctx.budgetTw - ctx.flowTw - lineTw - ABSGAP_RESERVE_TW;   // room the model has left
    if (beforeTw > roomTw) beforeTw = Math.max(0, roomTw);
}
```

* `gapAfterBlock` is set where the gap is measured from a block's edge — the `afterTablePt` branch of
  **`flowFromBox`** and of **`flowRow`** (both sites, as §2.3 requires).
* `room` is `ctx.budgetTw - ctx.flowTw`, the same ledger `fitPage` uses at its `:1620`.
* `!ctx.inColumn` is added to both sites: §1 scopes the rule to **body-level** gaps (a cell gap is the
  cell-gap family, landed 11 Dec), while §2.3's snippet omits the test. That is the only deviation.
* Total diff: **45 added lines, one file**, no other file touched.

## 2. Requirement 1 — the default build is byte-identical to HEAD: **PASS, 244/244**

```
HEAD    (DocxWriter.java checked out at HEAD)  build-engine.sh  ->  fingerprint 7cef7b3b4a2da27c
        corpus-convert.py --force -j 6         ->  244 converted in 1.6 min (6 workers)
GATED   (patched, no -D property)              build-engine.sh  ->  fingerprint e4aa27248850ea0a
        corpus-convert.py --force -j 6         ->  244 converted in 1.6 min (6 workers)
diff    word/document.xml, 244 documents       ->  byte-identical 244, differing 0
```

The gate is not broken. The two fingerprints differ (the sources differ), the output does not.

## 3. Requirement 2 — with `-Dp2w.gapcap=1`: **2 of 244 change, and 330 is not one of them**

```
P2W_PROPS="-Dp2w.gapcap=1" corpus-convert.py --force -j 6   ->  244 converted, fingerprint 9e23f3e1475c1552
```

| document | `word/document.xml` vs HEAD | what moved |
|:--|:--|:--|
| `Prakashan_Print_Fidelity_Handbook` | **changed** | 2 `w:before` integers: `451 -> 403` (shave 48 tw), `0 -> 48` (the room the shave freed, re-given by `fitPage`) |
| `table-inside-two-column-page` | **changed** | 36 `w:before` integers: one shave `22 -> 11`, the other 35 are `+1` to `+7` tw re-accounting on the same page |
| **`330_cad_drawing_sheet`** | **byte-identical to HEAD** | `w:before="2015"` still `2015`. Not rewritten, not to 1900, not to anything |

**Why 330 is untouched — measured, not reasoned.** Three instrumented runs on 330 (debug prints added,
then reverted; the tree now holds only the 45-line patch):

1. **The gap is not in the branch the arm edits.** No `afterTablePt` gap fires on 330 at all. The
   `w:before="2015" w:line="865"` paragraph is the **table-spacer paragraph** the table writer emits
   before a table, `DocxWriter.java:8634-8775` — `spacerTw = 2880`, split by
   `SPACER_SPEND_FRAC = 0.70` into `spendTw = 2015` (`w:before`) and `865` (`w:line`) at **`:8744`**.
   The block above it in the XML is an anchored drawing, not a table, so `ctx.afterTablePt` is `-1f`
   and `flowFromBox`'s branch never opens.
2. **Even at that site the model's room is not small.** Measured on 330:
   `spacer=2880 spend=2015 line=865 flow=5226 budget=11904` → **flow room = 3798 tw** against a
   2880-tw spacer. The rule cannot fire: it would have to shave a gap the ledger says fits with
   918 tw to spare. This is exactly the spec's §3.1 prediction, now measured on the target document.
3. **The only measurement on that page that is small is the ink slack**, not the flow ledger:
   `budgetTw - pageInkBottomPt*20 = 168 tw`, and the existing ink clamp
   (`slackTw - spacerSplitTw - rowExcessTw`) already reads **0** there. So the page's ink and the
   page's ledger disagree by 3630 tw, and this arm reads the ledger.

## 4. Requirement 3 — LibreOffice page counts, HEAD vs arm: **no regression anywhere**

`soffice --headless --convert-to pdf`, pages counted with PyMuPDF.

| document | source | LO HEAD | LO arm | |
|:--|--:|--:|--:|:--|
| `330_cad_drawing_sheet` | 1 | 1 | 1 | unchanged — **and 1 at HEAD already: LibreOffice was never the refuser on this document** |
| `041122-Account_Opening_Form` | 9 | 9 | 9 | unchanged |
| `Account_Opening_Form_Fillable_filled` | 9 | 9 | 9 | unchanged |
| `Prakashan_Print_Fidelity_Handbook` | 10 | 10 | 10 | unchanged (it is also one of the two documents the arm edits) |
| `table-inside-two-column-page` | 1 | 1 | 1 | the other document the arm edits; unchanged |

No document gains a page. The arm's blast radius is exactly 2 documents, and both were rendered.

## 5. Requirement 4 — the verdict

**The arm does not hold. It is refuted by the criterion the arms file set for it:** 330's gap is
written unchanged, so the cap never reaches the one document it was built for. It costs nothing
(244/244 identical by default, 2/244 changed with the flag, no page added on any rendered document)
and it buys nothing (0 of the 9 Google refusals touched, 0 of 1 target document).

The interesting result is *where* it fails, and it is not the dose: it is the **site**. The spec places
the gap on `afterTablePt` (a paragraph after a table); on 330 the gap is the table's own **spacer
paragraph**, written by a different function with a different accounting (`spendTw = 0.70 * (spacerTw
- 1)` at `:8744`), and that accounting never consults `budgetTw - flowTw`. A rule that reads the flow
ledger cannot see a gap the flow ledger says fits.

**The one measurement the next run must make before landing anything in this family:** the arm's
effect on 330 has to be measured in **Google**, at the integer the rule actually writes — not at the
hand dose 1900. The repository's own dose sweep is non-monotonic (1900 tw → 1 page; 1000 and 1500 →
2 pages), which no cap of the form `min(gap, room - lineTw)` can reproduce from a model room, because
that form is monotone in the shave. Either the 1900 dose was measured against a different base than
1000/1500 were, or the mechanism on this page is not "the title block is pushed past the bottom" and
the arm is aimed at the wrong quantity entirely. One `gpage-local.py` render of 330 at the value the
re-pointed rule writes settles it; nothing in this experiment can, because the refusal is Google's
and every page count here is LibreOffice's.

Until that render exists, the honest state of A2 is: **built, gated, measured, inert on the target,
no regression — not landable.**

---

### Reproduce

```bash
export JAVA_HOME=/scratch/work/.p2w-jdk/jdk; export PATH=$JAVA_HOME/bin:$PATH
cd /scratch/work/CS
bash tools/p2w-bench/build-engine.sh
python3 tools/p2w-bench/corpus-convert.py --force -j 6                              # default  -> 244/244 == HEAD
P2W_PROPS="-Dp2w.gapcap=1" python3 tools/p2w-bench/corpus-convert.py --force -j 6    # arm      -> 2/244 changed
```

Artifacts kept in `/scratch/work`: `xml-head/`, `xml-def/`, `xml-arm/` (244 `word/document.xml` each),
`docx-head/`, `docx-default/`, `docx-arm/` (244 `.docx` each), `lo/head/`, `lo/arm/` (rendered PDFs).

### Not stated / not measured

* Google's page count for any document in this experiment — forbidden here (no `gpage-local.py`, no
  Drive). 330's Google refusal is therefore **unverified after the arm**, not cleared.
* LibreOffice page counts for the other 238 documents. Not needed: they are byte-identical to HEAD.
* The engine's judged height on 330 against the usable band (the spec §3.4 quantity) — not measured
  here.

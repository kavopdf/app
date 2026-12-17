# THE ZERO-GAP ESCALATION CANNOT BE NARROWED: TWO LINES BACK IN THE FLOW BUY NOTHING, FIFTY-SEVEN DISPLACE PAGE 9 BY A MEDIAN 117 PT, AND ONE DOCUMENT LOSES A LINE OF TEXT

**18 Dec 2026, read-only investigation with a local build.** Clone `github.com/kavopdf/app` at
`eb16d417931ab274c94af38f73e30e1d72d98726` ("relay 18dec: the adversarial audit's correction …",
Thu 17 Dec 2026 20:45:50Z), one commit after the tree the 18 Dec agent file measured; engine
fingerprint `562b4558250de5d3`, equal to the `engine` field of all five `benchmarks/gverify/*.json`
records — VERIFIED by rebuild, and VERIFIED to reproduce that file's page-9 ledger to the twip. No commit, no push, no Drive call, nothing deleted. The engine was built in the
clone's own `tools/engine-verify` tree with `tools/p2w-bench/build-engine.sh` (JDK fetched by the
script, 7 s), the corpus with `tools/p2w-bench/corpus-fetch.sh` (**244 PDFs, 0 missing** — VERIFIED).

One edit was made to **the clone copy only** and is uncommitted: a count threshold on the zero-gap
rule's escalation (§3.1). It is gated on a system property whose default (`1`) reproduces the shipped
behaviour **byte for byte** — VERIFIED, §3.2. `git status`: `DocxWriter.java` modified, `TRACE.md`
modified by the build script's own `trace.py`.

Every number below is labelled **VERIFIED** (I ran it in this pod and it printed that) or **READ**
(quoted from the tree, from `FINDINGS/`, or from `benchmarks/gverify/`). **No Google page count was
measured by me** — there is no Drive access in this run — so every Google number is quoted and marked.

---

## 0. The answer in one paragraph

**No.** The escalation can be narrowed in code and the code is three lines long, but on the document
that raised the question it buys nothing and on the corpus it costs a page and a line of text. On
`041122-Account_Opening_Form` page 9, requiring **two** zero-gap hits before `ctx.positioned` is set
returns **2 of the page's 62 anchored boxes** to the flow (60 stay anchored), moves the page's Google
charge from `extra=79` to `158`, and leaves the page **11 741 tw under its 16 841 budget** — so the
page-fit test still cannot see it, LibreOffice still renders **9**, and the page count cannot move.
Requiring three returns 23 boxes and still leaves the page **2 544 tw under** (`14 297` of
`16 841`). Removing the zero-gap
escalation entirely (`p2w.zgescalate` never, byte-identical to the existing `-Dp2w.pagepos=0`)
returns 57 boxes and then the page **stops being the page**: on the LibreOffice render the 18
labels that appear exactly once in page 9's top band move by a **median −117.20 pt** (worst **−192.65 pt**), the page's ink
collapses from y 839.1 to **y 415.1** of an 841.9 pt sheet, and 8 line pairs collide — the "two
positioners on one page" failure `PAGE_POSITION_ON_ANCHOR` exists to prevent, reproduced on this
document at the scale the flag's javadoc quotes (105.7 pt). Across the 244-document corpus the
narrowing touches **7 documents at N=2 and 11 at N=99** (of which only **15 have any zero-gap anchor
at all**), moves **no** document's page count in either arm, and at N=99 adds a **LibreOffice page** to
`Prakashan_Print_Fidelity_Handbook` (10 → 11) — a new refusal on the leg that was at zero. Worse, at
**N=2** `311_fir_police_form` loses **14 words** — its last line, *"Copy forwarded to: Superintendent
of Police, Bengaluru Urban; Court of the V JMFC, Bengaluru."* — because its page only becomes
over-budget once its lines are charged, and the rewrite that then fires drops the line. The escalation
is not a threshold that is set too low; it is the correct answer to a flow that is already wrong by
the whole miss, and every threshold above 1 pays for the miss in displaced text.

---

## 1. What `ctx.positioned` does for the rest of the page

### 1.1 Every read and every write, at pristine `HEAD` (READ, `grep -n positioned`)

| line | what it does | effect |
|--:|:--|:--|
| **2062** | `boolean positioned;` | the field, in `Ctx` |
| **2380, 2619, 3085** | `ctx.positioned = false;` | reset at every page start (first write, and the two inside the fit ladder) |
| **4517** | `ctx.positioned = false;` | reset for a new **cell** — a cell is a new rectangle |
| **4636** | `ctx.positioned = false;` | reset after a **table** — the flow resumes at the table's bottom edge |
| **5954** | `ctx.positioned = true;` | `flowRow`, **wide-gap** rule, table edge: `edgeGap > gapCapTw` |
| **5978** | `ctx.positioned = true;` | `flowRow`, **wide-gap** rule, pitch: `extra > gapCapTw` |
| **6060** | `if (PAGE_POSITION_ON_ANCHOR) ctx.positioned = true;` | `flowRow`, **zero-gap** rule |
| **6938** | `ctx.positioned = true;` | `flowFromBox`, **wide-gap** rule, table edge |
| **6972** | `ctx.positioned = true;` | `flowFromBox`, **wide-gap** rule, pitch |
| **7072** | `if (PAGE_POSITION_ON_ANCHOR) ctx.positioned = true;` | `flowFromBox`, **zero-gap** rule — **the site this report is about** |
| **5499** | `if (p.pinned && !anyRotated && !ctx.positioned)` → `pinnedBoxes` | **read 1** |
| **5509** | `if (ctx.positioned && !anyRotated)` → `anchorBox` per box, `return` | **read 2 — the escalation** |
| **5527** | `if (ctx.positioned OR containerOf(...) != null)` → `anchorBox` | **read 3** |

Two of the three reads are the escalation itself, and they switch the same thing at two points in
`para()`:

* **5509** is the whole paragraph: every box with runs is written by `anchorBox` at its own x and y,
  and `para()` returns. This is what took page 9's 61 remaining paragraphs.
* **5527** is the multi-box branch: with `positioned` true the `containerOf` test is skipped and
  *every* box is anchored, not only the labels the page drew inside a closed outline.

**5499 is not a switch that costs anything.** On a positioned page a `pinned` paragraph skips
`pinnedBoxes` and falls into 5509 — and `pinnedBoxes` (READ, 5907-5912) *is* a loop of `anchorBox`
calls. The only difference is that `pinnedBoxes` also drops whitespace-only boxes while 5509 drops
only boxes with no runs, and the bookkeeping counter differs (`cenAnchorPos` vs none). No measured
difference in this run; I did not chase one.

### 1.2 What is lost when the page keeps flowing

`anchorBox` (READ, 5164-5207) calls `cenLine`, `traceLine`, `lineParagraph` and `anchor`. It does
**not** call `fitPage`, does **not** touch `ctx.flowTw`, and does **not** touch `ctx.googleExtraTw` —
VERIFIED: `grep "googleExtraTw +="` on the pristine tree returns exactly **two** hits, 6153
(`flowRow`) and 7117 (`flowFromBox`), and neither line number falls inside `anchorBox`.

So a line routed to `anchorBox` loses, in one step:

1. **its charge** — `googleLineExcessTw(size)` (79 tw at 1 pt, READ 6461) and its own height in
   `flowTw`;
2. **its admission to the page-fit test** — `fitPage` (1656) is the only place that can refuse a line
   or force a `breakPage`;
3. **its resync** — `flowY`/`lastBaseline`/`lastBoxPt`, i.e. the flow's own record of where it is;
4. **its status as text** — a text box does not reflow and Google will not let it be edited in place
   (READ, the `ZERO_GAP_ANCHOR` javadoc at 483-489, and `para()`'s own comment at 5487-5492: putting
   every line in a box "made the file a PDF wearing a .docx extension").

What it **keeps** is the position, exactly. That is the whole trade, and it is the trade measured in
§3: the flow, left live, lands the lines where its own model says, which is 4 to 117 pt away from where
the page drew them.

---

## 2. What `PAGE_POSITION_ON_ANCHOR` was introduced to fix, and the numbers that justify it

READ, the flag's own javadoc (`DocxWriter.java:506-517`):

> *"The rule itself says a line the flow cannot walk to is a position, not a gap. … Leaving the flow
> live after an anchored line is what puts TWO positioners on one page - the flow, still advancing
> over lines it cannot reach, and the boxes placed at their own y - and their y models then disagree
> by exactly the miss, on every line after it.*
> *Measured on `policy-2col-spanning-section-heading`: 51 flowed lines and 27 anchored boxes on one
> page, **21 overlaps, median |dy| 105.7 pt**."*

That is the whole justification in the tree: one document, one page, 51 + 27 lines, 21 overlaps,
median |dy| **105.7 pt**. The flag has no other measurement behind it in `FINDINGS/` — `grep -rn
"21 overlap\|105\.7"` over `FINDINGS/` returns only the two 18 Dec files quoting this javadoc
(`18DEC-THE-PAGE-9-EMITTER-…-agent.md:319`, `18DEC-THE-THREE-UNGATED-CHARGES-…-relay.md:134`) and an
unrelated 105.70 in `TABLE-ROW-PITCH-IS-FLOORED-BY-GOOGLE-8-VARIANTS-28NOV-fixer.md:34`.

The one prior attempt to narrow it is READ, `FINDINGS/04_chars_missing-ZGLATCH-MEASURED-REFUTES-FLOOR-PREDICTION-29NOV-1835.md`,
and it measured a **miss-size** threshold (`ZERO_GAP_LATCH_PT`, `-Dp2w.zglatch`, default 0.0 =
shipped) rather than the count threshold I built:

| document | boxes at HEAD | boxes at `zglatch=24` | latch miss |
|:--|--:|--:|--:|
| `policy-2col-spanning-section-heading` | 124 | **120** | 13.5 |
| `academic-paper-ieee-2col-abstract` | 102 | 102 | 34.6 |
| `69_two_col_legal_numbered_clauses` | 72 | **60** | 15.5 |
| `magazine-2col-pullquote-spanning` | 74 | 74 | none |
| `Prakashan_Print_Fidelity_Handbook` | 704 | **618** | 33.9 / 57.0 / 128.7 |
| `041122-Account_Opening_Form` | 378 | **264** | 34.3 / 20.2 |

and its finding is the one that decides this one: *"the box count is not proportional to the number of
misses — it is proportional to the number of lines AFTER the first miss on that page, because
`PAGE_POSITION_ON_ANCHOR` latches the page"*, and *"the trade is therefore not a threshold at all"*.
That patch was never landed and is not in the tree (VERIFIED: `grep -rn "ZERO_GAP_LATCH\|zglatch"`
over the engine and the tools returns nothing).

**VERIFIED by me, the same shape on the same document.** Corpus census (`-Dp2w.census`, §4): the
zero-gap rule fires **34 times across 244 documents** and those 34 hits produce **1 118** lines written
in positioned mode. One hit on `041122` page 9 (`anchorRule=1`) produced 61 positioned lines; one hit
on page 3 produced 123. The ratio of hits to boxes is 1 : 33.

---

## 3. The experiment

### 3.1 The exact code change

One constant, one counter, three resets, two call sites — **sixteen added lines and two replaced
statements**, in `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`:

```diff
@@ -518,6 +518,20 @@   (after PAGE_POSITION_ON_ANCHOR)
+    /**
+     * HOW MANY ZERO-GAP ANCHORS A PAGE MUST HAVE BEFORE THE ZERO-GAP RULE MAKES THE PAGE ABSOLUTE.
+     *
+     * <p>1 is the shipped behaviour and the value every measurement in the tree was taken at: one
+     * line that misses its own y makes the whole page a set of absolutely positioned boxes.
+     *
+     * <p>Measured 18 Dec on 041122-Account_Opening_Form page 9: ONE line ("Annexure-2", err
+     * 20.24 pt) tripped the rule and 62 of the page's 63 body lines became anchored text boxes.
+     * A higher value keeps the page flowing until the rule has fired that many times, so a single
+     * placement decision no longer takes a whole page out of the flow.
+     */
+    private static final int ZG_ESCALATE_AT =
+            Integer.parseInt(System.getProperty("p2w.zgescalate", "1"));
+
@@ -2074,6 +2088,13 @@   (in Ctx, beside zeroGapAnchored)
+        /**
+         * How many times the ZERO-GAP rule has anchored a line on the page being written.
+         *
+         * <p>Counted so the rule's escalation to {@code ctx.positioned} can require more than one
+         * hit (see {@link #ZG_ESCALATE_AT}). Reset with {@code ctx.positioned} at every page.
+         */
+        int zeroGapEscalations;
@@ -2380, 2619, 3085   (the three page resets: each `ctx.positioned = false;` gains one line)
+            ctx.zeroGapEscalations = 0;
@@ -6057 (flowRow, zero-gap rule)
-                if (PAGE_POSITION_ON_ANCHOR) ctx.positioned = true;
+                if (PAGE_POSITION_ON_ANCHOR
+                        && ++ctx.zeroGapEscalations >= ZG_ESCALATE_AT) ctx.positioned = true;
@@ -7069 (flowFromBox, zero-gap rule)
-                if (PAGE_POSITION_ON_ANCHOR) ctx.positioned = true;
+                if (PAGE_POSITION_ON_ANCHOR
+                        && ++ctx.zeroGapEscalations >= ZG_ESCALATE_AT) ctx.positioned = true;
```

Both edits sit **after** the `anchorBox` call, so the line that misses its own y is still anchored at
its own y in every arm — the change narrows only the *page's* mode, never the offending line's
position. The two **wide-gap** escalations (5954/5978 in `flowRow`, 6938/6972 in `flowFromBox`) are
untouched, which is why this is the "only position the offending line" arm for the zero-gap rule and
not a global off switch.

Arms measured, one build: `-Dp2w.zgescalate=1` (control), `2`, `3`, `99` (never escalates from the
zero-gap rule). `-Dp2w.pagepos=0` already existed and disables all six sites; on `041122` it produces
a **byte-identical** document to `zgescalate=99` (VERIFIED: normalised `word/document.xml` sha256
`a8f53d35…` both), so the extreme arm needed no code at all.

### 3.2 The control is the shipped engine

VERIFIED:

* pristine tree → `ConvertOne 041122` → `pages=9`, page 9 `BUDGET written=12392 flow=12433 extra=79
  pinned=16 cellGrow=474 budget=16841`, and `-Dp2w.traceLines` on page 9 = **62 `anchorBox`, 1
  `flowFromBox`, 6 `table`** — every figure the 18 Dec agent file reports;
* my tree at `zgescalate=1` emits the **same normalised sha256** for `word/document.xml` as the
  pristine tree (`e258466a…`, 4 004 985 chars both);
* census page 9 = `anchor=62 anchorRule=1 anchorPos=61` — one hit, 61 positioned lines.

### 3.3 `041122`, page 9, one arm per row (all VERIFIED)

| arm | page 9 census (anchor / rule / pos) | `wps:txbx` on p9 | emitters on p9 (`traceLines`) | page 9 `BUDGET` | LO raw / merged |
|:--|:--|--:|:--|:--|:--|
| **N=1 (shipped)** | 62 / 1 / 61 | **62** | 62 anchorBox + 1 flowFromBox + 6 table | `written=12392 flow=12433 extra=79 pinned=16 budget=16841` | **9 / 9** |
| **N=2** | 60 / 2 / 58 | **60** | 60 anchorBox + 1 flowFromBox + 1 flowRow + 6 table | `written=12283 flow=12673 extra=158 pinned=16 budget=16841` | **9 / 9** |
| **N=3** | not measured (no corpus build at this arm) | **39** | 39 anchorBox + 18 flowFromBox + 2 flowRow + 6 table | `written=12701 flow=13113 extra=1580 pinned=16 budget=16841` | **9 / 9** |
| **N=99 (only the line)** | 5 / 5 / 0 | **5** | 11 anchorBox + 104 flowFromBox + 31 flowRow + 18 table (all passes) | `written=16350 flow=16841 extra=3476 pinned=16 budget=16841` → `AUTOPAGE exact=16350 google=19826 budget=16841 auto=24813`, `writtenTw=16441` | **9 / 9** |

**How many of the 63 stay in the flow.** Control: **1** of 63 (the `flowFromBox` line); 62 are
anchored boxes. N=2: **3** of 63 — two of the 62 boxes come back (one of them a two-field row, which
`flowRow` writes as one paragraph, which is why the trace shows 62 lines where the control shows 63).
N=3: **24**. N=99: **58** of 63.

**The per-page ledger, whole document.** Only **pages 3 and 9** move at all; every other `BUDGET` line
is identical to the digit in all four arms (VERIFIED):

| page | N=1 | N=2 | N=3 | N=99 |
|--:|:--|:--|:--|:--|
| 3 | `6363 / 6308 / 632 / 7` | `6219 / 6308 / 632 / 7` | `5947 / 6308 / 711 / 7` | `5029 / 16841 / 1027 / 7` |
| 9 | `12392 / 12433 / 79 / 16` | `12283 / 12673 / 158 / 16` | `12701 / 13113 / 1580 / 16` | `16350 / 16841 / 3476 / 16` |

(`written / flow / extra / pinned`, budget 16 836 on page 3 and 16 841 on page 9.) **Both pages stay
far under budget in every arm**: page 9's sum is `12 457` at N=2 against `16 841` — **4 384 tw
(219 pt) of slack** — and `19 842` only at N=99, where the arm finally fires. Page 3's 144-twip move at
N=2 is the one line that moved from the positioned path to the rule's own path (`anchorPos` 123 → 122,
`anchorRule` 1 → 2); its box count is unchanged at 124 and its sum is 6 858 of 16 836. **I did not
chase the 144 twips further.**

### 3.4 The miss does not stay on one line — it is inherited (all VERIFIED)

The engine's own positioner error on page 9, `flowAfter − y` from `-Dp2w.traceLines`, for the lines
the flow wrote:

| arm | flowed lines | median abs(flowAfter − y) | max | > 2 pt | > 6 pt |
|:--|--:|--:|--:|--:|--:|
| N=1 | 1 | **0.01** | 0.01 | 0 | 0 |
| N=2 | 2 | **20.22** | 20.22 | 1 | 1 |
| N=3 | 20 | **4.08** | 20.22 | 19 | 1 |
| N=99 | 135 | **4.03** | 31.69 | 101 | 30 |

The single flowed line at N=2 is the row at `y=78.42`, and it lands **20.22 pt** below its own y — the
same miss `Annexure-2` had (20.24 pt). **That is the mechanism that makes the count threshold inert:**
the flow's y model is wrong by the whole miss, so the *next* line it writes inherits the miss and
trips the same ≥ 6 pt rule, which is why N=2 is re-tripped by the very next row and N=3 keeps only 20 of
them.

### 3.5 The render: the positions are what the flag is buying (all VERIFIED)

LibreOffice render of the **merged** (shipped-form) `.docx`, page 9, matched against the source PDF on
the 18 labels that appear exactly once in the page's top band (y < 330 pt), matched by text and by
nearest x — a form page repeats its labels, so a text-only match pairs the wrong instances and the
control's own median comes out at 5.4 pt instead of 3.66:

| arm | median dy (18 labels) | range | colliding line pairs | lowest ink on p9 |
|:--|--:|:--|--:|--:|
| source PDF | — | — | — | 843.4 / 841.9 |
| **N=1** | **+3.66** | +1.82 … +4.74 | **0** | 839.1 |
| **N=2** | **+3.66** | +1.82 … +4.74 | **0** | 839.1 |
| N=3 | +0.76 | −2.74 … +4.74 | 0 | 839.1 |
| **N=99** | **−117.20** | −192.65 … +4.74 | **8** | **415.1** |

The constant **+3.66 pt** in the control is the renderer's own offset on this document (every label
carries it, including the anchored `Annexure-2` at +4.74); it is not a defect and it is the noise floor
of this measurement. N=99 destroys the page: `G-OTHERS` −192.65, `F-LETTER ISSUED BY NATIONAL
POPULATION` −177.04, `D-UID (AADHAAR)` −161.54, and the page's ink stops at **y 415.1** — the content
that filled the sheet now occupies its top half.

`position.py` (the repo's own instrument) on the same document, whole document, for completeness:
`share` 0.082 at N=1, 0.033 at N=2, 0.053 at N=3, 0.032 at N=99 — **and I do not use it as evidence
here**, because this document scores 8 % at the shipped engine too: the instrument's noise floor on a
1 pt form with duplicated labels exceeds the effect. It is reported so nobody reads its absence as an
omission.

---

## 4. The corpus blast radius (244 documents, VERIFIED unless marked)

Built with `ConvertAll` over the whole corpus at each arm, 244/244 converted, then `word/document.xml`
hashed per document.

### 4.1 Which documents the rule can touch at all

From the engine's own positioner census (`-Dp2w.census`, one line per page write):

| measure | value |
|:--|--:|
| documents in the corpus | 244 |
| documents where the **zero-gap rule fired at least once** (`anchorRule > 0`) | **15** (6.1 %) |
| documents with **any** line written in positioned mode (`anchorPos > 0`) | **22** |
| zero-gap hits, corpus total | **34** |
| lines written in positioned mode, corpus total | **1 118** |

The 15, by positioned lines: `Prakashan_Print_Fidelity_Handbook` 361, `041122-Account_Opening_Form`
184, `Account_Opening_Form_Fillable_filled` 184, `eq-matrix-05` 68, `policy-2col-spanning-section-heading`
61, `academic-paper-ieee-2col-abstract` 50, `69_two_col_legal_numbered_clauses` 34,
`legal-lineno-table-04` 21, `eq-inline-01` 9, `323_credit_card_statement` 7,
`322_mutual_fund_factsheet` 5, `legal-pleading-us-02` 4, `80_gstin_pan_cin_ifsc_table` 4,
`311_fir_police_form` 2, `353_admit_card` 0 (5 hits, page already positioned).

### 4.2 What actually changes

| arm | `word/document.xml` changed | documents | engine page count changed | LibreOffice page count changed |
|:--|--:|:--|:--|:--|
| **N=2** | **7 / 244** | `041122`, `Fillable`, `Prakashan`, `eq-matrix-05`, `policy-2col-spanning-section-heading`, `311_fir_police_form`, `80_gstin_pan_cin_ifsc_table` | **0** | **0** |
| **N=99** | **11 / 244** | the above + `69_two_col_legal_numbered_clauses`, `322_mutual_fund_factsheet`, `323_credit_card_statement`, `eq-inline-01` | **0** | **1 — `Prakashan` 10 → 11** |

The 233 (resp. 237) documents whose bytes are unchanged cannot change their LibreOffice count, so the
LibreOffice leg is closed by construction for them; the 11 changed documents were each rendered in all
three arms (VERIFIED): `041122` 9/9/9, `Fillable` 9/9/9, `Prakashan` 10/10/**11**, and
`311_fir_police_form`, `322`, `323`, `69_two_col`, `80_gstin`, `eq-inline-01`, `eq-matrix-05`,
`policy-2col` all **1/1/1**.

### 4.3 The two regressions, both measured

**(a) `311_fir_police_form` loses a line of text at N=2 — the narrow arm, not only the extreme one.**
VERIFIED by `<w:t>` multiset over the emitted `word/document.xml`:

| document | words at N=1 | N=2 | N=99 |
|:--|--:|:--|:--|
| `041122-Account_Opening_Form` | 7 896 | **lost 0** | **lost 0** |
| `Account_Opening_Form_Fillable_filled` | 7 911 | lost 0 | lost 0 |
| `Prakashan_Print_Fidelity_Handbook` | 4 094 | lost 0 | lost 0 |
| **`311_fir_police_form`** | 232 | **lost 14** | **lost 14** |
| `322_mutual_fund_factsheet` | 213 | lost 0 | lost 23 |
| `323_credit_card_statement` | 161 | lost 0 | lost 29 |
| `policy-2col-spanning-section-heading` | 551 | lost 0 | lost 7 |
| `eq-matrix-05`, `69_two_col`, `80_gstin`, `eq-inline-01` | — | lost 0 | lost 0 |

The 14 words are the whole last line: the control's tail text ends *"…by Inspector R. Naik. **Copy
forwarded to: Superintendent of Police, Bengaluru Urban; Court of the V JMFC, Bengaluru.**"*; at N=2 and
N=99 it ends *"…by Inspector R. Naik."* — `forwarded`, `JMFC` and two of four `Bengaluru` are simply
gone (VERIFIED by string count on the raw XML: `forwarded` 1 → 0).

**The mechanism, measured:** with the page flowing, `311`'s one page stops being short —
`BUDGET written=8583 flow=8734 extra=1660 pinned=792` at N=1 becomes `written=16090 flow=16243
extra=1982 pinned=792` at N=2, i.e. `18 864` against `16 836` — so `AUTOPAGE exact=16090 google=18072
auto=14513` fires and the rewrite drops the line. The narrowing does not lose text itself; it makes the
page visible to a rewrite that does, on a page that was never over the sheet. That is still a
regression caused by the change, and it is exactly the `04_chars_missing` class the corpus gate
refuses.

**(b) `Prakashan_Print_Fidelity_Handbook` gains a LibreOffice page at N=99** (10 → 11, source 10) — a
new refusal on the leg the 18 Dec relay required to stay at zero, the same disqualification that
stopped arms 1+2+3 and 2b.

---

## 5. What a corpus-wide test would have to prove before this could land, and what I could not close

### 5.1 The test

The change is a **layout** change, so the bar is the one the tree already states, and all of it must
pass **at the same time**:

1. **`regress.py --check`** — `docx: no document worse than baseline` and `txt: no document worse than
   baseline` over all 244, the debt/ratchet table unchanged, and the `google-safe` construct check
   clean. **N=2 fails this today**: `311_fir_police_form` loses 14 words, which the txt/docx legs
   compare and the page-count leg cannot see.
2. **LibreOffice refusals at zero** — 244 documents, `soffice` page count == source page count for
   every one. **N=99 fails** (`Prakashan` 10 → 11). N=2 passes (0 new refusals, and 237 documents
   byte-identical).
3. **Position, per document, against its own baseline** — not a corpus average. `position.py --json`
   with `--baseline` (or `18_displacement`), because the whole point of the change is where text
   lands. The evidence in §3.5 says the direction is wrong for every document the change touches, but
   I measured it on **one** document; a landing run needs all 7.
4. **A Google round trip** — `gverify.py --report` / `--matrix`, five Drive renders of the
   Google-refused set at minimum, because the only claim in favour of the change is a page count and
   **the page count is Google's**. `regress.py`'s own text is explicit that a PASS it issues covers
   the LibreOffice leg only. **I could not run this: no Drive access.**
5. **The two numbers the change is supposed to move must move.** On the ledger they do not: at N=2
   page 9 reads `12 457` of `16 841`, i.e. the page-fit test still cannot see the page, so there is
   **no mechanism** by which `041122`'s Google count could change from 12. That is an argument from
   the ledger, not a measurement, and it is the strongest reason to expect a Drive pass to return 12
   again.

### 5.2 What I could not close

1. **No Google measurement.** Every Google number in this report (12/9, 12/9, 12/10, 2/1, 2/1) is
   READ from `benchmarks/gverify/*.json`. Whether any arm moves a Google page count is unmeasured, and
   the ledger says none can.
2. **`position.py` is not usable on `041122`** (8 % share at the shipped engine), so the positional
   evidence in §3.5 is my own label matcher on the 18 unique labels of one page, not the repo's
   instrument over the corpus. The 4 documents that lose text at N=99 and the 7 whose bytes move at
   N=2 were **not** run through `18_displacement`.
3. **Why `Annexure-2` misses its own y by 20.24 pt** is still unexplained — the same open question the
   18 Dec agent file left. This report measures the consequence of the miss, not its cause.
4. **The 144-twip move on `041122` page 3** (written 6 363 → 6 219, `overheadTw` 55 → 0, box count
   unchanged at 124) is measured and not explained.
5. **`pinnedBoxes` vs the positioned branch** (the 5499 read) was read, not byte-diffed on a document
   where a pinned paragraph sits on a positioned page.
6. **The merged carrier form.** `corpus-convert.py` folds consecutive `anchorShape` carriers after the
   write (`_merge_carriers`, 179 folded on `041122`), and the adversarial audit is right that this
   makes any per-*paragraph* charge argument about the raw document describe bytes Google never saw.
   I therefore quote the ledger (raw) and the render (merged) separately and claim nothing that
   depends on conflating them; the page-9 box counts above are `wps:txbx` counts, which the merge does
   not change (62 raw and 62 merged).

---

## 6. VERIFIED vs READ

**VERIFIED — I ran it in this pod and it printed that:**

* the clone builds (`build-engine.sh`, 7–8 s) and `corpus-fetch.sh` puts **244 PDFs, 0 missing** on
  the pod;
* `ConvertOne 041122` reproduces the store's finding exactly: `pages=9`, page 9
  `12392/12433/79/16`, trace `62 anchorBox + 1 flowFromBox + 6 table`, census `62/1/61`;
* my gated tree at `zgescalate=1` emits a byte-identical `word/document.xml` to the pristine tree
  (normalised sha256 `e258466a…`);
* the four arms' page 9 ledgers, box counts, emitter censuses and whole-document `BUDGET` lines
  (§3.3), and that **only pages 3 and 9** move;
* the positioner error `flowAfter − y` for every flowed line of page 9 in all four arms (§3.4);
* the LibreOffice page counts, raw and merged, for `041122` in all four arms (9/9 every time) and for
  the 11 changed corpus documents in three arms (`Prakashan` 10 → 11 at N=99);
* the page-9 render comparison on 18 unique labels, the 8 colliding pairs and the 415.1 pt ink floor
  at N=99 (§3.5);
* `-Dp2w.pagepos=0` and `-Dp2w.zgescalate=99` produce byte-identical documents on `041122`;
* the corpus census: **15 / 244** documents with a zero-gap hit, **22 / 244** with positioned lines,
  **34** hits, **1 118** positioned lines;
* the corpus hash diff: **7 / 244** changed at N=2, **11 / 244** at N=99, **0** page-count moves;
* the `<w:t>` text diff: `311_fir_police_form` loses **14 words** at both arms, and the `forwarded`
  string is absent from the raw XML;
* `position.py` on `041122`: share 0.082 / 0.033 / 0.053 / 0.032.

**READ — quoted from the tree, not executed:**

* every `DocxWriter.java` line number in §1 and §3 (pristine `HEAD`: the field 2062; the reads 5499,
  5509, 5527; the resets 2380/2619/3085/4517/4636; the writes 5954, 5978, 6060, 6938, 6972, 7072;
  `anchorBox` 5164; `pinnedBoxes` 5907; `fitPage` 1656; the charge sites 6153/7117;
  `googleLineExcessTw` 6461; `PAGE_POSITION_ON_ANCHOR` 518 with its javadoc at 506-517;
  `ZERO_GAP_FLOOR_PT` 521; `ZERO_GAP_ANCHOR` 483-490);
* the flag's justification — *51 flowed lines and 27 anchored boxes on one page, 21 overlaps, median
  |dy| 105.7 pt* on `policy-2col-spanning-section-heading` (javadoc 515-516);
* the 29 Nov `ZGLATCH` table and its conclusion (that file's §2-§3);
* `benchmarks/gverify/*.json`: the five Google page counts 12/12/12/2/2 and their engine stamp;
* `corpus-convert.py`'s `_merge_carriers` and `merge-anchor-carriers.py`'s description of what the
  merge folds.

---

## 7. Reproduce

```
git clone https://github.com/kavopdf/app && cd app
bash tools/p2w-bench/build-engine.sh
bash tools/p2w-bench/corpus-fetch.sh            # 244 PDFs, 0 missing

# control ledger for page 9 (must print 12392/12433/79/16):
cd tools/engine-verify && java -Dp2w.debugBudget=1 -Dp2w.debugFlow=1 \
  -Dp2w.traceLines=/tmp/t1.txt -cp "out:libs/aar/classes.jar:libs/aar/assets:libs/bcprov.jar:libs/bcpkix.jar:libs/bcutil.jar" \
  ConvertOne /scratch/work/p2w/corpus/041122-Account_Opening_Form.pdf /tmp/o1

# the change (section 3.1), then one build serves every arm:
#   -Dp2w.zgescalate=1   shipped           p9 extra=79    txbx=62   LO 9
#   -Dp2w.zgescalate=2   two hits           p9 extra=158   txbx=60   LO 9
#   -Dp2w.zgescalate=3   three hits         p9 extra=1580  txbx=39   LO 9
#   -Dp2w.zgescalate=99  only the line      p9 extra=3476  txbx=5    LO 9, ink floor 415.1
#   -Dp2w.pagepos=0      all six sites off  byte-identical to zgescalate=99 on 041122

# the shipped form (the pipeline folds the carriers after the write):
python3 tools/p2w-bench/merge-anchor-carriers.py <dir with the .docx>
# the corpus blast radius:
#   ConvertAll over 25 shards of 10 with -Dp2w.census=<file> at each arm, then
#   sha256(word/document.xml) per document and diff the arms
```

---

## 8. The one-line conclusion for the pipeline

**Do not land a count threshold on the zero-gap escalation.** N=2 is inert on the page it was proposed
for (2 boxes of 62, 4 384 tw still under budget, LibreOffice unchanged) and costs
`311_fir_police_form` a line of text. N=3 displaces 19 of 20 flowed lines by more than 2 pt on
`041122` page 9. N=99 reproduces the 105.7 pt failure the flag exists to prevent, measured on this
document as **median −117.20 pt, worst −192.65 pt, 8 collisions**, and adds a LibreOffice page to
`Prakashan`. The lever the ledger actually wants is still the one the 18 Dec agent file named: the
4 898 tw of page 9 that sit in absolutely positioned boxes cannot be paid by the flow, so the page
count question is not a question about `PAGE_POSITION_ON_ANCHOR` — it is a question about whether a
page written 62-boxes-absolute can be 26.4 pt shorter, which no threshold on this flag touches.

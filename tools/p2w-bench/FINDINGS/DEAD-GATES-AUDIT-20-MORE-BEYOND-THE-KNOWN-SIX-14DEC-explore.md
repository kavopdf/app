# Dead-gate audit of the page model — 14 new dead gates, one six-item dead chain, and the ones already spent

**15 Dec 2026 · read-only audit · repository `kavopdf/app` at `8801e85` (`git clone --depth 1`) ·
engine tree `ee5a5b45773ee07f` (the commit the store's 244 Google rows were taken on) ·
nothing built, nothing converted, nothing modified, nothing committed.**

Scope: every gate in the page-model path of `app/src/main/java/com/kavopdf/app/engine/` —
`DocxWriter.java` (10,276 lines) and `PdfToWord.java` (10,576 lines) — plus a census of the other
nine files in that directory, which turned out to hold no page-model gates at all (their unreferenced
methods are all public entry points called from outside `engine/`; the census is in §7).

The six known dead gates are **not** re-derived here. They are used as the pattern, and §5 reports
only what is **new** about them: one of them has a transitive consequence nobody has written down
(a six-item dead chain, and a per-page ledger the code's own comment says exists and does not), and
one has a new, unmeasured consequence in a second arm.

---

## 0. Method, and what this audit is not

Every claim below is a claim about the source, and each carries `file:line` plus the grep that proves
it. Three mechanical sweeps were run over both files:

1. **Method census** — every method declaration, with its whole-repo call count
   (`grep -rn '\b<name>\s*(' --include=*.java app/src`). A declaration with exactly one occurrence has
   no call site.
2. **Local-variable census** — every declaration of a primitive/`String` local whose identifier does
   not appear on any other line of the file (this is the `roomTw` class). Also run in the weaker form
   "appears only on its own declaration line", to catch multi-line initialisers.
3. **Field census** — every class/`Ctx` field whose identifier appears only at its declaration.

Plus a hand pass over the page-count path: `fitPage` (:1380–1460), `pageBody`'s measure→rewrite→shave
ladder (:2085–2740), the eight `shave*` functions (:787–1330), `columnPage`/`rowColumnEdges`
(:3459–3800), the row-height model (:8560–9460), the pin/`pageFits` pair (:5100–5450, :5630–5700) and
every `System.getProperty` read (58 of them).

**Not done, and this matters for reading the ranks:** the 244-document corpus is not in the
repository (`find . -name '*.pdf'` returns 159 files, all probe fixtures and `tools/engine-verify`
fixtures — no corpus), and the engine was not built. So *no page count in this document is mine*.
Every page count is either the store's (`benchmarks/gverify/*.json`,
`benchmarks/gverify-lo/*.json`) or a number quoted from a FINDINGS file, and is attributed where used.

### 0.1 A line-number caveat the next reader will need

The line numbers in the brief and in `TWO-DEAD-GATES-…-14DEC-relay.md` do **not** all match the tree
at HEAD (`8801e85`). Where they differ, this document gives the number **verified in the clone**, and
names the brief's number alongside it. Verified deltas:

| item | brief / 14 Dec relay | this tree | verified how |
|:--|--:|--:|:--|
| `BREAK_WHEN_UNFITTABLE` | :515 | **:515** | exact match |
| `return null` in `fitPage` | :1448 | **:1448** | exact match |
| `AUTOSLACK` gate | :2451 | **:2451** | exact match |
| `cellWrapLines` | :5766 | **:5766** | exact match |
| `roomTw` | :8253 | **:8237** | `grep -n roomTw` → 8237 (decl+read on the same line), 8238 (`wantTw` follows) |
| `p.pinned = true` | :5212 | **:5196** | `grep -n 'p.pinned = true'` → 5196 |
| `pageFits` | :5637 | **:5607** | `grep -n 'private static boolean pageFits'` → 5607 |
| `if (p.pinned) continue;` | :5641 | **:5625** | `grep -n 'if (p.pinned) continue'` → 5625 |
| the two `fit == null` repair blocks | :5384–5397, :6368–6382 | **:5368–5383, :6352–6367** | `grep -n 'fit == null'` → 5368, 5383, 6352, 6367 |
| the floored auto line | :317 | **:313–318** | `w:line="…lineOut…" w:lineRule="auto"` at :315–318 |
| `cell.split("\n", -1).length` | :9591, :9595 | **:9565, :9569** | `grep -n 'cell.split'` |

The four that match exactly are the four the brief names as *confirmed*. The drift is **+16 lines at
three** of the others and **+26 / +30 at two**, so it is not one insertion somewhere above them; the
most likely cause is that the relay was written against a tree that differs from this HEAD inside
several methods. Whatever the cause, every line number in this audit was read out of the clone and
then re-checked against it in one pass (120 `(file, line, expected-substring)` assertions, all
satisfied), not copied from a FINDINGS file.

---

## 1. The dead gates — master table

"Dead" = the condition cannot be true on any input, or the function has no call site, or the value it
computes is read by nothing. Ranked order is §4; this table is in source order.

| # | what | declared | used at | proof it is dead | class |
|:--|:--|:--|:--|:--|:--|
| D1 | `clipToPaper` — strict off-page glyph clip | `PdfToWord.java:3558` | **nowhere** | `grep -rn '\bclipToPaper\b' --include=*.java app/src` → **1 line, the declaration** | helper declared, never called |
| D2 | `dropCap` — drop-cap exclusion from the column band | `DocxWriter.java:3325` | **nowhere** | `grep -rn '\bdropCap\b' --include=*.java app/src` → **1 line, the declaration** | helper declared, never called |
| D3 | `pageColumnsOld` — column division of the page | `DocxWriter.java:4213` | **nowhere**, and its body is unreachable | grep → 1 line; body opens `if (true) return new int[]{1, 0};` at `:4220` | dead function + unreachable code |
| D4 | `slackTw` — page's remaining room | `DocxWriter.java:8234` | only by `roomTw` (`:8237`), itself dead | `grep -n 'slackTw'` → 8234, 8237 | `Math.max`/subtraction result never used |
| D5 | `rowExcessTw` — ruled-row excess the gap must hold | `DocxWriter.java:8233` | only by `roomTw` (`:8237`) | `grep -n 'rowExcessTw'` → 8233, 8237 (+ an unrelated local at 8560) | value never used |
| D6 | `ctx.spacerSplitTw` — the cumulative spend ledger | `DocxWriter.java:1680` | written `:3049`, `:8269`; **read only** at `:8237` (dead) | `grep -n 'spacerSplitTw'` → 1680, 3049, 8237, 8269 — **every read is the dead one** | write-only field |
| D7 | `ctx.pageInkBottomPt` — the page's lowest ink | `DocxWriter.java:1675` | written `:3046`; **read only** at `:8234` (dead) | `grep -n 'pageInkBottomPt'` → 1675, 3046, 8234 | write-only field |
| D8 | `pageInkBottom(page)` — per-page scan feeding D7 | `DocxWriter.java:4166` | called only `:3046` | same grep; the call's only consumer is D4→`roomTw` | live call, dead value |
| D9 | `pageRuledRows(page)` — per-page scan feeding D5 | `DocxWriter.java:4154` | called only `:3048` | `grep -n 'pageRuledRows'` → 3048, 4154, 8232 (a comment) | live call, dead value |
| D10 | `FIT_RESERVE_TW` — the fit reserve the comment names | **never declared**; `fitReserveTw` reads a literal at `:2651` | `:2697`, `:2704` | `grep -n 'FIT_RESERVE_TW'` → **`:2642` only, inside a comment**. The live value is `Integer.parseInt(System.getProperty("p2w.fitreserve", "96"))`, and `:2644–2649` reports 96 as one of the six values that **fail** | constant named in the doc, absent from the code |
| D11 | `cellWrapHits` — the counter for the cell-wrap repair | `DocxWriter.java:1734` | **nowhere** — never even incremented | `grep -rn '\bcellWrapHits\b' --include=*.java app/src` → **1 line, the declaration** | dead instrument |
| D12 | `autoFloorHits` — counter for the floored auto box | `DocxWriter.java:263` | incremented `:315`; accessor `:322` | `grep -rn 'autoFloorHits'` → 263, 315, 322 — the accessor `autoFloorHits()` has no caller | write-only counter |
| D13 | `anchorClamped` — counter for the anchor clamp | `DocxWriter.java:325` | incremented `:7749`; accessor `:327` | `grep -rn 'anchorClampedHits'` → 327 only, the declaration; no caller | write-only counter |
| D14 | `TICK_ASPECT_MAX` — the tick-stroke aspect test | `DocxWriter.java:6486` | **nowhere** | `grep -rn '\bTICK_ASPECT_MAX\b'` → 1 line, the declaration | dead constant, **deliberately superseded** (§2.1) |
| D15 | `tightRows` — whole-run row-spacing test | `PdfToWord.java:10410` | **nowhere** | `grep -rn '\btightRows\b'` → `:10410` (declaration) and `:9889` (**a comment**: *"tightRows asked the spacing question of the entire run"*) | dead helper, **superseded** (§2.1) |
| D16 | `pageEdges` — y-flip of the page's rules | `PdfToWord.java:9344` | **nowhere** | `grep -rn '\bpageEdges\b'` → 1 line, the declaration | dead duplicate of the live block at `:1346–1353` (§2.1) |
| D17 | `cellTextAt` — text+position cell match | `PdfToWord.java:8710` | **nowhere** | `grep -rn '\bcellTextAt\b'` → 1 line, the declaration | dead helper, **not page count** (§2.1) |
| D18 | `cellAt(List<List<Float>>, r, c)` | `PdfToWord.java:8691` | **nowhere** | `grep -rn 'cellAt('` → `:8691` (this one), `DocxWriter:9104` and `DocxWriter:9888` (a **different** two-arg `cellAt(Table,r,c)`) | dead helper |
| D19 | `p2w.wrapgate` — the wrap gate's budget multiplier | property read `DocxWriter.java:5790` | inside `cellWrapLines` only | `grep -n 'wrapgate' DocxWriter.java` → **1 line**, and that line is inside the function with no call site | property whose branch cannot fire |
| D20 | `pageColumns` — the `w:cols` division | `DocxWriter.java:4198` | called (live) | body is `return new int[]{1, 0};` — parameter `page` unread; the constant is returned for every page | live call, constant answer (§2.1) |

D4–D9 are one chain, not six findings: `pageInkBottom(page)` and `pageRuledRows(page)` are computed
for every page so that `slackTw` and `rowExcessTw` can be computed, so that `roomTw` can be computed,
so that **nothing** can be. §5.1 is the finding; the six rows are the evidence.

---

## 2. What each dead gate was written to do, quoted from its own comment

**D1 `clipToPaper` (`PdfToWord.java:3475–3557`).** *"Drops the glyphs the page draws OUTSIDE the box a
reader is shown. … A producer that writes its overflow past the bottom of the page … therefore hands
every one of those glyphs over as if the reader could see them. … `itr-computation-with-slab-table`
draws a note and a signature block at y 894-988 on an 841.9 pt sheet … the flow needs 17782 twips for
16836 of paper, and 'Computation prepared on 12 August 2026' and 'Page 1 of 1' end up on a second page
mid-sheet. `350_question_paper` draws fourteen blocks below its 841.9 pt sheet … which is why that one
page becomes three."*

**D2 `dropCap` (`DocxWriter.java:3317–3324`).** *"True for a decorative initial: one narrow glyph where
a column's first line would be. … `annual-review-2col-uneven-columns` opens with a 6 pt 'K' drop cap
drawn on the masthead's own baseline. It is a single narrow box, so it is not a column line - but it is
inside column 0, so counting it when the band is measured drags the band's top up over the masthead,
and the masthead then reads as full-width content INSIDE the columns and **the page is refused**."*

**D3 `pageColumnsOld` (`DocxWriter.java:4214–4218`).** *"REVERTED to single column. Emitting `w:cols
w:num` does divide the page, but every paragraph's `w:ind w:left` is measured from the PAGE edge, not
from its column's edge, so inside a narrow column the indent exceeds the column width and the text
wraps one character per line."*

**D4–D9, the spacer guard (`DocxWriter.java:8207–8212`, `:1676–1679`).** *"THE GUARD. The page has
room if the source's lowest ink leaves at least the gap we are about to hand Google, plus the row
excess the table itself will incur … Where it does not, the paragraph is written exactly as before and
the document is byte-identical to the engine that had no split at all."* And on the field:
*"Twips of table gap already spent as `w:before` on this page. **The guard is cumulative: a page with
two tables spends its slack once, not twice.**"* Neither statement is true of the code.

**D10 `FIT_RESERVE_TW` (`DocxWriter.java:2644–2649`).** *"300 twips (15 pt) is measured, not guessed.
… `bank-statement-5-pages` ends 24 twips over the paper and LibreOffice answers with a page break on
all five sheets (5 pages in, 10 out). Swept on that document with the reserve applied to every page:
2, 12, 24, 48, 96 and 144 twips all still render 10 pages, 300 renders 5. So the renderer needs more
than 7.2 pt of slack on a sheet the model calls full, and 15 pt is the first value that holds."* The
code uses **96**.

**D11 `cellWrapHits` (`DocxWriter.java:1731–1734`).** No comment of its own; it sits in `Ctx` beside
the other page counters, and its only plausible purpose is to count the times `cellWrapLines` fired.
It is never incremented, which is independent evidence that `cellWrapLines` was never wired to
anything.

**D19 `p2w.wrapgate` (`DocxWriter.java:5782–5789`).** *"THE GATE: a line the cell can hold is not
wrapped, whatever its words look like. 3.0 rather than 1.0 … Measured: at 1.02 the gate lets
`06_rect_paid_stamp_red_transparent` through and costs it `47_margins`; at 3.0 that document is
untouched and `350` keeps its gain."* The measured gate protects nothing, because the function it
gates never runs.


### 2.1 Dead, but explained — do not "arm" these

Six of the twenty are dead for a reason that is written down next to them, and a later run that
"revives" one of them would be undoing a measurement. They are in the table because a deadness audit
that omitted them would be incomplete, not because they are arms.

**D14 `TICK_ASPECT_MAX` (`:6486`).** The javadoc above the tick constants says the marks are *"each at
most 6x6 pt and stroke-like (`short/long <= 0.75` - a square module is 1.0)"* — and the constant is
never read. It is not an oversight: `isTickStroke` (`:6559`, javadoc at `:6550`) says in as many words
*"NOT the .txt writer's `short/long <= 0.75` test, because the box is not the same box:
`PdfToWord.emitStroke` grows a stroke's box by half the line width, so a 2x2 pt diagonal tick … arrives
here as a 2.8 x 2.8 square and passes for a square module"*, and tests for a **diagonal freeform
segment** instead. The constant is a leftover from the superseded test. Page-count reach: none.

**D15 `tightRows` (`PdfToWord.java:10410`).** Superseded on purpose, and the replacement says so at
`:9887–:9890`: *"End the run at a loose pair instead of rejecting the whole run. `tightRows` asked the
spacing question of the entire run, so on a fee receipt - where the key/value fields sit 26 pt and
32 pt above an 18 pt item grid - the page was one run and one loose pair above the grid discarded the
invoice with it."* The live test is `rowGapOk` per adjacent pair. This one **is** page-model relevant
(it decides whether a block of lines becomes a table at all) and it is dead, so it is the one entry in
this subsection worth a second look if a table-detection defect is ever suspected — but reviving it
means re-introducing the whole-run rejection the comment measures as a lost invoice.

**D16 `pageEdges` (`PdfToWord.java:9344`).** Byte-for-byte the same two loops as the live inline block
at `:1346–1353` (the `pageH - h[0]` y-flip for horizontal rules, `pageH - v[2]` / `pageH - v[1]` for
vertical). Dead by duplication, and the live copy is the one `findTables` is called with (`:1354`).
Page-count reach: none.

**D17 `cellTextAt` (`:8710`).** *"True when a line agrees with a cell on text and face AND on where it
was drawn. A key with no position in it says two different lines are one line; that is how 60
characters went missing over four documents."* This is `04_chars_missing`, not page count, and no live
equivalent was found — it is a genuinely unwired repair, just not one for this class.

**D18 `cellAt(List<List<Float>>, r, c)` (`:8691`).** The grid accessor of the table-building pass; the
writer has its own `cellAt(PdfToWord.Table, r, c)` (`DocxWriter.java:9888`, called `:9104`), which is a
different function on a different type. Dead by supersession, no page-count reach.

**D20 `pageColumns` (`:4198`).** Not dead as a function — it is called — but its body is
`return new int[]{1, 0};` and its `page` parameter is never read, so the `w:cols` construct is
unavailable to this writer by construction. The decision it used to make now lives in `columnPage()`
(`:3459`), which writes a layout table instead (see §3, and `pageColumnsOld`, D3, whose body is
additionally unreachable behind `if (true)` at `:4220`).


---

## 3. Which of the 15 Google refusals each could plausibly move

The 15, with the store's page counts (`benchmarks/gverify/*.json`, `superseded.checks.01_page_count`).
Source counts for the three multi-sheet forms are inferred from `extra_pages` and are marked *(inf.)*.

| document | source → Google | LO |
|:--|:--|:--|
| `041122-Account_Opening_Form` | 9 *(inf.)* → 12 | 10 |
| `Account_Opening_Form_Fillable_filled` | 9 *(inf.)* → 12 | 10 |
| `Prakashan_Print_Fidelity_Handbook` | 10 *(inf.)* → 13 | 10 |
| `300_prescription_rx` | 1 → 2 | 1 |
| `330_cad_drawing_sheet` | 1 → 2 | 1 |
| `363_warranty_card` | 1 → 2 | 1 |
| `401_trifold_brochure` | 1 → 2 | 1 |
| `59_landscape_mixed_portrait` | 2 → 3 | 2 |
| `bus-timetable-station-left-times-right` | 1 → 2 | 1 |
| `eq-matrix-05` | 1 → 2 | 1 |
| `itr-computation-with-slab-table` | 1 → 2 | 1 |
| `newspaper-2col-fullwidth-headline` | 1 → 2 | **2** |
| `price-list-2col-dense-right-aligned` | 1 → 2 | 1 |
| `price-list-right-aligned-amounts` | 1 → 2 | 1 |
| `script-devanagari-heavy-08` | 1 → 2 | 1 |

**D1 `clipToPaper` → `itr-computation-with-slab-table`.** The one dead function in the tree that names
a document that is still refused, and names the twips. Two independent checks that its premise still
holds on this engine: today's refusal map gives itr's model as `written 16773 / extra 866`
(`FINDINGS/REFUSAL-MAP-OF-THE-15-GOOGLE-REFUSALS-15DEC-agent.md` §11), i.e. a judged Google flow of
**17639 twips against 16836** — 143 twips from the `17782` the dead javadoc quotes. The two blocks the
javadoc says are being charged (y 894–988, i.e. 52–146 pt below the sheet) are 1040–2920 twips of
content. If they were being dropped, `written` would read ≈15,800, not 16,773. **That is the strongest
single inference in this audit and it is still an inference:** the live clip (`onPage`,
`PdfToWord.java:3495`) uses the **CropBox with one em of slack** and the dead one uses the
**MediaBox with 0.5 pt**, so they are not the same test and I cannot settle from source alone whether
`onPage` is dropping these glyphs and the 16,773 has another cause.

**D2 `dropCap` → none of the 15.** Its javadoc names `annual-review-2col-uneven-columns`, which is not
refused today. The two column-format documents among the 15 are
`newspaper-2col-fullwidth-headline` and `401_trifold_brochure`, and both have measured mechanisms that
are not a drop cap: a band row the model places 118 pt too high (§12 of the refusal map) and an
anchored rectangle on every anchor construct (§3 of the same). So D2 is certain and cheap and its
plausible page-count reach is **zero documents in the class** — its value is as a guard on a page that
would otherwise be refused, not as an arm.

**D3 `pageColumnsOld` / D20 `pageColumns` → none directly, but the column path is where
`newspaper-2col-fullwidth-headline` lives.** Because `pageColumns` returns `{1,0}` for every page, a
newspaper page can only be written as a layout table by `columnPage()` (`:3459`), and `columnPage`
refuses in eight places (`colRefuse`, declared `:3453`): `no-colleft` `:3469`, `empty-lefts` `:3486`,
`edges-collide` `:3489`, `edge-off-paper` `:3491`, `no-shared` `:3614`, `no-band` `:3643`,
`not-columns` `:3762`, `one-cell` `:3741` — plus one diagnostic-only call, `straddles-gutter`
`:3727`, which logs and does not refuse. A refusal there drops the page to one flow, which is the page-count class. Arming `pageColumnsOld` is the wrong arm
(its own comment says the indents would wrap one character per line); what is dead and worth knowing
is that **`w:cols` is unavailable to this writer by construction**.

**D4–D9 → any document with more than one table gap on a page.** With `roomTw` dead the split spends
70 % of *every* gap of ≥ 2 twips, and the only thing that could cap the page's total spend,
`ctx.spacerSplitTw`, is never read. Google honours `w:before` 1:1 and under-delivers `w:line` to
21.6 %, so each spent gap grows the page **in Google only** by ≈0.55 × gap with nothing accumulating
against the sheet. The candidates are the table-dense refusals with several gapped tables:
`300_prescription_rx`, `363_warranty_card`, `itr-computation-with-slab-table`,
`bus-timetable-station-left-times-right`, `price-list-2col-dense-right-aligned`,
`price-list-right-aligned-amounts`. **This is a mechanism, not a measurement** — the arm to build is a
per-page ledger, and it can only make a Google page *shorter*, so it cannot displace a page downward;
it can only pull ink up off the source y.

**D10 `FIT_RESERVE_TW` 96 → 300 → the 9 refusals the rewrite does not touch.** The `:2697` arm fires
when `writtenTw > pageBudgetTw - fitReserveTw` and shaves `over = writtenTw - (budget - reserve)`. At
the default 96 a page the model calls *exactly full* keeps **4.8 pt** of slack; the comment's own
sweep says the renderer needs **more than 7.2 pt** and holds at 15 pt. The arm therefore cannot clear
the refusal it was measured for, on the value in the tree — the AUTOSLACK defect class exactly, with
the threshold below the measured boundary instead of the units wrong. Note the scope: pages the
rewrite wrote take `p2w.autoreserve` = 400 (`:2663`), so the 96 governs only the **non-rewritten**
pages, which per the 14 Dec relay is 9 of the 16 refusals the rewrite does not fire on.

**D11–D19 → nothing on their own.** D11–D13 are instruments with no reader: they cannot move a page
and their deadness is *evidence* (D11 that `cellWrapLines` was never wired; D12 that the floored-line
arm's own counter has never been read by anything, which is why "3 LO refusals measured, not landed"
kept being re-derived). D14/D15/D16 are superseded by live code (§2.1). D17/D18 are the
`04_chars_missing` class, not page count. D19 cannot fire.

---

## 4. Ranked: what is worth arming next

Score = (a) certainty of deadness from the source alone, 0–10, × (b) likelihood of clearing Google
pages without displacing a page that fits, 0–10. (b) is deliberately harsh: an arm that can move a
clean document scores at most 6 whatever its ceiling.

| rank | gate | (a) | (b) | score | why it is here and not higher |
|:--|:--|--:|--:|--:|:--|
| **1** | **D1 `clipToPaper` (`PdfToWord.java:3558`)** | 10 | 6 | **60** | Certain dead (1 grep hit, the declaration). Names a document that is refused today, with the twips, and today's model is 143 twips from its figure. (b) capped at 6 only because the live `onPage` may already be doing it; **displacement risk is the lowest in the file** — it drops glyphs outside the media box, which no reader sees, so it cannot move a visible page. |
| **2** | **D10 `FIT_RESERVE_TW` = 300, not 96 (`:2651`)** | 10 | 5 | **50** | Certain that the named constant does not exist and that the live default is one of the six values the adjacent comment reports as failing. (b) capped at 5: it fires on **every** page the model calls full, so the 204 extra twips reach clean pages too — the exact shape that cost `341_shipping_manifest` and `academic-paper-ieee-2col-abstract` a check each when the reserve was global (`:2639–2643`). |
| **3** | **D4–D9, the dead spacer guard chain (`:8233`–`:8237`, `:1675`–`:1680`)** | 10 | 4 | **40** | Certain dead (six identifiers, every read is the dead one). (b) 4 because the mechanism is argued from the 21.6 % law and the 70 % fraction's own comment, not measured: no finding in the repository has ever isolated the spacer split's contribution to a page count. |
| 4 | D-judgedSlack (`:2496`) — new consequence of a known defect | 10 | 3 | 30 | The `cellUnpaidTw` term the rewrite test was given (`:2213`) was not given to the body-gap arm, so on `eq-matrix-05` the arm reads 3829 twips of *slack* on a page 75 twips *over* and refuses. Written down 13 Dec, **never measured**; and the companion arm on the same document made the LO leg worse (share@5 23.87 → 30.52). |
| 5 | D2 `dropCap` (`:3325`) | 10 | 2 | 20 | Certain dead, and its own javadoc says the page "is refused" without it — but the document it names is not in the 15, so its page-count reach inside the class is nil. Arm it as a guard, not as an arm. |
| 6 | D3/D20 `pageColumnsOld` / `pageColumns` | 10 | 1 | 10 | Certain dead and partly unreachable. Arming it is the wrong change by its own comment; its value is the *negative* fact that `w:cols` is unavailable, which tells the next run to look at `columnPage()`'s eight refusals instead. |
| — | D11–D13 counters, D14/D15/D16 superseded, D17/D18 other class, D19 dead property | 10 | 0 | 0 | Certain dead, no page-count path. Listed so no later run spends a slot on them. |

### The top three, with the line each arm goes in

**1. `clipToPaper` — `PdfToWord.java:3558`, to be called from the live clip site at
`PdfToWord.java:3525`** (`out = onPage(doc, index, out);`). The cheap discriminator first, and it costs
no corpus run: the function owns the only instrument for this question
(`:3579`, `-Dp2w.debugClip` prints `CLIP page= dropped= of= box=`), and that print cannot fire today
because it lives inside the function nobody calls. Build with `-Dp2w.debugClip=1` on
`itr-computation-with-slab-table` alone: if it prints `dropped=0`, the glyphs are already gone and the
arm is inert (say so and stop); if it prints a non-zero count, the tight clip is the arm and the
prediction is 2 pages → 1 on itr, with no visible glyph moved.

**2. `FIT_RESERVE_TW` — `DocxWriter.java:2651`.** Declare the constant the comment already names and
set it to 300; do **not** touch `p2w.autoreserve` (400, `:2663`). Measure on the 9 refusals the rewrite
does not write, with the 244-document `word/document.xml` diff as the blast radius, and refuse the arm
if it moves a document that passes today.

**3. The spacer ledger — `DocxWriter.java:8237`.** Not the room test (known dead, and its own comment
at `:8239–8254` records that the room clamp was *replaced* by the 70 % fraction on measurement). The
new arm is the cumulative cap the field's javadoc promises: spend `min(70 % of this gap, remaining
slack)` with `ctx.spacerSplitTw` actually read. It can only shorten a Google page, so the displacement
question is one of ink moving up, and the `18_displacement` check answers it.

---

## 5. New consequences of the six known gates (unmeasured, and not in the six)

**5.1 The `roomTw` defect is a six-item dead chain and a per-page ledger that does not exist.**
Known: `roomTw` (`:8237`) is declared and never read, so the split fires on every gap ≥ 2 twips. Not
written down anywhere: `slackTw` (`:8234`), `rowExcessTw` (`:8233`), `ctx.pageInkBottomPt` (`:1675`),
`ctx.spacerSplitTw` (`:1680`) and the two per-page scans that feed them, `pageInkBottom(page)`
(`:4166`) and `pageRuledRows(page)` (`:4154`), are dead *with* it. The field's own javadoc
(`:1676–1679`) claims *"The guard is cumulative: a page with two tables spends its slack once, not
twice"* — and there is no cumulative guard in the tree. Two per-page block scans run on all 244
documents to produce a number no branch reads.

**5.2 `p2w.wrapgate` is a system property read only inside a function with no call site**
(`:5790`), so the 3.0 gate the `cellWrapLines` javadoc justifies at length is not protecting anything.
Also new: `cellWrapHits` (`:1734`) — the counter that would have counted the repair — is never even
incremented, so the repair has been dead since the commit that introduced it in every sense.

**5.3 `cellWrapLines` is not the only wrap counter, and the live one answers a different question.**
`wrapsAt` (`:8013`) is live (called `:8621`, `:8744`) and uses a flat **0.5 em per character**; the dead
`cellWrapLines` (`:5766`) uses the line's own measured advance and its javadoc says why the character
average fails (*"A character average (0.5 em, what `wrapsAt` uses) misreads a 43 pt cell badly, because
what decides the count there is the WORDS"*). So "arm `cellWrapLines`" and "the row model under-counts
wrapped lines" are not the same job: the row model's under-count at `:9565`/`:9569` is explicit breaks
only, and the wrap count it does use is `wrapsAt`'s 0.5 em. The repository has already measured
`cellWrapLines` inert (`FINDINGS/NEXT-ARMS-ON-THE-15-RANKED-…-15DEC-fixer.md`, "Proven inert"), so the
open question is `wrapsAt`'s advance, not the dead function.

**5.4 The `judgedSlackTw` defect is broader than "the body-gap arm under-reads".** At `:2496`
`judgedSlackTw = pageBudgetTw - (writtenTw + googleExtraTwSeen)` omits `cellUnpaidTw`, which the
rewrite test three arms above was given at `:2213`. Consequence not stated in the 13 Dec finding: the
same omission means the arm can never fire on a page whose debt is *entirely* pinned cell growth, and
`pinnedOnlyRewrite` (`:2216`) is computed with the same two terms. One term, three arms.

**5.5 `ROW_RUNG_MAX_ROWS` (`:94`, gate at `:8903`) is alive and structurally out of reach for the
class.** Not dead, and reported here only so it is not re-derived: the rung — the engine's one
mechanism for making Google lay a row at the page's own pitch — is refused on any table with more than
**10** rows, and the limit is derived from the 5 pt pixel tolerance ÷ 0.5 pt per row (`:80–93`). The
table-dense refusals run 20–25 rows (`itr` slab table 20, `300` 25 per
`FINDINGS/GOOGLE-IGNORES-W-LINE-IN-A-CELL-BUT-HONOURS-TRHEIGHT-12DEC-fixer.md`), so the rung never
runs on them. Raising the cap is a displacement trade the repository has already refused once; the
honest statement is that the lever is scope-locked, not broken.

---

## 6. Checked and found ALIVE — do not re-check

Each of these was read and has a reachable branch and a live consumer. Listed so the next audit does
not re-spend a slot.

| gate | where | why it is alive |
|:--|:--|:--|
| `rungRepairs` | `:132`, called `:8651`, `:8869`, `:8904` | three call sites, all in the row loop; `laidTw` (`:109`) is live with it |
| row-excess arm (`ROW_EXCESS_BUDGET_TW` etc.) | `:8926`–`:8945` | `rowCapTw` starts at −1 (`:8696`), so `rowCapTw <= 0` is true on every uncapped row — the gate opens |
| `shaveToFit` / `shaveEvenly` / `shaveLastBodyGap` / `shaveGapThatCanPay` / `shaveLastGap` / `shaveBandGap` / `shaveFootRow` / `shaveTableGaps` | `:787`, `:850`, `:1164`, `:1285`, `:1128`, `:1097`, `:1028`, `:1203` | all eight have call sites (`:2704`, `:2539`, `:2499`, `:2359`+`:2455`, `:2308`+`:2688`, `:2304`, `:2323`, `:2178`) |
| `carriesRtlText` | `:928`, gate `:2536` | alive and **narrow**: it is an undocumented fourth scope on the even shave (the javadoc at `:2529–2535` names three and RTL is not one). For the 15 this matters: `script-devanagari-heavy-08` is Devanagari, i.e. LTR, so the even shave cannot reach it |
| `autoBoxDeficitTw` / `autoScopeTw` | `:720`, `:2193`, `:2380` | returns 0 unless the line carries two *different* sizes (`:774`), and the 13 Dec debug shows it non-zero (`AUTOSCOPE box=316`) |
| `BREAK_WHEN_UNFITTABLE` | `:515`, `:1448` | known — restated only to say `breakPage` (`:1466`) has exactly two call sites, `:5372` and `:6356`, both inside `fit == null` blocks |
| `ANCHOR_KEEPS_FLOW` | `:176`, `:5429`, `:5985`, `:6403` | default true, three live reads |
| `ZERO_GAP_ANCHOR` | `:453`, `:5392`, `:6379` | default true, two live reads |
| `PAGE_POSITION_ON_ANCHOR` | `:481–482` | live read in the flow/positioned switch |
| `LINE_MODE` / `autoFlowLines()` / `autoCellBoxes()` | `:252`–`:268` | three modes, all reachable by property; `p2w.lineRule` default `exact` |
| `p2w.colcharge` | `:1409` | off by default, deliberate (the cell-charge revert is documented in place) |
| `p2w.nofootpart` | `:2727` | live early return |
| `p2w.pitchinline` | `:283` | live alternate emission |
| `p2w.fitreserve` / `p2w.autoreserve` / `p2w.keepauto` / `p2w.noshave` | `:2651`, `:2663`, `:2575`, `:2681` | all four read on the live shave path |
| `RECUT` | `PdfToWord.java:9335`, guard `:9327` | default on, live |
| `OS` / `OVF` | `PdfToWord.java:855`–`:856`, used `:4270` | live |
| `onPage` (the loose clip) | `PdfToWord.java:3495`, called `:3525` | live — and this is why D1 is a question, not a certainty |
| `wrapsAt` | `:8013`, called `:8621`, `:8744` | live, and see §5.3 |
| `p.pinned` / `pageFits` | write `:5196`, `pageFits` `:5607`, read `:5625` | known stale read; already measured inert. The brief and the 14 Dec relay cite `:5212` / `:5637` / `:5641` — see §0.1 |
| floored auto box | `:315` | known unit defect; already measured (`15DEC-FLOORED-EXACT-COSTS-17-GOOGLE-REFUSALS`) |
| `AUTOSLACK` | `:2451` | known dead gate; the arm itself is measured (28 of 244 bodies, 1 cleared) |
| `pageRuledRows`/`pageInkBottom` **as functions** | `:4154`, `:4166` | they *run* — only their results are dead (D8, D9) |

---

## 7. Census of the other nine files in `engine/`

`Diag`, `NormStore`, `PdfEngine`, `PdfRepair`, `PdfSigner`, `ReadingOrder`, `SoftMaskAlpha`,
`TxtWriter`, plus `Stalls` — method census over the whole tree finds **no unreferenced private
page-model helper**. The only one-occurrence names are private constructors, public static entry points
called from `app/src/main/java/com/kavopdf/app/` outside `engine/` (`PdfEngine.merge`, `.cropPages`,
`.fillForm`, …), and PDFBox `PDFGraphicsStreamEngine` overrides in `PdfToWord` (`appendRectangle`,
`drawImage`, `moveTo`, `lineTo`, `curveTo`, `closePath`, `endPath`, `strokePath`, `fillPath`,
`fillAndStrokePath`, `shadingFill`, `clip`, `getCurrentPoint`) which the framework calls. The page
model really is confined to `DocxWriter.java` and `PdfToWord.java`, as the brief says.

---

## 8. What is not established

* **No page count in this document was measured by this run.** No corpus, no build. §3's mapping is
  mechanism-to-document, and only D1's and D10's carry arithmetic from a recorded model.
* **Whether `onPage` already drops `itr`'s off-page tail.** One `-Dp2w.debugClip=1` build settles it;
  that property's only print is inside the dead `clipToPaper` (`:3579`), so it has never printed.
* **Whether the spacer split's spend is large enough to matter.** No finding in the repository isolates
  it; the 70 % fraction's own comment (`:8239–8254`) measures it against *displacement*, not pages.
* **`FIT_RESERVE_TW` = 300 was swept with the reserve applied to every page** (`:2646`), and the code
  now applies it only to a page over `budget − reserve`. The sweep is therefore not a clean predictor
  of the scoped arm, and the 300 must be re-measured on the scoped form before it lands.
* **`Prakashan_Print_Fidelity_Handbook`, `041122-Account_Opening_Form`,
  `Account_Opening_Form_Fillable_filled`** — no dead gate found touches them, and their source page
  counts in §3 are inferred from `extra_pages`, not read from a `01_page_count` record.

## Open questions

1. **Does `onPage` (`PdfToWord.java:3495`) drop `itr-computation-with-slab-table`'s y 894–988
   blocks?** Only a `-Dp2w.debugClip=1` build answers it, and the print that would answer it lives
   inside the function with no call site.
2. **Was `dropCap` (`:3325`) removed from the band-top loop deliberately, or lost in a merge?** The
   loop it belongs in is `columnPage`'s `shared`/`bMask` accumulation (`:3580`–`:3606`); no comment
   there mentions it, and no FINDINGS file does either.
3. **Which value of the fit reserve is live on the tree** — 96 (the literal at `:2651`) or 300 (the
   comment at `:2649`)? `tools/p2w-bench/ENGINE-FLAGS.md` was not read in this pass; if it lists
   `-Dp2w.fitreserve`, the answer is in there and the default is moot for the harness.
4. **Is `spacerSplitTw`'s ledger worth rebuilding, or was the per-gap room test correctly replaced?**
   The comment at `:8239` says replaced; the field's javadoc at `:1676` still promises a cumulative
   guard. Only the author's intent settles it, and the repository records both.

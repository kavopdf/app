# 18DEC — ADVERSARIAL AUDIT OF THE FIVE BUILDS

**Auditor run, 18 Dec 2026.** Read-only against the repository. Clone
`59b9c1ddfbe51210f9662bda87026aadc12af2c9` ("relay 18dec: the anchorShape charge names the page-9
emitter and is refuted on Google by five renders; LO-neutral"), engine in the tree
`562b4558250de5d3`, corpus 244 of 244 (0 missing). `git status` is clean at the end: `build-engine.sh`'s own
`trace.py` rewrites `tools/p2w-bench/TRACE.md` on every build, and I restored it after each rebuild —
it is not an edit I made, and no other repository file moved.

Nothing was pushed, no repository file was edited, nothing was deleted, no Google Drive call was
made. Every Google number below is **READ** from the committed store, because a Drive render is the
one thing I was told not to do; every other number is **VERIFIED** — I ran it on this pod and it
printed that.

Toolchain, all inside the clone:

    git clone --depth 1 https://github.com/kavopdf/app /scratch/work/CS
    bash tools/p2w-bench/build-engine.sh        # fetches JDK 17 + PDFBox-Android, 7 s
    bash tools/p2w-bench/corpus-fetch.sh        # "corpus: 244 PDFs, 244 scored in RANKING.csv, 0 missing"
    python3 tools/p2w-bench/corpus-convert.py --ensure -j 6
                                                # "244 converted in 1.7 min (6 workers) - cached for
                                                #  engine 562b4558250de5d3"
    # per arm: java -Dp2w.debugBudget=1 -Dp2w.debugFlow=1 -cp <CP> ConvertOne <pdf> <outdir>
    #          soffice --headless --convert-to pdf <docx> --outdir <dir>   then pymupdf page_count

---

## 1. `FOOTER_SHAVE_MIN_TW` = 1500, and 041122's two over-sheet pages carry 1335 and 1013 tw

### **CONFIRMED** (constant READ, ledger VERIFIED, inertness VERIFIED at byte level)

**The constant.**

    $ sed -n '1690p' app/src/main/java/com/kavopdf/app/engine/DocxWriter.java
    private static final int FOOTER_SHAVE_MIN_TW = 1500;

READ: line 1690, exactly as the finding says. The doc comment above it (1680-1689) gives the 10 Dec
measurement it came from (984 / 1148 tw worse, 1872+ better), so it is a measured boundary and not a
round number — the finding quotes it correctly.

**The two numbers.** VERIFIED, at HEAD, on 041122:

    $ java -Dp2w.debugBudget=1 -Dp2w.debugFlow=1 -cp "$CP" ConvertOne \
        /scratch/work/p2w/corpus/041122-Account_Opening_Form.pdf /scratch/work/out_head
    041122-Account_Opening_Form	pages=9	paragraphs=480
    BUDGET written=16742 flow=16836 extra=5925 pinned=4    cellGrow=553  budget=16836
    BUDGET written=16778 flow=16836 extra=3871 pinned=19   cellGrow=395  budget=16836
    BUDGET written=6363  flow=6308  extra=632  pinned=7    cellGrow=474  budget=16836
    BUDGET written=16807 flow=16836 extra=4345 pinned=10   cellGrow=316  budget=16836
    BUDGET written=16728 flow=16728 extra=7189 pinned=0    cellGrow=0    budget=16836
    BUDGET written=16716 flow=16716 extra=6004 pinned=0    cellGrow=0    budget=16841
    BUDGET written=16922 flow=17041 extra=0    pinned=1335 cellGrow=4108 budget=16841   <- page 7
    BUDGET written=16646 flow=16841 extra=237  pinned=1013 cellGrow=3950 budget=16841   <- page 8
    BUDGET written=12392 flow=12433 extra=79   pinned=16   cellGrow=474  budget=16841   <- page 9

Pages 7 and 8 are the two over-sheet pages (16922 > 16841; 16646+237 = 16883 > 16841) and their
pinned growth is **1335** and **1013** tw. Every other page's pinned growth is 0-19 tw. All nine
numbers reproduce the finding's quoted ledger line for line.

**"Closing the scope changes nothing on that document."** VERIFIED twice over.

I built change 2 exactly as the finding specifies — `writtenTw + googleExtraTwSeen <= pageBudgetTw`
deleted from the `cellPinnedTw` arm at `DocxWriter.java:2544`:

    if (!autoFlowLines() && !ctx.autoPage && cellPinnedTw >= FOOTER_SHAVE_MIN_TW
            && writtenTw + googleExtraTwSeen + cellPinnedTw > pageBudgetTw) {

Result: **zero** `CELLGAP` lines printed for the whole document (the arm never entered), and the
emitted `word/document.xml` is **byte-identical to HEAD's**:

    $ grep -c CELLGAP v2.err
    0
    $ python3 -c "...sha256(z.read('word/document.xml'))..."
    out_head 041122-Account_Opening_Form.docx  15b405aa11771585
    out_v2   041122-Account_Opening_Form.docx  15b405aa11771585

(The whole-file md5 of the two .docx differs — zip entry timestamps. The document part does not.)

So the finding's causal sentence is right, and it is stronger than the finding states: closing the
scope is inert on **every** page of 041122, not only on the two, because no page of that document
carries 1500 tw of pinned growth at all (maximum 1335).

**"Check whether the shave would in fact fire and how much it would pay."** VERIFIED — and it pays in
full, which is the finding's arm 2b:

    $ java ... ConvertOne 041122 (arm 2b: scope gate dropped, floor relaxed for a page already over)
    CELLGAP grow=4    paid=0    written=16742 extra=5925 budget=16836
    CELLGAP grow=19   paid=0    written=16778 extra=3871 budget=16836
    CELLGAP grow=10   paid=0    written=16807 extra=4345 budget=16836
    CELLGAP grow=0    paid=0    written=16728 extra=7189 budget=16836
    CELLGAP grow=0    paid=0    written=16716 extra=6004 budget=16841
    CELLGAP grow=1335 paid=1335 written=15587 extra=0    budget=16841
    CELLGAP grow=1013 paid=1013 written=15633 extra=237  budget=16841

`grow=1335 paid=1335 written=15587` and `grow=1013 paid=1013 written=15633` are the finding's two
numbers to the twip (16922-1335 = 15587; 16646-1013 = 15633).

**One thing the finding does not say, and a later run needs it:** under 2b the arm does not merely
pay the two over-sheet pages — it **enters seven pages** of 041122 that HEAD's condition never
reaches (`grow=4, 19, 10, 0, 0, 1335, 1013`). Five of the seven pay 0, so their bytes do not move,
but "2b only touches the two over-sheet pages" is not true, and on another document a page with 4 tw
of pinned growth could pay 4 tw of real ink.

---

## 2. Dropping `googleExtraTwSeen > 0` from `autoRewrote` + relaxing the floor ⇒ LibreOffice 10/10

### **CONFIRMED** (VERIFIED) — the arm was refuted correctly, and the refutation is stronger than recorded

Source pages, VERIFIED with pymupdf: `041122-Account_Opening_Form.pdf` = 9,
`Account_Opening_Form_Fillable_filled.pdf` = 9.

I built the variant the claim names (both edits), and, because the finding's table attributes the
LO cost to two different arms without separating them, I also built each edit alone. Every number
below is `soffice --headless --convert-to pdf` + `pymupdf.open(p).page_count` on the docx that build
emitted:

| build (edits applied to HEAD `562b4558`) | 041122 LO | Fillable LO | docx `word/document.xml` |
|:--|--:|--:|:--|
| HEAD control (raw) | **9** | **9** | 15b405aa… |
| HEAD control (after carrier merge) | **9** | **9** | eb49bacc… / 69cbd546… (= the store's) |
| change 2 only — close the scope | 9 | — | 15b405aa… (identical to HEAD) |
| **change 3 only** — drop `googleExtraTwSeen > 0` | **10** | **10** | f4c556cf… |
| **change 2b only** — floor relaxed for a page already over | **10** | **10** | 37955152… |
| **change 2b + 3** (the claim as worded) | **10** | **10** | b811bfdf… (= 2b alone) |
| arm A — charge `anchorShape` | 9 | 9 | 5a1058f1… |

I re-rendered the merged bytes (the ones the pipeline actually ships — see the cross-cutting finding
below) for the decisive arms and the counts are unchanged: merged HEAD **9/9**, merged v3 **10/10**,
merged 2b **10/10**, merged arm A **9/9**.

**Verdict:** the claim reproduces exactly. LibreOffice renders **10** pages for a **9**-page source on
both documents, so arm 1+2+3 and arm 2b each add **2 LibreOffice refusals**, and the relay was right
to stop both arms at that leg. Nothing here is wrongly refuted.

**But the attribution in the finding's table is incomplete, and this matters:** **change 3 alone**
— dropping `googleExtraTwSeen > 0` from the `autoRewrote` gate, with the floor untouched and the
scope still closed — is **sufficient on its own** to turn both documents into LibreOffice refusals
(10/10, `f4c556cf…`, a document byte-different from 2b's `37955152…`). The table lists the LO cost
against "1+2+3" and "2b" only, which reads as if the shave were the cause. It is not the only cause:
two independent edits each cost the same page. A later run that concludes "the shave is the
dangerous one, the rewrite gate is free" would be wrong, and that conclusion is available from the
table as written.

---

## 3. Charging `anchorShape` moves page 9's ledger `extra` from 79 to 4977, leaving the page 528 tw over

### **CONFIRMED as a ledger fact (VERIFIED) — but REFUTED as a statement about the document that is measured**

The one-line arm, applied exactly as the finding specifies, inside `anchorShape` at
`DocxWriter.java:8389`:

    if (!ctx.autoPage) ctx.googleExtraTw += googleLineExcessTw(1f);   // ARM A

    $ java -Dp2w.debugBudget=1 -Dp2w.debugFlow=1 -cp "$CP" ConvertOne \
        /scratch/work/p2w/corpus/041122-Account_Opening_Form.pdf /scratch/work/out_armA
    041122-Account_Opening_Form	pages=9	paragraphs=480
    BUDGET written=12392 flow=12433 extra=79   pinned=16 cellGrow=474 budget=16841   <- HEAD, page 9
    BUDGET written=12392 flow=12433 extra=4977 pinned=16 cellGrow=474 budget=16841   <- ARM A, page 9

**79 → 4977.** 4977 / 79 = 63.0 exactly, so the charge is one line box per anchored paragraph and
page 9 carries 63 of them, as the second finding says. `googleLineExcessTw(1f)` = round((4 − 0.069)
× 20) = 79 tw, so the per-line charge is right too. Over budget by `12392 + 4977 − 16841` = **528**
tw — the finding's 528, VERIFIED as arithmetic on printed numbers. LibreOffice is neutral on the two
documents this claim is about: **9/9** raw and **9/9** merged.

**The refutation.** The engine's ledger describes bytes that are never shipped. The corpus path
applies a post-processor, `_merge_carriers()` in `tools/p2w-bench/corpus-convert.py` (line 481,
calling `merge-anchor-carriers.py`), which folds every run of consecutive `anchorShape` carrier
paragraphs on a page into **one** paragraph carrying all their runs. It runs on **every** corpus
conversion and it ran on the bytes the store's verdict was measured on. Measured:

    $ python3 tools/p2w-bench/merge-anchor-carriers.py /scratch/work/mrg_head
      041122-Account_Opening_Form              179 carrier(s) folded
    raw    word/document.xml sha256 = 15b405aa117715850596d7c8fde3f362aa0254080f72b7a2804e3b80c2689246
    merged word/document.xml sha256 = eb49bacc387c0f0bb25ad8e98183e01d630ab35b3f3c4e97fd9ba00e97b45d95
    store  041122 row "docxml"      = eb49bacc387c0f0bb25ad8e98183e01d630ab35b3f3c4e97fd9ba00e97b45d95

    $ carrier paragraphs (the exact SHAPE_PARA_PPR prefix anchorShape writes)
    raw HEAD      191 carriers | 2653 <w:drawing>
    merged HEAD    12 carriers | 2653 <w:drawing>
    merged arm A   12 carriers | 2653 <w:drawing>

So the document Google renders for 041122 contains **12** carrier paragraphs, not 191. Page 9's 63
charged line boxes are folded into one before upload. The `extra` Google can see from page 9's
anchored boxes is therefore at most **one** line (79 tw), not 63 (4977 tw), and the whole-document
carrier charge is at most 12 × 79 = 948 tw against the 191 × 79 = 15089 tw the ledger books.

Consequences a later run must carry:

* The claim "the page is finally seen (`google=17369` against a `16841` budget)" is a statement about
  a document with 63 carrier paragraphs that this pipeline does not emit. On the shipped bytes page 9
  is `12392 + 79 (+79 at most for the surviving carrier)` — comfortably inside 16841, which is a
  different argument for the same conclusion (the page count does not move).
* The same applies to the second finding's "62 anchored boxes … charged one line between them" —
  correct about the engine's write-time behaviour, but after the merge they are charged nothing
  extra at all.
* The `79` on page 9 is **not** affected: it comes from `flowFromBox` on a flowed *text* line
  (`Annexure-2`), which the merge does not touch. The `extra=0` on page 7 and `extra=237` on page 8
  are flow-excess figures and are also unaffected in kind, though their magnitude would move with
  the carriers removed.
* I did **not** measure Google for arm A. Its "12/12/12/2/2" is READ. Whether the relay uploaded the
  merged or the raw docx for the arms is recorded nowhere I can find (see the closing section), so
  the five renders cannot be attributed to a document I can reproduce.

---

## 4. "No arm clears a Google refusal" is consistent with the store: 5 refused of 236 verified, 13 clean

### **CONFIRMED** (VERIFIED for the store; the arm half is NOT MEASURED)

I built the corpus on the engine in the tree (244 converted, `562b4558250de5d3`), then ran the tool
that owns the number:

    $ python3 tools/p2w-bench/gverify.py --report
      236 verified | 13 pass every check offered | 218 fail at least one | 5 refused (page count)
      current against the engine in the tree (562b4558250de5d3): google 236 of 236, libreoffice 244 of 244
      refused (page count), both gates: google 5 of 236, libreoffice 0 of 244
        Google refused: 041122-Account_Opening_Form              renders 12, source 9
        Google refused: Account_Opening_Form_Fillable_filled     renders 12, source 9
        Google refused: Prakashan_Print_Fidelity_Handbook        renders 12, source 10
        Google refused: eq-matrix-05                             renders 2, source 1
        Google refused: itr-computation-with-slab-table          renders 2, source 1

**5 of 236, 13 clean, 0 LibreOffice refusals of 244** — the finding's Stage A line, digit for digit,
and the same five documents with the same counts. Source page counts VERIFIED independently with
pymupdf: 9, 9, 10, 1, 1.

**The store has not been silently changed.** Four independent checks:

1. `git status --porcelain benchmarks/` → **empty**. The committed store is the working store.
2. All five refused rows carry `"engine": "562b4558250de5d3"` — the engine in the tree — and
   `"checks": "410325-1797535653"`, written `2026-12-17T19:54:42` (eq-matrix) and `19:57:58` (the
   other four), i.e. during the relay run, before the findings were committed at 20:12-20:29Z.
3. My build reproduces the exact bytes those rows were measured on:
   `041122` → `eb49bacc…`, `Account_Opening_Form_Fillable_filled` → `69cbd546…`, both equal to the
   `docxml` field in the store (the first equal to the merged form of my own raw HEAD output).
4. The LibreOffice half agrees: `benchmarks/gverify-lo/` holds 244 rows, **none** with
   `status: page_count_refused`, and 68 with `failed == []` — matching `--report`'s "libreoffice 0 of
   244" and `--matrix`'s "LibreOffice 68 of 239".

    $ python3 tools/p2w-bench/gverify.py --matrix
        LibreOffice : 68 of 239 pass every check offered
        Google Docs : 13 of 239 pass every check offered

**One caveat on the matrix line.** The same output says:

    measured on        : 7cef7b3b4a2da27c
    tree now           : 562b4558250de5d3  <- MOVED: this table is stale, re-run --matrix

So the `--matrix` figures the finding quotes come from a table the tool itself declares stale
relative to the tree. The numbers match what the tool prints and the 13 is independently corroborated
by `--report` over the 236 rows that *are* current, so the finding's sentence is not false — but a
later run must not treat the matrix's 68/239 as a current-engine measurement.

**The arm half is NOT MEASURED by me.** "No arm clears a Google refusal" is a claim about five Drive
renders per arm. I made none (no Drive calls permitted), and no artifact of those renders is stored
anywhere I can find — the store holds exactly the 244 HEAD rows, unchanged. The store's consistency
is confirmed; the arm renders themselves are unverifiable from the repository.

---

## Cross-cutting finding: the ledger numbers are pre-merge, and both findings quote them as if they were the measured document

This is the one thing that changes how a later run should read both documents. `anchorShape` writes
one `<w:p>` per anchored box; `corpus-convert.py` folds them per page (`_merge_carriers`, called from
`convert_shard`, the path the corpus actually uses) before anything is uploaded. The debug ledger is
printed during the write, i.e. **before** the fold. Measured on 041122: **191 carrier paragraphs
written, 12 shipped**; the shipped document's hash is the store's `docxml` for that row, which proves
the store was measured on the merged form.

Every number in the two documents that is a function of carrier line boxes — the 4977, the 17369,
the "528 tw over", the "62 anchored boxes charged one line", and any future "charge the carrier" arm —
is a statement about a document with 191 carriers that the pipeline never uploads. The 1335 / 1013
pinned growth, the 79 from `flowFromBox`, and the LibreOffice page counts are unaffected.

---

## What a later run must not rely on

1. **The 4977 / 17369 / 528-tw figures, as descriptions of the document Google renders.** They are
   correct ledger arithmetic on pre-merge bytes. The shipped 041122 carries **12** carrier paragraphs
   (VERIFIED), so no page can be charged 63 carrier lines. Any arm whose mechanism is "charge the
   carrier" must be measured on the merged bytes, or its charge is fiction.
2. **The `ATTEMPTS.json` records.** `tools/p2w-bench/attempt.py:1013` writes
   `"reason": (args.reason or "")[:200]` — both 18 Dec records are **truncated at 200 characters**
   and contain none of the numbers. Worse, the record the brief calls "ATTEMPT 136" is labelled
   **"ATTEMPT 137"** (`2026-12-18 01:42`), the anchorShape arm is "ATTEMPT 136b / ARM A"
   (`01:58`), and there is no record labelled 136 at all; meanwhile the class's summary fields still
   read `last_attempt: 129`, `last: "2026-12-17 20:50"`, `status: "PARKED"`, and `attempts: 137`.
   A later run that reads the summary — which is what the summary is for — will see neither 18 Dec
   attempt, and cannot reconcile the counter with the labels.
3. **The finding's "Attempt 136 in ATTEMPTS.json"** as a pointer. Following it lands on a 200-char
   stub that says a variant was built and gives no result.
4. **The four arm engine hashes** (`3492bf2a`, `7c0ccde1`, `30e23224`, `e348a885`) and arm A's. They
   exist nowhere in the tree but inside the finding prose: `PATCHES/` holds no patch for any of the
   five arms, and `grep -rl` finds those hashes in exactly one file. **Arm A — the arm the finding
   says is "the arm to keep" — cannot be rebuilt from the repository** without retyping its one line
   from a sentence. I rebuilt it that way; the next run should not have to.
5. **The table's attribution of the LibreOffice cost to the shave.** Change 3 alone (`googleExtraTwSeen > 0`
   dropped, floor and scope untouched) also turns 041122 and Fillable into 10-page LibreOffice
   refusals (VERIFIED, `f4c556cf…` ≠ 2b's `37955152…`). Two independent edits each cost the page; the
   table shows one.
6. **"2b only pays the two over-sheet pages."** On 041122 the relaxed floor makes the arm *enter*
   seven pages (`grow=4, 19, 10, 0, 0, 1335, 1013`), five of which pay 0. True of these bytes, not
   true of the rule.
7. **`--matrix`'s 68 of 239 / 13 of 239 as current.** The tool prints "<- MOVED: this table is
   stale" on the same screen. Use `--report`'s 236-row figures instead.
8. **Every Google number in both documents, including arm A's "12/12/12/2/2" and the "five Drive
   renders".** They are unverifiable from the repository — no gverify row, no export, no patch, no
   upload record for any arm. That is not a claim they are wrong; it is a claim that nobody can
   check them, and the next run should re-measure rather than inherit.

### What survives cleanly

* `FOOTER_SHAVE_MIN_TW = 1500` at `DocxWriter.java:1690` (READ), the 1335 / 1013 pinned growth, and
  "closing the scope is inert on 041122" — including the stronger form: no page of that document
  reaches 1500 tw, and the emitted `word/document.xml` is byte-identical (VERIFIED).
* "Arm 1+2+3 and arm 2b each add two LibreOffice refusals, 041122 and Fillable, 10 pages against a
  9-page source" — reproduces exactly (VERIFIED, raw and merged bytes).
* "Arm A is LibreOffice-neutral" on the two documents it was measured on (VERIFIED, 9/9).
* "5 Google refusals of 236 verified, 13 pass every check offered, 0 LibreOffice refusals of 244, and
  the five refusals are these five documents at these counts" — reproduces exactly, and the store is
  as committed and as measured (VERIFIED).
* The store is **current against the engine in the tree** (`562b4558250de5d3`), so OWNERSHIP §4b is
  satisfied: a later run may act on these verdicts as measurements of the code in the tree.

---

## Open questions

* Whether the relay's five arm renders uploaded the **merged** docx (`_merge_carriers` applied) or the
  raw `ConvertOne` output. Nothing in the tree records it; the finding's reproduce section says
  "re-convert", which would go through `corpus-convert` and merge, but the ledger numbers it quotes
  are raw. I could not settle this without the arms' upload paths, and it decides whether arm A's
  "12" describes a document the pipeline can produce.
* Whether an arm should ever be charged on pre-merge bytes at all — i.e. whether `_merge_carriers`
  belongs before the ledger rather than after the write. That is a design decision for the owner, not
  an audit finding, and I did not make it.

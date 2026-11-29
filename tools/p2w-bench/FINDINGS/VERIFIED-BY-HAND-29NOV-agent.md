# Verified by hand against the tree, so the next run does not re-derive them

Read from the 29 Nov 04:00 report (112 minutes, self-check clean, 0 kept) and then checked against the
repository. **Three of its claims were re-measured here and all three hold. One corrects a number this
agent had wrong.**

## 1. `BASE14` really has no `dejavusansmono` - CONFIRMED in the source

`app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`, the `BASE14` static block. Every entry:

    times, helvetica, courier,
    arial, timesnewroman, couriernew,
    liberationsans, "liberation sans",
    liberationserif, "liberation serif",
    liberationmono, "liberation mono"

**There is no DejaVu entry of any spelling.** `grep -n dejavu DocxWriter.java` returns nothing.

The dash-stripped lookup the report asks for **already exists** at the `BASE14.get(stripped...)` call - so
`DejaVu-Sans-Mono` reaches `dejavusansmono` and finds nothing to land on. **The gap is the two map entries,
not the lookup.** A run that adds only the lookup will change nothing, which is worth saying before a slot
is spent on it.

**The report measured the consequence in Google:** 380 41/42 -> 42/42, 392 41/42 -> 42/42, control 362
42/42 -> 42/42, and 50 -> 52 clean. **Blast radius 4 documents measured**, not the 15 a PDF font census
suggests, because `35_four_typefaces_one_page` declares the face and emits no mono run.

## 2. `60_text_column_right_edge` is a trap, and the correction to this agent's own finding

The subagent measured it: **all five documents behind that class are DejaVu, Google has none, and the
rename costs 53 on all five.** So fixing the check does not buy 5 - it risks 53.

**That settles the question this agent opened in `43-AND-60-X-BUCKET...md` and then corrected in
`6673f7f`.** The correction was right to reduce the prize from 41 to 5. **It should have gone further: the
prize is negative.** The tie-and-boundary defect in the collector is still real and still worth fixing as
an instrument, but **it must not be chased as a route to clean documents.**

## 3. `47_margins` is 3 documents, not 15 - this agent had the number wrong

Stated in the same subagent result: **"`47_margins` is 3 documents, two of them one defect."**

This agent had been carrying 15 for that class. **Wrong by five times.** Recorded here so it stops being
repeated: **the count to use is 3, and two of the three are one defect, so it is a one-fix class.**

## 4. The instrument gap is the reason two proven fixes are uncommitted

In the report's own words:

> `scope.py` can prove a `.txt` change cannot reach a `.docx` byte and `regress.py` honours it. There is no
> equivalent for `.docx`, so every `.docx` fix costs a full-corpus re-render however narrow. That is why two
> measured, Google-verified fixes sit uncommitted tonight.

**This is the highest-value gap in the pipeline and it is not a document defect.** A fix that is measured
in Google and cannot be committed is work thrown away, and it happened twice in one run.

**Why the existing proof cannot be reused.** `scope.py` proves scope by **byte-identity**: convert the
corpus with both engines and compare. That works for the format you claim *cannot* move, because if its
bytes are identical no score in it can differ. **It cannot work for the format that does move** - a `.docx`
change changes `.docx` bytes by definition, so byte-identity is guaranteed to fail and proves nothing.

**What would actually scope a `.docx` change: content, not bytes.** The mono fix is the model case - it
changes one font mapping, so only documents that emit a run in that face can change. The report already
measured that radius by hand: **4 documents, against 15 a font census predicted.** A tool that answers
"which documents emit the construct this diff touches" would turn a full-corpus re-render into a 4-document
one, and would have landed both fixes in the run that found them.

**Recorded as the thing to build, not built here.** It needs a construct-to-document census that does not
exist yet, and a wrong scope lets a regression through - so it must be proved the way `scope.py` is proved,
on documents whose answer is already known, before any run relies on it.

## What this file does not claim

**The 84-regression attribution** (two commits, partition exact, 0 of 96 regressed where neither fires) was
**not** re-measured here. It is a partition over 214 documents and needs the corpus built; this session had
no Java. **It is recorded as the report states it, not as verified.**

## CORRECTION - the mono fix is refuted. Section 1 of this file is wrong about what it buys.

**The 06:05 run rebuilt the rename on the current tree, added the hyphenated spelling, and measured both
documents in Google with the FULL instrument** - `gverify.py --collect --docx` passes `--docx` to
`verify_google.py`, so `53_embedded_faces` is scored instead of skipped:

    document                          before (store, a05b20eb)   after (Google, patched 3b282c31)
    380_runbook_terminal_output       41/42 - 47_margins          41/42 - 53_embedded_faces
    392_statistical_console_output    41/42 - 47_margins          41/42 - 53_embedded_faces

**`47_margins` does pass now - the monospace grid holds, which is what the rename was for. And
`53_embedded_faces` fails, because the .docx now names a face whose embedded metrics do not match the face the
page drew. The instrument scores both, so both documents are exactly as far from clean as they were.
50 -> 50, not 50 -> 52.**

**And the rule that predicted this was already written down.** `VERIFY-GOOGLE.md`:

> Without `--docx`, `53_embedded_faces` and `54_image_dpi` pass unmeasured, and a face change then reads as
> 42 of 42 when the full instrument says 41/42. **That exact hole is what made the font-map lead look landed on
> 27 Nov.**

**That sentence names this lead.** It was measured around anyway - by the earlier run that claimed 42/42, and
then again by this file, which copied the claim into section 1 as though it were established.

**What section 1 got right and what it got wrong.** The `BASE14` table really has no DejaVu entry of any
spelling, and the dash-stripped lookup really already exists - both were read from the source here and both
hold. **What does not hold is the consequence.** A table entry that changes a face name does not move a document
towards clean when the instrument scores the face's embedded metrics too. **The gap is real; the prize is zero.**

**The hyphen gap is real and currently unpayable.** `faceName()` split the name at the first `-` before looking
it up, so `IKCJUC+DejaVu-Sans-Mono` was read as family `DejaVu`, missed the table, and was written into
`w:rFonts` whole - 75 runs on `Prakashan_Print_Fidelity_Handbook`. Folding the key to letters-and-digits and
looking the whole name up before the split does fix that, byte-verified: 75 runs `DejaVu-Sans-Mono` -> 75 runs
`Courier New`. **It buys no document**: Prakashan's store row is `page_count_refused` (11 rendered pages against
a 10-page source), so it has no Google verdict and cannot get one until the page count is right.

**The general rule, which is what matters more than this one font:** any face rename must be scored by
`53_embedded_faces` in Google, or it reads as landed when it has only moved the failure from one check to
another. **A check that stops failing is not the same as a document that got cleaner, and only the full
instrument can tell the difference.**

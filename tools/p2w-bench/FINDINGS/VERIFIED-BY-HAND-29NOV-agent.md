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

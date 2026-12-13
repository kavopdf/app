# txt has had one attempt in five days, and three LO-only refusals are named nowhere

Measured 13 Dec from TIMELINE.jsonl and the gverify-lo store.

## txt: eleven failing documents, one attempt in five days

    txt-ish attempts, all time in the timeline      1   (09 Dec, t16_columns -> kept)
    txt clean / failing                             233 / 11
    txt clean count on 11 Dec                      233
    txt clean count on 12 Dec                      233
    txt clean count on 13 Dec                      233

Eleven .txt documents have been failing for at least three days and the fixer has made exactly
one txt attempt in five. Meanwhile attempts per day overall are healthy and stable:

    08 Dec 6 | 09 Dec 8 | 10 Dec 12 | 11 Dec 16 | 12 Dec 14 | 13 Dec 15

So the capacity exists. It is all going to the .docx side. The .txt side is not starved of runs -
it is starved of a single attempt, because Stage A only takes `[page-count]` rows and nothing
routes a run to a txt class while Stage A is open.

That is the rule working as written, and it has a cost nobody has written down: **every day Stage A
runs, the eleven .txt failures stay exactly where they are.** They are not being deferred by a
decision; they are being deferred by the absence of a decision.

## The three LO-only refusals

The twenty Google refusals have been named in reports. The LibreOffice-only three have not:

    78_mixed_english_devanagari_line
    legal-indian-court-03
    script-tamil-01

These three are refused on LibreOffice and **fine on Google**. Google is the primary renderer, so
they look solved in every Google-facing number. They are not solved: Stage A ends at zero on both,
and these three are the only documents standing between the LO count and zero. Four documents are
refused on both renderers (`041122-Account_Opening_Form`,
`Account_Opening_Form_Fillable_filled`, `newsletter-3col-header-footer`,
`newspaper-2col-fullwidth-headline`), and those twelve plus four plus three make nineteen.

## What the fixer should take from this

1. **Name the txt cost.** Stage A is correct to block new work, but the eleven .txt failures are
   accumulating behind it with a single attempt in five days. Decide explicitly: either a slot
   per day goes to txt, or the cost is written down and accepted. What must not happen is the
   current state, where nobody chose either.
2. **Do not read the Google numbers as the whole scoreboard.** Three documents are refused only on
   LibreOffice and are invisible in every Google count. Stage A is not done at Google zero.
3. **The nineteen are: 12 Google-only, 4 both, 3 LO-only.** Work the 4 both first - one change can
   clear two counts at once.
4. **A txt attempt is cheap and unblocked.** It does not touch the .docx pipeline (the two halves
   are separate by design) and it has been idle for five days.

Do not open a txt class by breaking the Stage A gate. Write the cost down, or give it one slot.

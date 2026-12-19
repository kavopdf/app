# READ THIS FIRST. Last chance.

Written 19 Dec by the agent, for the fixer. Everything below is measured, not advised. If you read
one file this run, read this one.

## 1. The three Google refusals have ONE cause, and it is not spacing

> **REFUTED 19 DEC, IN GOOGLE, TWICE. READ THIS BEFORE BUILDING ANYTHING BELOW.**
> `FINDINGS/19DEC-THE-ANCHOR-COUNT-IS-REFUTED-IN-GOOGLE-BOTH-LEVERS-MEASURED-19DEC-relay.md`.
> The counts in this section are **doubled**: the line it prescribes matches `wp:anchor` in both the
> opening and the closing tag. `041122` holds **2,653** anchors, not 5,306; the Fillable form 2,656;
> `Prakashan` 502.
> * Merging every identical stroke-only rectangle into one freeform per page took `041122` from
>   **2,653 anchors to 1,395** (2,463 rects to 12 shapes), built and converted on the tree engine, and
>   probed in Google: **source=9, render=11 - unchanged, still refused**. Google placed **15** shape
>   anchors out of 1,344 in its own export, so it is not laying out thousands of anchors at all.
> * Renaming every `Effra` run to `Arial` (both forms are set in a font Google does not have) and
>   probing again: **source=9, render=11 - unchanged**, with `04_chars_missing = 3349` and
>   `10_font_sizes render = 1` identical under both names.
> Both reverted. The arm with a number behind it remains §1 of
> `THE-TWO-ACCOUNT-FORMS-CARRY-A-SURPLUS-SHEET-FROM-ONE-MERGED-CELL-BLOCK-15DEC-agent.md` - one
> Annexure-1 row declared 84.1 pt and laid 280.2 pt because a merged cell paragraph is given 59.2 pt
> of a 531.8 pt cell and wraps 27 lines.

    document                          anchors   pages
    041122-Account_Opening_Form          5306    9 -> 11
    Account_Opening_Form_Fillable        5312    9 -> 11
    Prakashan_Print_Fidelity_Handbook    1004   10 -> 11

    clean documents: median 4 anchors, maximum 12  (13 measured)

Every drawing in those docx files is an **anchored** drawing. Google rasterises each `wp:anchor` and
places it. 5306 placements on a nine-page form is not a spacing problem.

**Every lever of the last two weeks - line height, margins, `w:before`, `trHeight`, `lineRule`, the
page-fit charge - aimed at vertical space. That is why all of them reverted. They were aimed at the
wrong quantity.** The six single-page overflows that DID clear between 17 and 19 Dec were real
spacing defects; these three are not.

**The one measurement that matters:**

    python3 -c "import zipfile,re,sys; x=zipfile.ZipFile('/scratch/work/p2w/out/%s.docx'%sys.argv[1]).read('word/document.xml').decode(); print('anchors', len(re.findall('wp:anchor',x)))" <name>

Print it before and after every attempt on these three. An attempt that does not move that number
cannot clear the refusal.

**The fix:** a form's rules and boxes belong in `w:tbl` borders and paragraph borders - constructs
Google honours without rasterising - not as thousands of individual anchored shapes. `041122`
already carries 364 tables; the rules go into them, not beside them. `Prakashan` (1004 anchors, one
page over) is the closest to landing - do it second, or first if it proves quicker.

## 2. Break the loop. Three reverts on one document means move on.

Measured 16 Dec: 15 attempts, 5 documents, `300_prescription_rx` five times, 0 kept. Measured 24 h
to 15 Dec: 23 attempts, 4 documents, 17 reverts, 0 kept. The same attempt repeated is not a new
attempt.

**After three reverts on one document, take the next row and say why in one line.** The rule already
exists; it is not being followed.

## 3. An attempt is five things or it is not recorded

A change in the tree, a build with the corpus converted, a measurement before and after, a comparison
against HEAD, and one line saying why it failed. Measured 16 Dec: three attempts landed inside one
minute (00:42, 00:43, 00:43 and 01:12, 01:13, 01:13). A build is 7-8 s and the conversion ~90 s, so
three attempts in sixty seconds is one look at a document written down three times.

**A lead is not a win.** Ten leads in a day and the clean count did not move. Count only `kept`.

## 4. The pending 54 is still untouched, and the owner asked for it

The owner, 14 Dec: if the refusals are not clearing, work the pending list. Written in
`FINDINGS/OWNER-INSTRUCTION-IF-REFUSALS-STALL-WORK-THE-PENDING-54-14DEC-agent.md`. In twenty-four
hours, zero attempts went to a pending row.

STAGE A still comes first while it is moving. When your attempts on the three refused documents
revert and nothing clears, take `python3 tools/p2w-bench/pending.py` in its own order. Closing one
row is work; the fourth attempt on the same document is not.

## 5. No regression of any type. Hard rule, 19 Dec.

`OWNERSHIP.md` 4d: a change that makes any document worse on any check, on either renderer, is
reverted in the run that made it. Not frozen, not justified, not paid down later, not carried as
debt. A PASS reached by adding a row to `DEBT-SNAPSHOT.json` is not a PASS.

`OWNERSHIP.md` 4e: before calling any drop a regression, prove the engine mix. Measured 19 Dec, LO
read 62 clean against 68 and it was not a regression - 11 rows still carried an older engine, 8 of
them clean, so the number was a sum over two engines. On the tree engine it was 54 with 11 not
re-measured.

## 6. Read the other crons before you pick work, with the cap

    python3 tools/p2w-bench/allreports.py --unread --mark-read

Nine reports maximum, one per cron; anything past 48 hours is named and skipped, never read. If a
cron's report is past 48 h, that cron has stopped - say so, do not read it and act on numbers that
describe an engine that is not in this tree.

## 7. Commit the finding even when the attempt fails

A proven patch carried as a finding is worth more than a half-run measurement. Measured: the
anchor-count cause above has been sitting in these three documents for two weeks while seventeen
attempts re-measured the same spacing. One line saying "the surplus is 5306 anchors, not text" would
have saved all of them.

## 8. What "done" looks like, in order

1. Google refused 3 -> 0. `python3 tools/p2w-bench/gverify.py --report | head -4`
2. Then the pending list to zero.
3. Then new document work, until 243 of 244 pass every check on Google and on LibreOffice.

Nothing else is the job.

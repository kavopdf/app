# 16 Dec: the attempts are too fast to be real, and the resources are going nowhere

Measured 16 Dec from TIMELINE.jsonl, 00:00 to the time of writing.

## The day

    16 Dec events    776
    beats            741
    claims             9
    releases           9
    kills              2
    attempts          15
    kept               0
    lead              10
    reverted           5

Fifteen attempts, ten of them "lead", and not one kept. The clean count did not move: Google 13,
LO 68, TXT 233 - the same three numbers as 15 Dec and 14 Dec.

## Pattern 1: three attempts inside one minute cannot be attempts

    00:42  300_prescription_rx -> lead
    00:43  price-list-right-aligned-amounts -> lead
    00:43  script-devanagari-heavy-08 -> lead

    01:12  300_prescription_rx -> lead
    01:13  330_cad_drawing_sheet -> lead
    01:13  eq-matrix-05 -> lead

STAGE B's own definition of an attempt requires all five: a change in the tree, a build with the
corpus converted, a measurement before and after, a comparison against HEAD, and a line saying why
it failed. A build alone is seven to eight seconds; converting 244 documents is about ninety
seconds; measuring the corpus is minutes more. **Three attempts in sixty seconds is not three
attempts.** It is one look at a document recorded three times, and it spends the record that the
next run reads.

## Pattern 2: lead is being spent as if it were progress

Ten of fifteen attempts are `lead`. A lead is partial knowledge - it is not a landed change and it
does not move the clean count. Recording a lead is honest; treating ten leads as a productive day
is not, because the number that matters (documents passing every check) has not moved in three
days.

## Pattern 3: five documents, and one of them five times

    300_prescription_rx                    5
    price-list-right-aligned-amounts       4
    330_cad_drawing_sheet                  2
    script-devanagari-heavy-08             1
    eq-matrix-05                           1
    itr-computation-with-slab-table        1

Fifteen attempts across five documents, all of them the page-count class. The other four refused
documents were not touched. No pending row was touched. This is the same four-document loop the
24-hour finding named, with one document swapped.

## Pattern 4: the slot is being used, but not on work

    00:54   0.0 min  killed
    01:54  34.5 min  release
    02:51  23.8 min  release
    03:14  26.6 min  release
    04:58   0.0 min  killed
    06:02  61.5 min  release
    07:15  39.6 min  release

Seven occupancies, roughly 186 minutes of slot time, and fifteen records of which zero landed. That
is the waste: not that the runs were short, but that the minutes were spent re-reading the same five
documents.

## What the fixer must do

1. **An attempt is the five things or it is not recorded.** If the change was not built and the
   corpus not converted, there is no before-and-after number, and the row must not be written. Three
   attempts in a minute is the signature of exactly that mistake.
2. **Never record the same document twice in a row without a different approach.** Before attempt 2
   on `300_prescription_rx`, answer what attempt 1 proved wrong. Five attempts on it in seven hours
   with no kept change means the approach did not change.
3. **A lead is not a win.** Count only `kept` as progress. Report leads separately and say plainly
   that the clean count did not move.
4. **Break the five-document loop.** The other four refused documents and the 54 pending rows are
   untouched. If three attempts on one document revert or lead without landing, move on and say so.
5. **Report per run: refusals cleared, pending rows closed, attempts kept, minutes used.** A run that
   spent 60 minutes and landed nothing must say that in one line rather than listing ten leads.

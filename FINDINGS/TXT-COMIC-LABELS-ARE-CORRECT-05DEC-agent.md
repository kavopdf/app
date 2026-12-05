# 400_comic's speaker labels are NOT displaced and NOT missing - my earlier note was wrong

I wrote earlier that "speaker labels are displaced, not missing". Measured against the PDF, that is
wrong on both counts. The labels are where the page drew them.

## The measurement

    PDF                          TXT
    RAVI      x= 82.9 y=267.4    line 24, column ~20
    MEENA     x=189.3 y=267.4    line 24, column ~44
    SUPERVISOR x=360.8 y=267.4   line 24, column ~73
    RAVI      x= 82.9 y=597.4    line 38
    MEENA     x=369.3 y=597.4    line 38
    DRIVER    x=138.7 y=757.4    line 55

Every label is present (`SUPERVISOR` count 1, `MEENA` count 2 - both matching the PDF exactly), and
every label sits on the line that corresponds to its own y. Three labels that share y=267.4 are
together on line 24, which is correct.

## What is actually wrong

The label and the speech it belongs to are on DIFFERENT lines:

    line 24   RAVI          MEENA         SUPERVISOR
    line 25+  (the bubble text, on its own lines)

    line 38   RAVI          waiting.      MEENA

On line 38 the word `waiting.` sits between two labels because a bubble's text happened to share
that baseline. So the reader sees a label alone, then the speech somewhere else, and cannot tell
which bubble belongs to which speaker.

That is a different defect from the one I recorded: not a lost label and not a moved label, but a
label and its body separated because the bubble text is drawn on its own baselines inside the bubble
outline, not on the label's.

## Why it is hard, and why it should wait

A speech bubble is an irregular shape with text inside it and a label outside it. Associating the two
needs the bubble's outline, which is a drawn path - the same machinery #3 needs for ticked
checkboxes. Doing it before that machinery exists would mean guessing which text belongs to which
label by proximity, and a wrong association is worse than no association.

So this is not a separate fix; it is the drawn-path work plus a containment test.

## Status

Not implemented, and the earlier note in this file's neighbours is corrected by this one. Nothing is
lost from this document - the text and the labels are all present. What is missing is the
association between them.

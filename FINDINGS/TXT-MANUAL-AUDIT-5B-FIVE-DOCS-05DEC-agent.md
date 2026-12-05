# Second manual audit, 5 documents - and two of my first-pass claims were wrong

Picked 5 documents that were NOT in the first audit, each a different kind of hard: speech bubbles,
sheet music, passport MRZ, checkbox grid, Devanagari. Converted on the current engine, compared by
hand against the PDF, then checked against the user's own screenshots.

## The five, and what is actually wrong

### 391_survey_questionnaire_grid - ALL EIGHT ANSWERS ARE LOST. This is the worst of the five.

The page draws 8 ticked checkboxes. The .txt has none of them:

    tick symbols in the .txt          0
    tick characters in the PDF text   0
    annotations / form widgets        0

The ticks are drawn as VECTOR PATHS - not text, not AcroForm widgets. TxtWriter keeps only text
blocks, so a page whose entire content is which box was ticked arrives as a list of statements with
no answers. The document is unreadable: you cannot tell what the survey said.

This is the same class as the 8 zero-byte .txt documents: **content that is drawn but not text is
dropped entirely.** A checkbox, a tick, a filled circle - all invisible to the writer.

### 405_sheet_music_lyrics - the chord line wraps onto two lines

The PDF draws `C G Am F C G` on ONE line above the staff. The .txt writes:

    line 3   C              G              Am             F
    line 4   G

The last chord falls onto its own line. The chord line is the map of the song; split in two it no
longer lines up with the lyrics below it. Real defect, and it is the page-width fault t15 catches
on other documents - here it is the WRITER wrapping, not the page being too narrow.

### 400_comic_page_speech_bubbles - speaker labels are displaced, not missing

The PDF has 4 panels; each bubble has a speaker label (RAVI, MEENA, SUPERVISOR, DRIVER) and the
bubble text beside it. The .txt keeps every word but puts the labels in the wrong place - `MEENA`
lands under the text of the bubble it belongs to, and the two-column panel layout is only partly
preserved. Nothing is lost; the pairing of label to speech is.

### 406_passport_mrz_page - NOT a defect. My first-pass claim was wrong.

I said "label/value pairing is broken - Surname on line 3, RAO on line 4". I checked the PDF: it
draws the label ABOVE the value, in two columns. The .txt reproduces that faithfully. There is no
defect here.

The one real loss: the PDF's `PASSPORT /` line is followed by eight glyph boxes - a Hindi word the
PDF itself cannot render. The .txt drops them. That is the PDF's own missing font, not ours.

### script-devanagari-heavy-08 - NOT a defect. My first-pass claim was wrong.

I said "lines are cut mid-sentence". They are not. The .txt carries 1,442 characters and 9 danda,
the full four paragraphs and the three-column table. This is the best of the five and it is correct.

## What this audit actually found

    REAL, WORST   391_survey  - 8 ticked answers lost, drawn as vector paths
    REAL          405_sheet_music - chord line wraps to 2 lines
    REAL          400_comic - speaker labels displaced from their bubbles
    NOT A DEFECT  406_passport - the PDF stacks label over value; we match it
    NOT A DEFECT  script-devanagari - complete, 1442 chars, 9 danda

Two of my five first-pass claims were wrong, and both were wrong in the same direction: I read a
.txt line as broken without checking what the PDF drew on that line.

## The one new class worth fixing

**Drawn-but-not-text content is dropped.** Checkboxes, ticks, filled radio buttons, bullet glyphs
drawn as paths. 391_survey is 8 lost answers. The 8 zero-byte documents are the extreme case of the
same thing. TxtWriter needs to see drawn marks, not only text runs.

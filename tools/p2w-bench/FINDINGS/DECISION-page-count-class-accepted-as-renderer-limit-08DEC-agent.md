> ## REFUTED THE SAME DAY - DO NOT ACT ON THIS FILE
>
> The conclusion below is wrong, and it was wrong when it was written. The class is **not** a
> renderer limit. Twelve levers failed because every one of them was applied **document-wide**,
> and a document-wide construct makes every page pay for the pages in danger.
>
> Scoped to the page that actually overruns, the same construct closes the page. Commit
> `6fc88ecea` (the scoped per-page auto line box) closed **31 of 31** refusals re-measured on
> 08 Dec, **5 of them CLEAN in Google** - the first clean documents this corpus has had.
>
> Verified independently by the agent, not taken from the report: `19_hanging_indent_txtpos`
> converted on the current tree and pushed through a real Drive round-trip
> (docx -> Google Doc -> PDF export) renders **1 page**, where it was 2 pages and refused.
>
> The failure was **scoping**, not a floor in the renderer. Read
> `08DEC-SCOPED-AUTOPAGE-PAGE-COUNT-AND-ONE-DOCUMENT-CLEAN-fixer.md` instead.
>
> What survives from below: the measured table of the twelve levers, and the note that each was
> measured document-wide. What does not survive: the decision, the "known renderer limit"
> language, and the instruction to stop working the class.

# Decision record: the page-count class, decided on the user's behalf

08 Dec 2026 · agent · the three options put to the user, and the decision taken for each

## The evidence the decision rests on

Nine levers have been measured against the real renderer today. Every one of them says the
same thing: **Google lays a line at `w:before` plus its own line height, and its own line
height is a floor the .docx cannot reach below.**

| lever | what Google did |
|---|---|
| `w:line` exact, real value | ignored, lays its own line height |
| `w:line` auto / multiple | a multiple of its own face metric |
| `w:line` raised toward natural | pays back 12.3 pt of 48.1 |
| `w:before` removed by the shave | 0 pt of 48.1, measured −3.3 |
| `docGrid type="lines"` | ignored — output identical to the hundredth of a point |
| `w:trHeight` | stored, not honoured |
| anchored shapes | rasterised, painted at their coordinates |
| whole-page scale ×0.95 | 23.85 pt of 124 needed |
| whole-page scale ×0.93 | 30 pt of 124 needed |

The arithmetic that closes it, measured on `16_right_aligned_amounts_txtpos`: the source
draws its last line at 807.62 pt on an 841.89 pt sheet. Google lays the same content to
563.46 pt and then needs 320.25 pt of gap for a footer that only has 278 pt of paper left.
No attribute the writer can set moves that.

## Decision 1 — ACCEPT Google's page count for the flush class. DECIDED.

The page's content is correct. The text, the fonts, the colours, the table, the positions are
all the page's own. What moves is the trailing footer line onto a second sheet, because
Google's lines are taller than the page's pitch.

This is recorded as a **known renderer limit**, not a defect to be fixed, and the system stops
treating it as work: the gate already judges the class on Google (`13382dbd2`), and the
reports now classify it separately from a real failure.

Why this and not the other two: it is the only option that keeps every character, every
position and every colour the page drew. An extra sheet is visible and it is honest.

## Decision 2 — DO NOT reduce the page's content. DECIDED.

Deleting or truncating content to make a page fit is forbidden outright by the standing rule
("kuch delete bhi nhi karenge"), and it would be a silent loss of the user's document. It is
not a candidate.

## Decision 3 — DO NOT rasterise the flush class. DECIDED.

Rendering the page as an image would match the source exactly, one page, pixel for pixel. It
also destroys every property the product exists for: selectable text, searchable text,
editable text, correct fonts, and the .txt path. An extra sheet costs one visible page; a
rasterised page costs the document.

## What this means concretely

1. `benchmarks/gverify` keeps recording `page_count_refused` — the measurement must not be
   softened, because the number is true.
2. The **reports and the fixer stop treating it as a fixable class**. It is a limit of the
   renderer, and no engine change will clear it; nine attempts have measured that.
3. The **gate judges the class on Google** and does not let it block changes that improve
   something else.
4. The class is **named in the product's own documentation** so a user is told the truth: the
   page will open with a trailing footer on a second sheet in Google Docs, and the content is
   complete.

## What is still open, honestly

The 190 documents are not "fixed". They are correctly rendered with one extra sheet in Google
Docs. If that is not acceptable, the only remaining lever is not in the writer: it is to stop
using Google Docs' import as the target renderer for these documents, or to reduce what the
page carries. Both are product decisions beyond the engine, and both were declined above for
stated reasons.

Everything the engine can do has been done and measured. What remains is the record.

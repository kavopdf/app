# Two tools write benchmarks/DOCX-CHANGED.json, and only one of them is live

Audited 1 Dec. Written down rather than acted on, because the overlap is confusing but not dangerous, and
the rule here is that nothing is deleted to make a tree look tidy.

## What exists

| tool | flags | what it writes |
|---|---|---|
| `corpus-changed.py` | `--record`, `--list`, `--status` | `{"changed", "unmeasured", "todo", "of", "at"}` |
| `docx-content-changed.py` | `--record`, `--list`, `--write` | `{"todo": [...]}` |

**Both write `benchmarks/DOCX-CHANGED.json`. Both hash content rather than the file** - `corpus-changed.py`
hashes `word/document.xml` because a rebuilt `.docx` can differ in zip metadata while every part inside is
byte-identical, and `docx-content-changed.py`'s own finding entry says it "hashes the zip entries, not the
file".

## Which one is live

**`corpus-changed.py`.** Three things say so:

1. It carries a guard `docx-content-changed.py` does not: **"REFUSE TO ROTATE PAST A CHANGED LIST NOBODY HAS
   MEASURED"** - a second `--record` before the first list is scored compares the new bytes with themselves
   and reports nothing moved, so it refuses and says "Score them first (score-slice.py), then --record.
   `--force` records anyway."
2. It writes four more fields than the other one, and the guard reads `todo` out of the previous manifest.
3. `preflight.py:74`, `score-slice.py` and `FIXER-BRIEF.md` all name it.

**`docx-content-changed.py` is referenced exactly once in the repository** - in
`FINDINGS/ROW-PITCH-GUARDED-COSTS-15-OF-31-30NOV-fixer.md`, as the tool that established the zip-entry
fact. **Nothing invokes it.**

## Why this is worth writing down and not fixing

**It is not dangerous.** The one field the guard reads, `todo`, is written by both. Running the older tool
would drop `changed`, `unmeasured`, `of` and `at`, which changes what a report can say about the manifest
and nothing about whether a commit may land.

**It is confusing in the way that cost three runs this week.** `ad50326`, `a187440` and the changed-only
wiring were all mechanisms that existed and were not connected. A second tool that writes the same file is
the same shape of trap: the next person to reach for "the changed list tool" has a coin flip between one
with a guard and one without.

## What the next run should do

**Use `corpus-changed.py`.** If the older one is ever wanted for its zip-entry behaviour, it should be given
the same four fields and the same guard rather than run beside the live one. **Do not delete either** - the
finding entry that cites the old one is evidence, and a tool with no caller is not a tool with no value.

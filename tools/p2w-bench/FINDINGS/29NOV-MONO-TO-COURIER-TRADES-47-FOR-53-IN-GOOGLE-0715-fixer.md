# The mono face rename trades `47_margins` for `53_embedded_faces`. Net zero, measured in Google with `--docx`.

**29 Nov 2026, fixer slot 06:05.** Two documents, both directions, one renderer that matters.

## The belief this run inherited, and why it was wrong

The ledger carried a kept-looking claim from the 03:57 run:

> `DejaVuSansMono -> Courier New` in `DocxWriter.faceName`'s `BASE14`.
> `380_runbook_terminal_output` 41/42 (`47_margins`) -> **42/42**; `392_statistical_console_output`
> 41/42 -> **42/42**. Clean documents 50 -> 52.

`VERIFY-GOOGLE.md` says in one line why that number could not be right:

> **ALWAYS pass `--docx` to `verify_google.py`.** Without it `53_embedded_faces` and `54_image_dpi`
> pass unmeasured, and a face change then reads as "42 of 42" when the full instrument says 41/42.
> That exact hole is what made the font-map lead look landed on 27 Nov.

That sentence names this lead. This run closed the hole and measured it.

## The change measured

Three changes, all in `DocxWriter.faceName()`:

1. `base14Key(name)` — folds a face name to letters+digits, lower case, so `DejaVuSansMono`,
   `DejaVu Sans Mono` and `DejaVu-Sans-Mono` are one key.
2. The whole name is looked up **before** the `indexOf('-')` split, which was the real defect:
   `IKCJUC+DejaVu-Sans-Mono` (Prakashan, 75 runs) was read as family `DejaVu`, missed the table and
   was written into `w:rFonts` whole.
3. `BASE14` gains `dejavusansmono` and `dejavusansmonobook` -> `Courier New`.

Verified in the bytes, independently of the agent that proposed it: `Prakashan_Print_Fidelity_Handbook`
went from 75 runs `DejaVu-Sans-Mono` to **75 runs `Courier New`**, and `35_four_typefaces_one_page`
(`JEXUUP+DejaVu Sans Mono Book`) to 2 runs `Courier New`. The byte-level change is real and complete.

## The measurement, Google, `--docx`, before and after

Same instrument both times: `gverify.py --collect`, which passes `--docx` to `verify_google.py`
(`gverify.py:473-474`), so `53_embedded_faces` is scored and not skipped.

| document | before (store, engine `a05b20eb`) | after (Google, patched engine `3b282c31`) | delta |
|:--|:--|:--|:--|
| `380_runbook_terminal_output` | 41/42 — `47_margins` | **41/42 — `53_embedded_faces`** | the failure moved, the count did not |
| `392_statistical_console_output` | 41/42 — `47_margins` | **41/42 — `53_embedded_faces`** | the failure moved, the count did not |

`47_margins` does pass now — the monospace grid holds, which is what the rename was for. And
`53_embedded_faces` fails, because the `.docx` now declares a face (`Courier New`) whose embedded
metrics do not match the face the page drew. The instrument scores both, so the document is exactly as
far from clean as it was.

**Clean documents 50 -> 52 is not true.** It is 50 -> 50, and the 03:57 run's own report said the
number came from a collect that had no `--docx`.

## Why the hyphen half cannot be paid either

The one document that carries the hyphenated spelling is `Prakashan_Print_Fidelity_Handbook`, and its
store row is `status: page_count_refused` — 11 rendered pages against a 10-page source — so it has no
Google verdict at all and cannot acquire one until the page count is right. In the LibreOffice proxy
the rename moves it 26/47 -> 26/47, identical failing set, because LibreOffice *has* DejaVu Sans Mono
installed and was never substituting.

So of the 15 documents the rename can touch, **not one becomes clean**: two trade a failure for a
failure, one is unmeasurable, and the other twelve are either clean already or fail on checks a face
name cannot reach.

## What was reverted, and why

The engine change is **not committed**. A change that moves no document towards clean, and that makes
`53_embedded_faces` fail on two documents where it previously passed, is not a fix. Reverted with
`git checkout` on `DocxWriter.java`; the two store rows this run wrote (stamped `3b282c31`, an engine
that no longer exists in the tree) were reverted with it, because a row stamped to an absent engine is
corruption, not a record.

## The rule this leaves behind, stated without a class name

**A rename that changes which face a reader substitutes is a width change, and a width change is scored
by the embedded-face check as well as by the layout check it was aimed at. Measure both, in Google,
with the full instrument, or the fix reads as landed when it has only moved.**

That is why `--docx` is not a detail of `gverify.py`'s command line; it is the difference between a
measurement and a flattering one.

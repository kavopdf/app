# The glyph-truth rebuild resolves no font on any subset span, and the four instrument
# fixes that depend on it measured inert on the documents they were written for

**29 Nov 2026 · fixer slot 06:13- · tree `93612ee` · measured on the compiled corpus in
`/scratch/work/p2w/out` (214 converted on engine `f4ce54f257d15f1c`)**

## What was tried

Two sub-agents root-caused all five remaining `.txt` failures and proposed eight patches
(`FINDINGS/29NOV-TXT-FIVE-FAILURES-ROOT-CAUSE.md`, `FINDINGS/29NOV-PRAKASHAN-DUP-TABLE.md`).
Three of them are one-clause edits to `verify_txt.py` (the instrument, not the engine), so they
need no engine rebuild and no docx corpus pass:

    P6  a ZapfDingbats / no-Annex-D glyph contributes no character   -> 601 CLEAN
    P8  a glyph whose /ToUnicode destination is EMPTY contributes no character -> Prakashan t01/t03/t07
    P4  a t09 furniture key that also occurs outside the band is body text, not furniture

Both sub-agents measured P6 and P8 at **output level** (edit the real `.txt`, re-run the check).
Neither had built them in the instrument. This run built them.

## What was measured

Implemented in `glyph_truth()`: `_empty_codes()` for the empty-destination CIDs (43 across 13
fonts on Prakashan, matching the sub-agent's count exactly), a dingbat branch in the span
decoder and in `_ap_stream_text`, and a `stats` counter for each. Then the four target documents
were re-scored against the same `.txt` files, unchanged:

| document | before | after the three patches |
|:--|:--|:--|
| `601_fillable_admission_form` | t01 97.6 FAIL | **t01 97.6 FAIL — identical** |
| `Prakashan_Print_Fidelity_Handbook` | t01 98.5, t03 421/390, t07 1171/1120, t12 88 | **identical** |
| `041122-Account_Opening_Form` | t06 47477/127, t09 29/125, t12 14 | **identical** |
| `Account_Opening_Form_Fillable_filled` | t06 47562/127, t09 29/125, t12 14 | **identical** |

`stats` says why: `undeclared_face` is `[]` and `empty_dest` / `dingbat_dropped` are `None` on
both documents — **not one span reached the new branches.**

## Root cause, measured

`glyph_truth()` looks its font up by the trace's own font name:

    base, enc = facts.get((span.get("font") or "").lstrip("/"), ("", ""))

but `facts` is keyed on the resource name and on `/BaseFont` as the font dictionary reports it,
and the trace reports the **subset-prefixed** name. Measured on Prakashan: the dictionary key is
`Noto-Nastaliq-Urdu`, the trace reports `QXPZAC+Noto-Nastaliq-Urdu`, and the lookup misses. `base`
is therefore `""` for every subset span, so `_annex_d("")` is never asked, a ZapfDingbats face is
never named, and no per-glyph rule can fire. Adding the subset-stripped key to the lookup
(`facts.get(re.sub(r"^[A-Z]{6}\+", "", _fk))`) was tried and **still moved nothing** on these two
documents — the lookup fix alone is not sufficient, and the second cause is not yet identified.

This is the same shape as the docstring's own warning at `verify_txt.py:326-330` ("no document
uses a Symbol or ZapfDingbats face"), which the sub-agent showed is **false** at HEAD: 601 draws
2 ZapfDingbats characters and `Account_Opening_Form_Fillable_filled` draws 5. The rebuild has
never been exercised by a corpus document, and that is now measured rather than stated.

## Verdict

**All three patches were reverted. Nothing was committed.** An instrument change that moves no
number on the document it was written for is not a fix, and committing it would have restamped
214 `.txt` rows to an instrument whose behaviour differs from the last one in no measured way.

## What the next run should do

1. Find the second cause. `stats["declared"] == stats["glyphs"]` on both documents, which is
   consistent with the glyph path working and every character agreeing — so the ZapfDingbats
   spans are not in `get_texttrace()` at all. Enumerate `pg.get_texttrace()` and
   `pg.get_text()` for 601 and diff the character multisets: that is where the two `3`s come from,
   and until they are located no per-glyph rule can remove them.
2. `P4` (t09 body-exclusion) is independent of all this and was **not** built this run. It is one
   clause at `verify_txt.py:1421` and the sub-agent measured its arithmetic. It clears no document
   on its own but is a prerequisite for both bank forms.
3. `P1+P2` (600, the annotation duplicate) is engine-side and was not attempted.

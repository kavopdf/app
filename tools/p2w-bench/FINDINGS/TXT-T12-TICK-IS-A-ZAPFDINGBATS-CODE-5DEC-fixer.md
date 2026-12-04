# The two t12 regressions are one wrong character: ZapfDingbats `3` where the page draws a tick

**Run:** 05 Dec 2026, fixer slot 01:58 IST. Not fixed - diagnosed, with the fix named and its cost
measured. Left here so the next run does not re-derive it.

## The mechanism, measured

`601_fillable_admission_form` and `Account_Opening_Form_Fillable_filled` both fail `t12_word_invention`
by the same surplus character: `3`, twice on 601 and five times on Account. `t12` is a character
multiset difference - characters in the `.txt` the source side never saw - so the whole regression is
that one character.

It is not a writer invention in the ordinary sense. The document has two ticked checkboxes
(`enclosed_1`, `enclosed_2`, `/AS /Yes`) and their appearance streams are, byte for byte:

    q 0 w BT 0 g .9 1.7999992 Td /ZaDb 9 Tf (3) Tj ET Q

`/ZaDb` is ZapfDingbats, where code `0x33` is a20 - a heavy check mark. The engine (`5f025c38`) reads
that appearance stream, as it should, and writes the code point it finds, `'3'`, into the `.txt`. So
the document reads

    3 Class X marksheet

where the page draws a ticked box beside "Class X marksheet". `verify_txt.py`'s source reader does not
read widget appearance ink at all, so the `3` has nothing to match and `t12` charges it.

`5f025c38`'s own commit message already said this: "601 aur filled form t12_word_invention kho dete
hain, kyunki scorer ka source side annotation ink ko jaan-boojh kar chhodta hai - toh ticks 'invention'
padhe jaate hain. Yeh text loss nahi, instrument policy ka conflict hai."

## Why the obvious fix is the wrong one

Adding the appearance ink to the SOURCE side as the raw code (`'3'`) makes the multisets match and
clears both rows - and it would be making the instrument agree with a writer bug. `3 Class X marksheet`
is a wrong character that a reader sees. The `.txt` is supposed to describe the document.

## The fix to make

Both sides must translate the code, not one side:

1. **Engine** (`PdfToWord.readAnnotationAppearances`): when the appearance stream's font is a symbol
   encoding (`/ZaDb`, `/Symb`), map the code to its Unicode character before writing it. ZapfDingbats
   `0x33` -> U+2714. There is almost certainly an existing symbol map in the tree for the docx side;
   use it rather than a new table.
2. **Instrument** (`verify_txt.py`, `_src_pages`): read widget appearance ink the same way the writer
   does, with the same translation, so `t12` compares two descriptions of the same page.

## Cost, and why it was not started in this slot

`PdfToWord.java` is inside the DOCX fingerprint (`engine_fingerprint("docx")` excludes only
`TxtWriter.java`), so an engine change here makes `scope.py` say the change can reach the `.docx` - and
the docx table is already stale on this tree (`RANKING.csv` stamped `070054f9fae91c57`, live
`ea8e0248e6d72c51`). Landing it needs a docx re-measure as well as a txt one, which is a full slot, not
the tail of this one. Starting it here would have left an uncommitted engine diff and a staler docx
stamp - the exact failure that lost three runs of instrument work before this one.

## What is already true

`Account_Opening_Form_Fillable_filled` also carries `t06_encoding` and `t09_page_furniture`, which the
15 Nov baseline already had; only `t12` is new on it. `601_fillable_admission_form` is clean at baseline
and this is its only failure, so it is the document to prove the fix on: one character, one row.

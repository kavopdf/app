
## ANSWERED 07 Dec: the 59-only document exists, and this patch does not acquit it

`79_inr_indian_digit_grouping_table` is 41/42 failing `59_shape_anchor` alone - the condition this
finding ended on. The `_box_in_place` change was written, applied to `verify_google.py`, and the document
scored in Google with `probe-docx.sh`: **41/42 FAIL, source=35 render=26**. Its conviction is the size
class falling from 35 shapes to 26, not a source box standing in its own place, so `_box_in_place` finds
nothing to acquit and the patch is still worth 0 documents. The change is reverted. See
`FINDINGS/59-SHAPE-ANCHOR-THE-ONE-CHECK-DOCUMENT-IS-NOT-THE-BOX-IN-PLACE-CLASS-07DEC-relay.md`.

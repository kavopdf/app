# The stamp angle landed, and the triage of the 12 undecided frozen rows

**23 Dec 2026 · fixer · frozen row `defect-group-big:stamp` (attempt 1 of 10) — LANDED**

## What landed

`patches/stamp-angle-in-xfrm-rot-22DEC.patch` is now the default (`-Dp2w.stampRot=0` turns it off).
A rotated stamp box carries its angle in `<a:xfrm rot>` and each run is re-expressed in the frame's
own axes, instead of drawing the tilt as an `a:custGeom` parallelogram while anchoring at `rotDeg=0`.

Measured on engine `ded5e02b6021dfbd`, whole corpus, both renderers:

| | Google | LibreOffice |
|---|---|---|
| documents whose bytes moved | 11 | 11 |
| checks gained | **+10, 0 lost** | 9 of 10 gain; `15_stamp_on_scanned_page` −2 |
| documents that became fully clean | 0 | 0 |

Google, document by document: 01 37→38, 02 37→38, 06 37→38, 07 35→36, 08 35→36, 09 38→39,
11 37→38, 13 35→36, 15 33→34, 43 38→39. Every one gained `35_rotation` and no other check changed.

It had been held opt-in on `15_stamp_on_scanned_page` losing `43_within_10pt_x` and
`59_shape_anchor` in LibreOffice. **OWNERSHIP 4t settles that the other way**: on that same document
Google improved 33/42 → 34/42, and the cause is a renderer split — Google turns the box, LibreOffice
ignores `a:xfrm rot` on a text box (D-13/D-16), so one construct cannot place the text in both.

## The triage of the 12 undecided frozen rows (sub-agent 2, verified here)

All 122 patch files were tested with `git apply --check` against HEAD. **12 apply.** Ranked by
"most likely to move a document to passing every Google check":

1. **column** — owns `60_text_column_right_edge` (55 documents), 6 documents are one 18-fix from
   clean, and two unrefuted PdfToWord patches apply: `FINDINGS/TXT-RESIDUAL-REBASED-05DEC-fixer.patch`
   and `TXT-P2-RAISED.patch`. **This is the next row to take.**
2. **stamp** — the one this run landed.
3. **header-footer** — 6 documents sit at {18,44}; no engine patch, and the charge instrument
   (`cellGrowPinnedTw`) must be fixed first.
4. **font** — two patches apply, one file each; nearest document is 6 checks out.
5. **chars-missing** — widest check (61 of 244) but its GAPCAP patch no longer applies.
6. **encoding** — engine half already landed; the residue is a source-side reader defect.
7. **colour** — 34 documents fail `13_text_colours`, no patch, lever refuted at every dose measured.
8. **image** — `39_image_position`, `48_image_area`, `54_image_dpi` fail on **zero** documents.
9. **annotation** — `50_annotation_text` fails on 1 document in 244 and is unsatisfiable as written.
10–12. **ledger / measurement / audit** — infra; by construction no document can go clean from them.

`audit` is a DEAD-END: 15 items, 0 patches, owns no check.
`ledger` and `measurement` should be worked as instrument repairs and then earn their skip.

## Do not rebuild

The `stamp` row is closed by a landed fix. The `column` patches above are the measured next step, not
a re-derivation.

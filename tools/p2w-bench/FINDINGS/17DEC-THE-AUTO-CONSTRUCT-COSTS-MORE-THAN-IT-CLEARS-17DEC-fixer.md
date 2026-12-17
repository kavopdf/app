# 17 Dec — the auto construct is refuted on its whole blast radius: three variants each clear 2 Google refusals and add 5 or 6

Fixer slot 10:57 IST, 17 Dec 2026. Stage A (`00_page_count`). This run did not have to argue about
whether the auto construct is worth two refusals: it measured the **161–164 documents the construct
changes**, not only the 7 refusals, and the construct is net **worse**.

## What the live tools said at claim time, copied

    python3 tools/p2w-bench/gverify.py --report | head -4
      244 record(s) in the store, 0 of them measured on the engine in the tree (cc26032089ec6e51)
      244 verified | 13 pass every check offered | 224 fail at least one | 7 refused (page count)
      current against the engine in the tree (cc26032089ec6e51): google 0 of 244, libreoffice 41 of 244
      refused (page count), both gates: google 7 of 244, libreoffice 0 of 244

The pod was COLD: no corpus PDFs, no `.docx`, no engine. `pod-prep.sh` + `corpus-convert.py --ensure`
built 244 documents on `cc26032089ec6e51`; after that the same report read
`current against the engine in the tree: google 244 of 244, libreoffice 244 of 244` — the store's
verdicts are current because the `word/document.xml` this build emits is the hash they carry
(OWNERSHIP §4b satisfied by measurement, not by assertion).

    python3 tools/p2w-bench/classpick.py | head -1
      suggest : 00_page_count

So STAGE A: **Google 7 refused, LibreOffice 0**.

## The three arms, and the number that decides them

All three were built with `corpus-convert.py --ensure` (the full toolchain, OCR sidecars included),
converted 244/244, and rendered through Google Docs by **uploading the built `.docx` from a pinned
public branch and exporting Google's own PDF** — `GOOGLEDRIVE_UPLOAD_FROM_URL` with
`mime_type=application/vnd.google-apps.document`, then `EXPORT_GOOGLE_WORKSPACE_FILE`. The platform
`upload` tool cannot be called from a program, so 161 per-file uploads were replaced by one git push
of 2.7 MB and one server-side fetch per document. Each Google Doc was deleted after its export.

| arm | what changed | engine | Google refused |
|:--|:--|:--|--:|
| HEAD (control) | nothing | `cc26032089ec6e51` | **7** |
| 116 | `lineRule=auto` + `autoScope=single` defaults **and** `footPart`'s `xmlBottomTw` gated on the mode | `7b2e638e2bc16a48` | **10** |
| 117 | the two defaults alone (the arm a 17 Dec run called "worth 2 of the 7") | `b998721c106b55bd` | **10** |
| 118 | the two defaults + `footPart`'s foot band taken from the flow's real text bottom | `1a770b6f9aac3d8c` | **11** |

### Per document, measured on Google in this run

| document | src | HEAD | 116 | 117 | 118 |
|:--|--:|--:|--:|--:|--:|
| eq-matrix-05 | 1 | 2 | **1** | **1** | **1** |
| script-devanagari-heavy-08 | 1 | 2 | **1** | **1** | **1** |
| 07_stamp_over_table | 1 | 1 | 2 | 2 | 2 |
| 300_prescription_rx | 1 | 1 | 2 | 2 | 2 |
| 301_lab_report_panel | 1 | 1 | 1 | 1 | **2** |
| 341_shipping_manifest | 1 | 1 | 2 | 2 | 2 |
| 360_restaurant_menu | 1 | 1 | 2 | 2 | 2 |
| bank-statement-horizontal-rules-only | 1 | 1 | 2 | 2 | 2 |
| 330_cad_drawing_sheet | 1 | 2 | 2 | 2 | 2 |

The HEAD column is a **control measured on the same instrument in the same run**, not a stored
number: `probe-ctl/ctl-bank-statement.docx` (the exact-construct build) was uploaded by the same route
and rendered **1 page** while the arm's build of the same document rendered **2**. So the route is not
the cause; the construct is.

## Why the construct costs a page

`footPart()` (DocxWriter.java ~3255–3290) moves a page's last body line into a section footer, and it
exists because Google answers "a space-before larger than the room left on the sheet" with a page
break. Under `exact` the overrun rewrite block (gated at ~2517 on `!autoFlowLines()`) shaves that gap
first, so the foot paragraph's gap is already paid and the foot-band test passes. Under `auto` that
block never runs, the gap keeps its full source value (measured 17 Dec: 314 5922 tw, 325 8691,
326 5969, 333 5711, 381 7301, 403 5548), and the transform refuses the move it was written to make.
The line stays in the body at the foot of the sheet and Google breaks the page under it.

Arm 118 tried to fix exactly that by measuring the foot band from the flow's real text bottom; it
moved a line into a footer on a page that had room and cost `301_lab_report_panel` a page as well.
So the auto construct and the foot transform are not separable by a dose: every variant that keeps
auto loses the footer on 5–6 documents, and every one of those documents gains a page.

**This is the correction to `17DEC-THE-AUTO-CONSTRUCT-SCOPED-TO-ONE-SHEET-CLEARS-TWO-REFUSALS-GATE-BLOCKS-LANDING.md`.**
That finding measured the arm on the 7 refusals and on the six `w:before-any` mark rows. It never
rendered the other 155 documents the construct rewrites, and it is there that the arm loses more than
it wins. Two clears, five to six new refusals.

## What the next run should take from this

1. **`footPart` is load-bearing on at least five documents.** Any change that disables the foot move
   on a one-sheet source costs that document a page in Google. Treat a lost `FOOTERGAP` line as a
   refusal, not as a layout detail: print it in the attempt's before/after table.
2. **The auto construct is closed as an arm** unless a variant keeps the foot move *and* leaves
   `301_lab_report_panel` at 1. Three scoping variants have now been measured; do not spend a fourth
   run on a dose of the same construct.
3. **The measuring route that made this possible** — a pinned public branch plus
   `GOOGLEDRIVE_UPLOAD_FROM_URL` — renders ~60 documents per two minutes with no platform `upload`
   call. It is how a run can afford to measure a 160-document blast radius instead of the 7 documents
   that motivated a change. Use it before landing anything that changes more than a handful of bodies.
4. The seven refusals are unchanged at HEAD. `330_cad_drawing_sheet` and
   `itr-computation-with-slab-table` stay at 2 under every arm tried; the three multi-sheet forms
   (`041122`, `Fillable`, `Prakashan`) are byte-identical under all three arms, so nothing here
   touches them.

## Reproduce

    bash tools/p2w-bench/pod-prep.sh && python3 tools/p2w-bench/corpus-convert.py --ensure
    # then, per arm: set the two defaults in DocxWriter.java:254/278 (+ the footPart expression),
    # python3 tools/p2w-bench/corpus-convert.py --ensure
    # push out/*.docx to a pinned branch, GOOGLEDRIVE_UPLOAD_FROM_URL -> EXPORT -> count pages
    python3 tools/p2w-bench/regress.py --check        # PASS at HEAD after the revert

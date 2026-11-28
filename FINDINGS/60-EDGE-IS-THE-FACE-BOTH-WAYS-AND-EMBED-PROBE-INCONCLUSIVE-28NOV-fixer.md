# The 60 edge is the FACE, confirmed on one document both ways - and the embedding probe did not reach a valid embed

**28 Nov 2026 · fixer · engine a05b20eb05fe0fc8 · 1 live Google round trip + 1 LibreOffice render of the same .docx**

## What I believed at the start of the slot

`FINDINGS/ARCHITECTURAL-GAPS-font-embedding-numbering-footnotes-0923-agent.md` ranks font embedding
first of four gaps: **0 of 213 documents embed a face**, Effra appears in 1191 runs and is on no phone,
and it proposes that embedding may be the answer to the class the pipeline is stuck on - `18_displacement`
(47.1 CLEAN) - as well as `60_text_column_right_edge` (21.1 CLEAN). Nothing had ever built it.

`FINDINGS/FONT-MAP-REFUTED-53-FORBIDS-ANY-WIDTH-CHANGING-RENAME-28NOV-fixer.md` had already measured the
other exit: renaming DejaVu to Verdana makes `60` pass on five documents and makes `53_embedded_faces`
fail on all of them plus three clean controls. So a rename is a trade, not a fix, and embedding is the
only route that could satisfy both checks at once.

## What I measured

**The mechanism, both ways, on one document, in this slot.** `313_power_of_attorney` is 41/42 in Google,
failing only `60_text_column_right_edge`, `med_dy` 1.2 pt - it is not a displaced document.

| renderer of the SAME `.docx` | face drawn | widest line x1 | check 60 |
|:--|:--|--:|:--|
| LibreOffice (has DejaVuSerif) | `DejaVuSerif` | **539.85 pt** | **PASS - 42/42** |
| Google Docs (substitutes) | `Calibri`, `ArialMT` | **477.66 pt** (stored) | **FAIL - 41/42** |
| source PDF | `DejaVuSerif` 10 pt | 538.57-538.63 pt | - |

`python3 tools/p2w-bench/verify_google.py <corpus>/313_power_of_attorney.pdf <lo render> --docx <engine .docx>`
prints `42/42 PASS`. The `.docx` is not wrong. Google does not have the face, draws ~12 % narrower
advances, and every line ends short of the column it was measured into.

**This agrees with a sub-agent's census run in this slot** (59 stored documents fail `60`; 48 of the 59
PASS under LibreOffice on the same `.docx`; all five documents whose only failure is `60` pass under
LibreOffice). It also agrees with the stored instrument note that `09_font_names` "fired on Google's
substitution, which no .docx change can move, so it is not a check".

## The probe that did not answer the question

I post-processed the engine's own `.docx` into an OOXML-embedded one: `word/fontTable.xml` with
`<w:embedRegular r:id="rIdFont1" w:fontKey="{GUID}"/>`, the `.odttf` part with the first 32 bytes XORed
by the font key, `word/_rels/fontTable.xml.rels`, `[Content_Types].xml` entries and
`<w:embedTrueTypeFonts/>` in `settings.xml`. Then, live:

    GOOGLEDRIVE_CREATE_FILE -> doc 1_6SM9Oxt-SfG5mH7mpEMR8VTcmwsVPjTqU3ujqXZjZQ ("probe-313-embed")
    GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE -> application/pdf, 69322 bytes

Google drew it in **`Calibri` and `ArialMT`**, widest line **480.14 pt** - the same substitution as the
un-embedded file (477.66). **But that is not a verdict, and it must not be recorded as one.**

**The self-test that refutes it.** I rebuilt the same probe with the declared family renamed to
`ProbeFaceX`, a name installed on no box here, so a renderer can only draw it by decoding the `.odttf`.
LibreOffice drew it in **`NotoSans`** - twice, with the key bytes in both orders, and again after moving
the relationship to `fontTable.xml`'s own rels part. **LibreOffice never decoded my embed.** So the
probe measured Google ignoring a *malformed* embed, not Google ignoring a *valid* one.

**The question is still open.** The honest statement is: the odttf wiring above is not yet known to be
correct, and until a renderer decodes it locally, no Google round trip can answer whether Google honours
an embedded face.

## What is now true

1. `60_text_column_right_edge` on `313` is **entirely face substitution**: same `.docx`, 42/42 with the
   face, 41/42 without it. There is no geometry left to fix in that document.
2. The class is therefore **not reachable by an engine geometry change**, and not by a rename
   (`53` forbids a width-changing one, measured on 5 documents + 3 controls on 28 Nov).
3. The remaining exits are exactly two, and both are still unmeasured: **a valid embedded face Google
   honours**, or **the class is a renderer limitation and belongs in EXEMPT** with this measurement.
4. The embedding gap is **still 0 of 213**, and the first thing to build is not the engine - it is a
   **local decoder check**: build one `.odttf` that LibreOffice (or Word) actually draws under a name no
   box has. Until that prints the embedded family in the PDF, every Google round trip on an embed is a
   round trip that cannot fail honestly.

## What would prove this wrong

- A renderer drawing `ProbeFaceX` from the `.odttf`, followed by a Google export still showing `Calibri`:
  that would make "Google ignores embedded fonts" a **measured** finding and close the gap for good.
- A Google export of the embedded file drawing `DejaVuSerif` at x1 ~538.6: that would make embedding the
  fix for `60` on the 12 DejaVu documents and worth a corpus-wide implementation.
- A document where the same `.docx` fails `60` under LibreOffice as well: that document is not face
  substitution and this finding does not cover it (the sub-agent's census counted 10 of 59).

## Reproduce

    python3 tools/p2w-bench/corpus-convert.py --ensure
    soffice --headless --convert-to pdf <out>/313_power_of_attorney.docx --outdir lo
    python3 tools/p2w-bench/verify_google.py <corpus>/313_power_of_attorney.pdf lo/313_power_of_attorney.pdf \
        --docx <out>/313_power_of_attorney.docx      # 42/42 PASS

The probe builder is `/scratch/work/probe313/embed.py` in the run's sandbox; it is 70 lines and is
reproduced by the six wiring steps named above.

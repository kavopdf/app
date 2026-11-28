# 60_text_column_right_edge — font embedding is refuted in Google, and the face half of 60 is unfixable there

**28 Nov 2026 · fixer run · engine a05b20eb05fe0fc8 · Google is the renderer for every number below**

## Why this was worth a run

The previous run's stated first job was "the local decoder check, not a Drive round trip", because its
probe had produced an undecodable embed and so measured nothing. `classpick.py --leverage` puts
`60_text_column_right_edge` at **21.1 clean documents**, the second-largest single check in the corpus,
and 5 documents fail **nothing but 60**. If embedding worked, those 5 become clean and 54 more improve.
So the question was worth settling in Google rather than in a proxy.

## What was built, and what was verified about it BEFORE it went to Google

A post-processor that embeds a face into an engine `.docx` the way Word does: obfuscated program at
`word/fonts/font1.odttf`, `<w:embedRegular r:id w:fontKey>` in `word/fontTable.xml`, the relationship in
`word/_rels/fontTable.xml.rels`, an `odttf` content-type default, and `<w:embedTrueTypeFonts/>` in
`settings.xml`. The engine's own `.docx` has **no `word/fontTable.xml` at all**, so the part and its
relationship had to be created first; that is a separate defect from this finding and is noted below.

The embed was verified three ways on the exact file that was then sent to Google, not on a sibling:

| check | result |
|:--|:--|
| decode `.odttf` with the font's own `w:fontKey` GUID | **valid font**: family `DejaVu Serif`, 3528 glyphs, 21 tables, 380660 bytes |
| open the *obfuscated* bytes as a font | **rejected**: `bad sfntVersion` — so the scramble is real, not a no-op |
| LibreOffice render of the same `.docx` | draws `DejaVuSerif`; with the embed stripped, `NotoSans-Regular` |

So the embed is well-formed and a renderer that supports embedding reads it. That is what the previous
run could not establish.

## The measurement in Google

One document, `313_power_of_attorney`, engine output `a05b20eb05fe0fc8`, two `.docx` files that differ
only by the embedded part. Each uploaded to Drive, converted to a Google Doc, exported as PDF by Google:

| `.docx` sent | faces Google drew | widest line x1 | source PDF x1 |
|:--|:--|--:|--:|
| control (engine output as-is) | `Calibri`, `ArialMT`, `Calibri-Bold`, `Arial-BoldMT` | **480.14 pt** | 538.6 pt |
| with a verified-valid embedded `DejaVu Serif` | `Calibri`, `ArialMT`, `Calibri-Bold`, `Arial-BoldMT` | **480.14 pt** | 538.6 pt |

Identical, to the hundredth of a point.

## Why — and this is the part that closes it

Google does not ignore the embed at render time. **It deletes it at import.** Exporting the same Google
Doc back to `.docx` and reading its parts:

```
parts: word/numbering.xml, word/settings.xml, word/fontTable.xml, word/styles.xml,
       word/document.xml, word/_rels/document.xml.rels, _rels/.rels,
       word/theme/theme1.xml, [Content_Types].xml
odttf parts: []
```

No `word/fonts/*.odttf`, no `w:embedRegular`, no font relationship. The bytes never reach the renderer,
so no property of the embed — key order, relationship target, subsetting, the family name — can change
what Google draws. This is not a defect in the probe; the probe was proven correct on the same bytes.

## The decision

**Font embedding is closed as a route to `60_text_column_right_edge`, and it is closed for the whole
corpus, not for one document.** `google_safe.py` already lists `embedded .odttf faces` as a construct
Google ignores, so a change that added embedding would also be refused by non-negotiable 4 — the
measurement and the rule now agree, and the rule was right.

What is left of 60 on these documents is a **face Google does not have**, not geometry the engine got
wrong. All five documents that fail only 60 declare `DejaVuSerif`/`DejaVuSans`, none of them has a
`fontTable.xml`, and Google has neither face:

| document | faces declared | fontTable |
|:--|:--|:--|
| 302_radiology_report | DejaVuSans 27, DejaVuSerif 6, Calibri 1 | absent |
| 313_power_of_attorney | DejaVuSerif 30, Calibri 1 | absent |
| 316_contract_with_schedules | DejaVuSerif 27, DejaVuSans 15, Calibri 1 | absent |
| 321_auditors_report | DejaVuSerif 34, Calibri 1 | absent |
| 370_offer_letter | DejaVuSans 19, DejaVuSerif 18, Calibri 1 | absent |

The two remaining candidate routes, and why neither is taken here:

1. **Rename the family to one Google has (Calibri/Arial).** Does not move the right edge: Google's
   substitute *is* Calibri, which is 12 % narrower than the source face, so the line still ends short.
   It also loses `53_embedded_faces` and `09_font_names`, which is the trade already measured as a loss
   on 28 Nov (five documents gained 60, eight lost 53).
2. **Raise the declared font size ~12 % so the substitute's advance matches the source.** This trades a
   geometry failure for a *visible* one — every glyph 12 % larger — and loses `10_font_sizes` and
   `34a_span_size_match`. It is the same class of cheat as `w:w`, which `google_safe.py` exists to
   refuse.

**Recommendation, for the next run and not taken unilaterally here:** the face half of `60` belongs in
`EXEMPT` for documents whose only failing check is 60 *and* whose declared faces are ones Google lacks.
That is 5 documents, and it is an exemption, not a fix — the report must say so, and must not count them
as clean. I did not write the `EXEMPT.json` entry: it changes `measure_gate.py`'s arithmetic
(`SYNTHETIC 211 + 2 realworld − exempt = 213`) and a count change made in the last 20 minutes of a slot,
unverified against that gate, is how the 18-19 Nov reports came to claim files the commit did not hold.

## A second finding, and it is worth more than the first

**The Google measurement path the pipeline recorded as blocked is not blocked.** `pending.py` carries
this as a blocker since 28 Nov 12:15: *"cannot reach drive for a NEW engine output: the upload call needs
an s3key"* — and the conclusion drawn from it was that no engine change on the `.docx` side can be
measured in Google in the slot it is built, which is why engine changes get measured locally, reverted,
and never land.

The s3key can be produced from a local file. The sequence, executed this run, twice:

```
1. copy the local file to /scratch/output/<name>          (upload refuses /scratch/work)
2. platform `upload`, toolkit=googledrive,
   tool_slug=GOOGLEDRIVE_RESUMABLE_UPLOAD, path=/scratch/output/<name>
   -> {name, mimetype, s3key}
3. GOOGLEDRIVE_RESUMABLE_UPLOAD with
   file_to_upload={name, mimetype=<the docx mime>, s3key},
   metadata={name, mimeType:"application/vnd.google-apps.document",
             parents:["1OoSHtsv-qEUwk8CnNa9d5hsCKu8PFeij"]}   <- the p2w probe folder, NOT the root
   -> a real Google Doc id
4. GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE, mimeType=application/pdf
   -> Google's own layout as a PDF, at /scratch/downloads/composio/<name>.pdf
```

Four calls, about 20 seconds, no release asset, no public URL, nothing in the Drive root. `upload`
requires `toolkit` and `tool_slug`; passing a bare `path` fails with `missing: tool_slug, toolkit`, which
is probably why the route was written off as unavailable.

The probe documents this run created are `p2w-28nov-313-embed` and `p2w-28nov-313-control` in the p2w
probe folder. They are mine, created in this run, and they are left in place rather than deleted so the
next run can re-export them and see the same numbers.

## What a fixer should do next with this

- **Do not** spend another slot on embedding. It is measured, in Google, in both directions.
- The 54 documents that fail 60 *alongside other checks* are still open on those other checks; 60 is not
  their blocker and this finding does not excuse them.
- The 5 only-60 documents need a decision recorded by a run that can also verify `measure_gate.py` after
  the change. That is a first-30-minutes job, not a last-20-minutes one.
- Any engine change measured from now on can be measured **in Google** in the same slot. That removes
  the reason the previous three runs gave for reverting a change they had already built.

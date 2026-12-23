# 24 Dec (fixer) — zip-clock determinism lands; the column residual patch is measured and REFUSED

Stage B. Two real attempts this run, one landed, one refused. Both measured on the engine in the
tree with the full corpus, not a sample.

Engine before: `ded5e02b6021dfbd` · after the landed patch: `f909929be1cbc03c`.

---

## ATTEMPT 1 — `defect-group:image` — `docx-zip-clock-reproducibility-30NOV` — LANDED

### The change
`FINDINGS/docx-zip-clock-reproducibility-30NOV.patch`, applied clean (1 file,
`app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`, +27/-3). Every zip entry now carries a
fixed wall clock (`FIXED_ZIP_TIME = 315532800000L`, 1980-01-01T00:00:00Z) through a new
`entry(String)` helper, instead of the moment the document was written.

### Before and after, measured
The same PDF (`legal-pleading-us-02`) converted twice, two seconds apart, on each engine:

| engine | sha256 run 1 | sha256 run 2 | identical? |
|:--|:--|:--|:--|
| HEAD `ded5e02b6021dfbd` | `bcf65fe4e4f142ce37910c5e0ccae273…` | `ee125305a77e2d6ad5c089d653d139696…` | **NO** |
| patched `f909929be1cbc03c` | `36d234c1760d052fde206cc23659aa85…` | `36d234c1760d052fde206cc23659aa85…` | **YES** |

This is the defect the brief keeps tripping over: "their `word/document.xml` does not reproduce
byte-identically across two builds of the SAME engine, so every rebuild retires their verdict"
(17 Dec note, `330` and `itr`). A .docx that carries its own build time is not a function of its
input, so every "did this document change?" instrument answered "changed" for all 244 whether or not
anything moved.

### Why it is safe to land
- **It moves no document.** `corpus-changed.py --record`: *244 .docx recorded: 0 changed since the
  last record, 0 never measured, 0 to measure* — and the gate's own line: *docx bytes: 243 of 243
  .docx unchanged in this build (engine `f909929be1cbc03c`, 0 of 244 moved)*. A zip timestamp is not
  a construct: Google does not read it, LibreOffice does not read it, and no layout depends on it.
- **No new debt.** `regress.py --stamp` re-runs the same check and refuses on new debt; it passed
  and recorded the new engine. `regress.py --check` then exits **0**: *docx: no document got worse,
  and no new one joined the debt · debt ratchet: no document joined or deepened the debt ·
  google-safe: no construct Google ignores has spread*.
- The txt leg is out of scope by `scope.py`'s own proof (`TxtWriter` is not on this path).

### What this buys the pipeline
Every future before/after probe, `corpus-changed.py`, and `measure1.py` comparison is now a real
comparison rather than a timestamp diff. It also removes the class of "a refusal left the count
without being cleared" described on 17 Dec for `330` and `itr`.

---

## ATTEMPT 2 — `defect-group-big:column` — `TXT-RESIDUAL-REBASED` — MEASURED, REVERTED

### The change
`FINDINGS/TXT-RESIDUAL-REBASED-05DEC-fixer.patch`, applies clean (1 file, `PdfToWord.java`,
+81 lines: `mergeRaisedFragments` / `isRaisedFragment`, joining a raised script fragment back onto
the line it belongs to).

### Measured — the txt leg IMPROVES, and nothing is lost
Full corpus, both trees converted by `corpus-convert.py` (same production path the verifier reads,
`/scratch/work/p2w/out`), both scored by `restamp_txt.py`:

| quantity | HEAD `ded5e02b` | patched `27ed54ed` | delta |
|:--|--:|--:|--:|
| .txt clean of 244 | **240** | **241** | **+1** |
| documents with more failing checks | — | — | **0** |
| documents with fewer failing checks | — | — | **1** (`legal-pleading-us-02`) |

`legal-pleading-us-02`: `t08_line_order` `(18, 17, False, True)` at HEAD → not failing at patched.
Character-level proof that nothing was lost or invented, same document:

```
non-space chars HEAD 1415  PATCHED 1415
surplus in PATCHED (invented): 0 {}
deficit in PATCHED (lost):     0 {}
lines HEAD 75  PATCHED 52      tokens HEAD 291  PATCHED 291
```

The 23 missing lines are raised line-number fragments merged onto their host lines — which is the
`.txt` product rule (a row of the original stays one line). `t08`'s partner population legitimately
shrinks because the artefact it was measuring was fixed; `t01_word_accuracy`, which owns character
presence, passes.

### Why it is REFUSED anyway
The patch is in `PdfToWord`, which feeds the `.docx` as well. The docx leg moved 22 documents'
`word/document.xml`, and `regress.py --check` refused:

```
  eq-mixed-06: w:drawing 36 now, the mark has 12 for this document
  eq-mixed-06: wp:anchor 36 now, the mark has 12 for this document
  eq-mixed-06: w:before-any 73 now, the mark has 65 for this document
  form16-part-b: w:before-any 154 now, the mark has 153 for this document
  table-of-contents-dot-leaders: w:before-any 57 now, the mark has 54 for this document
  text-held-twice-shadow-text: w:before-any 47 now, the mark has 46 for this document
  REFUSED. This commit would land a regression or an unmeasured engine.
```

`eq-mixed-06` verified by hand at both engines: `w:drawing`/`wp:anchor` 12 → 36, `document.xml`
59,607 → 86,093 bytes. A math document tripling its drawing elements is a raised-fragment merge
firing where an exponent must stay raised — the predicate's own header says it excludes
"a raised digit after a LETTER", and on this document it does not hold.

### What the next attempt must do
Google is primary and this change cannot be certified without it. Two options, in order:
1. **Re-measure Google for the 22 changed documents** (`gcheck.py` on a release of this build), then
   land if no Google document gets worse. The txt +1 and the character proof are already in hand.
2. **Narrow the predicate** so it cannot fire on math faces (`CM*`/`CMSY`/`CMEX`), re-convert, and
   re-run the ratchet — `eq-mixed-06` is the one document where the mark triples, and the four
   `w:before-any` increments may fall out of the same narrowing.

Do not land it as-is: `w:before-any` grew on four further documents and the ratchet has no override.

---

## State left behind
Tree at `f909929be1cbc03c` with the zip-clock change only. Corpus reconverted to it (244 of 244).
`.txt` re-stamped at the tree engine (240 of 244 clean, unchanged). `regress.py --check` exit 0.
Nothing deleted. No document worse in either format.

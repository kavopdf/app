# `53_embedded_faces` on `302_radiology_report` — can it be made to PASS?

**Engine in the tree: `2d7332b40254490c`** (`sha256(name+bytes of every app/.../engine/*.java, minus TxtWriter.java)[:16]`,
`corpus-convert.py:engine_sources("docx")`). The engine **was built** for this report (JDK 17 fetched by
`tools/p2w-bench/build-engine.sh`, 164 s), `302` **was converted** with the pipeline's own `ConvertAll`
(including `ReadingOrder.apply`), and the check was run against those bytes. Nothing was committed, pushed
or deleted; no repo file was edited.

**Headline, before the details:** on the current tree `53_embedded_faces` **already PASSES on
`302_radiology_report`**. The stored `41/42 … failed: [53_embedded_faces]` record is not reproducible from
the engine in the tree, and the only bytes that produce it are bytes in which the serif runs have been
renamed by hand. There is therefore no engine change to make, and the diff is empty.

---

## 1. What `53_embedded_faces` actually measures

It is **not** a check about embedding. It never opens a font file, never looks at `word/fontTable.xml`,
never looks at `word/fonts/*.odttf`, never looks at `w:embedRegular` — and never looks at what Google
rendered. It reads the **names of the families written into `w:rFonts` in the engine's own `.docx`** and
compares them with the **families the source PDF drew glyphs with**, weighted by characters.

`tools/p2w-bench/verify_google.py:2105-2113` (the check's own statement of intent):

```python
    # ---- 53 embedded font names -------------------------------------------
    # 09_font_names counts distinct faces and allows the count to fall by 20 %; it never
    # asks WHICH face went. This asks, for every family the source PDF DRAWS WITH, whether
    # the converted document still puts that text in that family - which is what decides
    # whether the metrics, the glyph coverage and the look survive.
    #
    # MEASURED ON THE .DOCX, NOT ON THE RENDER. Until 13 Nov this compared the source
    # against the PDF the renderer exports, and that is the wrong side of the pipeline. The
    # engine's own decision is written into the .docx: DocxWriter.runXml writes w:rFonts
    # w:ascii for every run that has a face (DocxWriter.java:3108-3112) and w:b/w:i carry
    # the style.
```

The two sides (`verify_google.py:2151-2154`):

```python
    SHARE_FLOOR = 0.25

    s_fa = faces(src)                                  # family -> chars the PDF DREW with
    d_fa = docx_faces(docx_path) if docx_path else None # family -> chars the .docx NAMES
```

The predicate (`verify_google.py:2190-2215`):

```python
        for bucket, members in groups.items():
            got_chars = d_fa.get(bucket, 0) + sum(d_fa.get(m, 0) for m in members if m != bucket)
            want_chars = sum(s_fa[m] for m in members)
            want = want_chars / s_tot
            got = got_chars / d_tot
            ratio = (got / want) if want else (1.0 if got else 0.0)
            if ratio < SHARE_FLOOR:
                for m in members:
                    lost.append((m, round(ratio, 3), s_fa[m]))
        kept = len(s_fa) - len(lost)
        ...
        c["53_embedded_faces"] = (len(s_fa), kept, len(s_fa) == 0 or not lost)
```

with the two readers at `verify_google.py:4726` (`faces`, walks `page.get_text("dict")` spans) and
`verify_google.py:4773` (`docx_faces`, walks `word/styles.xml` + `word/document.xml` only — its docstring
says so, and `zipfile.ZipFile(path).read("word/document.xml")` is the whole of its input).

**One-sentence predicate.** For every reader-family the source PDF drew glyphs with (grouped through
`SAME_FACE`/`face_bucket`), the `.docx` must carry at least 25 % of that family's *share* of characters
under the same normalised family name — the name the engine wrote, not the face any renderer picked.

Two properties matter for this document:

* The render is not an input. Google's substitution cannot fail this check, and an engine fix cannot be
  defeated by it.
* With `--docx` absent the check is **vacuously true** — `verify_google.py:2164`:
  `c["53_embedded_faces"] = (len(s_fa), 0, True)`, announced on stderr as "faces unmeasured". Any claim
  that a `.docx` change "cleaned" a document must be scored through `gverify.py --collect`, which always
  passes `--docx` (`gverify.py:519`).

---

## 2. Why does 302 fail it? — it does not, on this tree

### 2.1 The facts I verified (not re-derived)

| claim | verified how | result |
|:--|:--|:--|
| 302 is one of 213 corpus documents | `benchmarks/gverify/` has 214 json, `RANKING.csv` | holds |
| its stored verdict is 41/42, only `53_embedded_faces` failing | `benchmarks/gverify/302_radiology_report.json` | **holds as a record** (`"passed": 41, "total": 42, "failed": ["53_embedded_faces"], "engine": "2d7332b40254490c", "checks": "390200-1796126428", "at": "2026-12-01T12:07:14"`) |
| four more documents fail 53 alongside other checks | scan of all 214 records | **holds** — `601_fillable_admission_form`, `payslip-label-left-amount-right`, `price-list-right-aligned-amounts`, `salary-slip-corporate`, and no sixth |
| check 53 lives in `verify_google.py` | §1 | holds |
| the engine embeds nothing | `grep -n "fontTable\|embedRegular\|w:embed\|obfuscat" app/src/main/java/com/kavopdf/app/engine/` | **zero hits.** `DocxWriter` writes `w:rFonts` and no `word/fontTable.xml`, no `word/fonts/*.odttf`, no `w:embedRegular` anywhere |

### 2.2 The measurement

Source (`p2w-bench/fitz`, the check's own `faces()`):

```
{'dejavusans': 628, 'dejavuserif': 567}        # /Resources has Helvetica too; nothing is drawn in it
```

`DejaVuSans`, `AAAAAA+DejaVuSans-Bold`, `AAAAAA+DejaVuSerif` — the bold is folded into `w:b`, which 53
does not score.

`.docx` built by the engine in the tree, through the pipeline's own entry point (`ConvertAll`, so
`classifyHeadings` **and** `ReadingOrder.apply` ran), read back with the check's own `docx_faces()`:

```
{'dejavusans': 628, 'dejavuserif': 567}        # total 1195 of 1195 source characters
```

`document.xml` names exactly two families, `DejaVuSans` and `DejaVuSerif`; `fontTable.xml` is not present
in the package at all (`[Content_Types].xml, word/document.xml, word/styles.xml, word/theme/theme1.xml,
word/settings.xml, …`).

Every ratio is 1.000, `lost` is empty, and the check records `(2, 2, True)`:

```
302_radiology_report.pdf               42/42 PASS        # --docx passed, gd = source copy (render-side checks inert)
302_radiology_report.pdf               41/42 FAIL        # gd = LibreOffice render of the same .docx
    18_displacement              source=0        render=1
   53_embedded_faces {'source': 2, 'render': 2, 'ok': True}
   60_text_column_right_edge {'source': 0, 'render': 0, 'ok': True}
```

The LibreOffice leg is the useful one: it is a reader that **has** DejaVu, and it sets the widest body
line at **543.26 pt** against the source's **543.74 pt** (−0.48 pt, −0.09 %), left edges within 0.12 pt.
The `.docx` is faithful; `53` says so and `60` agrees in a renderer that has the face.

### 2.3 The four sibling failures reproduce exactly — so the check is not broken

Same engine, same session, same reader:

| document | source faces (chars) | `.docx` faces (chars) | 53 |
|:--|:--|:--|:--|
| `601_fillable_admission_form` | helvetica 537, **zapfdingbats 2** | arial 530, calibri 7 | **FAIL** `zapfdingbats` 0.000 |
| `payslip-label-left-amount-right` | liberationsans 1354, **dejavusans 25**, liberationmono 20 | arial 1378, dejavusans 1, couriernew 20 | **FAIL** `dejavusans` 0.040 |
| `price-list-right-aligned-amounts` | liberationsans 321, liberationserif 1609, liberationmono 342, **dejavusans 38** | arial 321, timesnewroman 1647, couriernew 342 | **FAIL** `dejavusans` 0.000 |
| `salary-slip-corporate` | liberationsans 1653, **dejavusans 17** | arial 1669, dejavusans 1 | **FAIL** `dejavusans` 0.059 |
| `302_radiology_report` | dejavusans 628, dejavuserif 567 | dejavusans 628, dejavuserif 567 | **PASS** |

Those four ratios are the exact numbers the check's own comment block predicts (`verify_google.py:2138-2142`:
"`zapfdingbats` on 601…, `dejavusans` on price-list (38 rupee signs); the two partial ones, 0.040 and
0.059"). The instrument is sound and reproducible. **302 is the single outlier**, and it is the only
document in the corpus that draws a DejaVu face — which is precisely why a DejaVu-specific accident shows
up on it and nowhere else.

### 2.4 The only bytes that make 302 fail 53 are renamed bytes

Zip surgery on the engine's own output, one name changed and nothing else (this is the shape of every
"let us make Google render it wider" experiment in `FINDINGS/`):

```
document.xml with DejaVuSerif -> Noto Serif
docx_faces -> {'dejavusans': 628, 'notoserif': 567}
53        -> FAIL, "dejavuserif kept 0% of 567 chars"
```

So the stored `53` FAIL on 302 is a statement about a `.docx` whose serif runs were renamed. The engine
in the tree does not rename them: `faceName()` (`DocxWriter.java:7540-7597`) strips the subset tag, the
PS/MT suffix and the style suffix, then consults `BASE14` (`DocxWriter.java:7600-7616`), which contains
**no DejaVu entry at all** — so `DejaVuSerif` goes into `w:rFonts` whole, which is what 53 wants.

### 2.5 Why the record can say otherwise

`verify_google.py:4888-4900`: the `engine` field of a verdict is `regress.engine_fingerprint("docx")`
**computed live from the tree at scoring time**, not a hash of the `.docx` that was scored. And the json
record carries `document`, `source_file`, `render_file` — **no `.docx` identity** (`verify_google.py:6733-6740`).
`gverify.collect()` guards `.stamp` against the tree (`_stamp_vs_tree`, `gverify.py:402-447`) but nothing
guards the *bytes of one file in `out/`*: a `.docx` hand-modified by `probe-docx.sh`-style zip surgery, or
left over from a build of a tree that has since been reverted, scores under the current engine's
fingerprint. `FINDINGS/60_text_column_right_edge-vs-53_embedded_faces-DEJAVU-UNSATISFIABLE-01DEC-fixer.md`
records exactly such a rename being built and scored on this document on 1 Dec.

Independent corroboration that 53 passes on 302 with the engine's own naming: `FINDINGS/60-EMBED-IS-A-NO-OP-IN-GOOGLE-29NOV-fixer.md`
uploaded three `.docx` arms of 302 to Google Docs and exported each — all three scored 41/42 with
`60_text_column_right_edge` failing and **`53_embedded_faces` passing**. That is a Google-side measurement,
not a local one.

### 2.6 So which of (a)–(d) is it?

* **(a) a font the `.docx` names but does not embed — true of the file, but not the answer.** The `.docx`
  names `DejaVuSans`/`DejaVuSerif` and carries no font part whatsoever (the engine writes no
  `word/fontTable.xml`, no `*.odttf`). 53 does not read font parts, so embedding cannot change its verdict
  either way, and the absence of an embed cannot fail it.
* **(b) a font Google substituted because it does not have the face — true, but that is check 60's failure,
  not 53's.** Google Docs has no DejaVu; the 29 Nov arms exported `Verdana`/`Calibri`/`ArialMT` and the
  widest body line came out at 475.60 pt against 543.74. 53 never looks at the render.
* **(c) a font the engine embeds but Google ignores — not applicable.** The engine embeds nothing.
  (The measured fact that a name-matched embed is a *no-op* in Google is in `FINDINGS/60-EMBED-IS-A-NO-OP…`.)
* **(d) the check reading something that is not there — yes, this one.** The stored FAIL reads a `.docx`
  that the engine in the tree does not produce, and the record cannot be tied to the bytes it scored
  because the verdict stores no `.docx` identity.

---

## 3. Is there a change that makes 53 pass on 302 without changing what the reader sees?

**53 already passes, so no change is needed, and none should be made.** A change that "makes 53 pass"
would be a change to a check that is already green on the engine's own output — the definition of breaking
something to fix nothing.

What is worth stating plainly is the neighbouring question, because it is what the 41/42 record is really
about: **302 is not clean, and 53 is the constraint that prevents it from being clean.**

* `60_text_column_right_edge` fails in Google because Google substitutes a face ~14 % narrower:
  543.74 pt source vs **475.60 pt** in the export (`FINDINGS/60_text_column_right_edge-vs-53_…-01DEC-fixer.md`),
  against `RIGHT_UNDERRUN = 8.0` (`verify_google.py:2714`).
* To move that edge, the `.docx` must name a face Google actually has, ~14 % wider than Arial. Every
  candidate that works (`Noto Serif` measured at 510.55 pt, inside the 32.68 pt slack) changes the name,
  and 53 fails the moment the name is not the source's family — `SAME_FACE` (`verify_google.py:4566-4643`)
  is a closed list of eight renames, and `dejavuserif` is not in it.
* Embedding the PDF's own subsets does not help: measured, three arms, one upload each, **identical to
  0.1 pt in Google** (`FINDINGS/60-EMBED-IS-A-NO-OP-IN-GOOGLE-29NOV-fixer.md`).

So: **there is no change that makes both 53 and 60 pass while keeping the face the source drew.** Passing
53 is free today and costs 60; passing 60 costs the face. The one escape route that would keep the glyphs
identical in Google is to write the name Google already substitutes *to* (`Arial`), which would leave
Google's render byte-for-byte unchanged — but that requires admitting `dejavusans → arial` /
`dejavuserif → arial` into `SAME_FACE` (an instrument change, and it would make Word/LibreOffice readers
lose DejaVu), and the premise that Google's substitution *is* Arial-metric is **not** established by any
measurement in the repo — the exports name `Verdana`/`Calibri`/`ArialMT` across arms. That is a
Google-measurement question, not an engine one.

**Net effect on 302 either way: 41/42.** The document is not made cleaner by any of this; the failing
check merely moves.

---

## 4. The fix, as a diff

**Required engine change: none. The diff is empty.**

```diff
# no changes to app/src/main/java/com/kavopdf/app/engine/
# 53_embedded_faces on 302_radiology_report: PASS (2 source families, 2 kept, ratio 1.000 / 1.000)
```

Documents touched: **302 only, and only its record** — a re-collect from a clean rebuild
(`corpus-convert.py --force` for `302_radiology_report`, then `gverify.py --collect 302_radiology_report`)
rewrites `benchmarks/gverify/302_radiology_report.json` from `failed: [53_embedded_faces]` to
`failed: [60_text_column_right_edge]`. No other document's bytes or score move; 302 is the only corpus
document that draws a DejaVu face.

### Appendix — the instrument change I would actually make (not an engine change, not required for 53)

The misattribution in §2.5 is a hole that will cost the next run the same hours. It is closed by making a
verdict carry the identity of the `.docx` it scored. `verify_google.py`, `main()`, before the json dump:

```diff
--- a/tools/p2w-bench/verify_google.py
+++ b/tools/p2w-bench/verify_google.py
@@ -6733,6 +6733,20 @@ def main(argv):
             res["document"] = os.path.splitext(os.path.basename(src))[0]
             res["source_file"] = src
             res["render_file"] = gd
+            # WHICH .DOCX THIS VERDICT IS ABOUT. `engine` above is the fingerprint of the
+            # TREE at scoring time (regress.engine_fingerprint, computed live), not of the
+            # bytes in `out/`, so a hand-modified .docx - the shape every 60 experiment on
+            # 302 uses - scores under the current engine's name and cannot be told apart
+            # from the engine's own output afterwards. Measured 1 Dec: 302_radiology_report
+            # carries 41/42 failing 53_embedded_faces, while the engine in the tree writes
+            # DejaVuSans 628 / DejaVuSerif 567 against a source of 628 / 567, i.e. 53 passes.
+            # Content hash, not raw bytes: the zip wall clock is not reproducible.
+            if docx_path:
+                try:
+                    import hashlib, zipfile
+                    _z = zipfile.ZipFile(docx_path)
+                    _m = hashlib.sha256()
+                    for _n in sorted(_z.namelist()):
+                        _m.update(_n.encode())
+                        _m.update(_z.read(_n))
+                    res["docx_content_sha256"] = _m.hexdigest()
+                except Exception:
+                    res["docx_content_sha256"] = None
             json.dump(res, f, indent=2)
```

Documents it touches: **all 214 on the next collect (one new json field each), zero check verdicts moved.**
`gverify.collect()` would then be able to refuse a re-score whose `docx_content_sha256` does not match the
current build, which is the guard `_stamp_vs_tree()` was written to be and cannot be.

*(Optional, and a rendered-face change — the opposite of what was asked: admitting `dejavuserif → notoserif`
to `SAME_FACE` plus a `BASE14.put("dejavuserif", "Noto Serif")` entry would make 302 score 42/42, and was
measured doing so on 1 Dec. It touches the five sole-`60` documents — `302_radiology_report`,
`313_power_of_attorney`, `316_contract_with_schedules`, `321_auditors_report`, `370_offer_letter` — plus the
43 others carrying `60`, and it changes what a reader with DejaVu installed sees. Listed for completeness;
not a fix for 53, which already passes.)*

---

## Verdict

**FIXABLE — zero engine bytes: `53_embedded_faces` already passes on `302_radiology_report` at engine
`2d7332b40254490c` (source `dejavusans` 628 / `dejavuserif` 567 against `.docx` 628 / 567, ratios 1.000);
the stored `41/42` failing `53` is a verdict about a renamed `.docx` that the engine does not produce, and
the engine change required is none.**

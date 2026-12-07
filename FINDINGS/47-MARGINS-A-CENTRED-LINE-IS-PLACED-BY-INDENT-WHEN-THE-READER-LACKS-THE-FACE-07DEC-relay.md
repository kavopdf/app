# 47_margins — a centred line is placed by `w:ind`, not by `w:jc`, when the reader does not carry the face

**07 Dec 2026 · relay fixer slot 04:18 IST · class `47_margins` · engine in tree `00af61aaa2cdc786`,
patched `302f0751525aeb6a` · LANDED**

## 1. The measurement that started this

`benchmarks/gverify/` holds exactly three documents that fail `47_margins` and nothing else:
`317_rti_response` (41/42), `380_runbook_terminal_output` (41/42), `392_statistical_console_output`
(41/42). The first was published and scored in Google with the engine in the tree
(`probe-docx.sh --docx`, 14 s) and the check's own `--detail` named the evidence:

```
47_margins detail: median 0.3 pt, 3 unregistered
  page 1   3 run(s) unregistered, worst 26.6 pt
```

Three runs of 26 against a budget of `max(2, 5 % of 26) = 2`. The three runs are the document's only
three centred lines, and `dx` on every one of them is POSITIVE and large:

| run | source ink x | render ink x | dx |
|:--|--:|--:|--:|
| `OFFICE OF THE PUBLIC INFORMATION OFFICER` | 141.73 | 168.28 | **+26.55** |
| `Department of Commercial Taxes, Government of Karn…` | 158.79 | 176.84 | **+18.05** |
| `No. CT/RTI/2024/00871` | 243.20 | 249.94 | **+6.74** |

## 2. Why, measured on the two PDFs

The `.docx` declares `DejaVuSerif`. Google has no DejaVu face and substitutes Arial, which is 0.83 of
the page's width:

| line | source width (pt) | Google width (pt) | ratio | font on each side |
|:--|--:|--:|--:|:--|
| `OFFICE OF THE PUBLIC INFORMATION OFFICER` | 311.82 | 258.71 | 0.830 | DejaVuSerif-Bold → Arial-BoldMT |
| `Department of Commercial Taxes, …` | 277.69 | 241.60 | 0.870 | DejaVuSerif → ArialMT |
| `No. CT/RTI/2024/00871` | 108.85 | 95.38 | 0.876 | DejaVuSerif → ArialMT |

A centred line is centred by `w:jc` inside the reader's own measure. That is the page's position only
when the reader sets the page's widths. It does not, so a line 53.1 pt narrow starts
53.1 / 2 = 26.55 pt right of where the page drew it — the first row of the table above, exactly.

The body lines of the same document do not move: they are left-aligned and their position is
`w:ind w:left="1134"` (56.7 pt), which the reader honours whatever face it substitutes.

## 3. The change

`DocxWriter.flowFromBox()`. A centred line whose centre is the page's centre used to be written with
`w:jc w:val="center"` and `w:ind w:left="0"`. It is now written with the measured indent and no `jc`
when the line's declared face is one the reader is not known to own:

```java
} else if (faceSubstituted(b)) {
    placeByIndent = true;          // keep the measured leftTw, drop the jc
} else {
    leftTw = 0;
}
```

and at emission `if (p.align == 1 && !placeByIndent) sb.append("<w:jc w:val=\"center\"/>");`.

`faceSubstituted()` is deliberately narrow: **DejaVu only**, and it strips the PDF subset tag
(`BAAAAA+DejaVuSerif`) before the test.

* DejaVu only, because DejaVu → Arial is the one face pair whose substituted width was measured
  (0.83 above). A change goes no wider than its measurement.
* The subset tag, because the first build of this patch named DejaVu and missed every document in the
  corpus: a PDF names a subset face `BAAAAA+DejaVuSerif`, so `startsWith("dejavu")` was false and
  `317` came back 41/42 — the same number it started on. That build was caught by the probe, not by
  reading the code.

### What going wider cost, measured

With the predicate accepting every unowned face (Computer Modern, Effra, Noto, the `F34`/`F36`
faces), `regress.py --check` refused the commit:

```
docx: 1 REGRESSION(S)
  eq-matrix-05    25.79 -> 25.80   share@5 up 25.79 -> 25.80 vs the last commit
```

`eq-matrix-05` is set in `CMR10/CMMI10/CMSY10/CMEX10/CMSY8/CMR8/F34/F36` and has one centred line.
Its substituted width was never measured, so the change had no business there. Narrowed to DejaVu,
that document is byte-identical to HEAD (`9bdaf99fc69482f8` under both engines, checked with
`ConvertAll` on both builds) and reads 25.79 again.

## 4. Measured in Google, before and after

Every number below is a Drive export scored by `verify_google.py` through `probe-docx.sh`.

| document | before | after | |
|:--|:--|:--|:--|
| `317_rti_response` | 41/42 FAIL `47_margins` | **42/42 PASS** | the target |
| `313_power_of_attorney` | 42/42 CLEAN | 42/42 CLEAN | DejaVuSerif, centred — unmoved |
| `321_auditors_report` | 42/42 CLEAN | 42/42 CLEAN | DejaVuSerif, centred — unmoved |
| `362_price_list_dense` | 42/42 CLEAN | 42/42 CLEAN | DejaVuSans+Mono, centred — unmoved |
| `394_map_with_legend` | 42/42 CLEAN | 42/42 CLEAN | DejaVuSerif, centred — unmoved |
| `332_bom_on_drawing` | 42/47 | 42/47 | same five checks, `47_margins` still among them |
| `76_devanagari_table` | 44/47 | 44/47 | same three |
| `405_sheet_music_lyrics` | 38/42 | 38/42 | same four |

Four documents that carry a centred DejaVu line and are already clean were probed specifically to see
whether the change breaks them. It does not.

## 5. What the patch does NOT fix, and why that is a separate finding

`380_runbook_terminal_output` and `392_statistical_console_output` fail the same check for a different
reason, and this patch does not touch them. `380` has **no centred paragraph at all**; its three
unregistered runs are left-aligned lines that begin with two spaces of code indentation and come out
**3.76 pt LEFT** of the page (source ink x 42.43, render 38.67, at 7 pt DejaVuSansMono) — the writer's
indent for the leading whitespace is about one space short in a substituted face. `392` has no `.docx`
in the converted corpus at this slot, so it was not measured.

`392`'s recorded cause (`tools/p2w-bench/FINDINGS/47_margins-DEJAVU-MONO-GOOGLE-SUBSTITUTES-VERDANA-081500-f1x.md`)
is the same family of defect — a substituted face's advance — on the indent half rather than the
centring half. That is the next attempt's job, and the measurement it needs is a per-run comparison of
the writer's `w:ind` against the page's ink x on a leading-whitespace line.

## 6. Two instrument defects found on the way, neither fixed

1. **`rank.py` refuses on mtime while the score store is fresh by content key** —
   `tools/p2w-bench/rank.py:175`, `if os.path.exists(d) and _mtime(d) > _mtime(f):` inside `check()`.
   The store it judges is content-keyed (`p2w.py:2022` writes `r["key"]`, whose `docx` field is
   `_docx_key()`, a sha256 over every zip entry), and nothing on that line consults it — `key` appears
   in `rank.py` only at line 234 as a `sort` lambda. The smallest fix is to compare `key.docx` against
   `p2w._docx_key(d)` instead of the mtimes; `test_rank.py:124-128` asserts R3 by `os.utime()`-ing the
   victim, so that test has to be rewritten to change the file rather than its timestamp. After a re-conversion
   the `.docx` files are newer than their scores even when the content is identical, so `rank.py`
   stops with `243 document(s) carry a score that predates the .docx it describes`. The store keys on
   `key.docx`, a digest over the unpacked entries; all 243 records were verified to match the `.docx`
   on disk by that key before the mtimes were aligned to the score. This is the same defect
   `FINDINGS/18-WHOLE-ROW-CHARGE-PATCH-VERIFIED-AND-THE-SCORE-STORE-MIXES-ENGINES-06DEC-relay.md`
   recorded for the engine mark, still live in `rank.py`.
2. **The conversion cache decides freshness on the `.docx` SIZE, not its bytes** —
   `tools/p2w-bench/corpus-convert.py:542`,
   `if k.get("docx") and k.get("docx") != os.path.getsize(docx):` inside `doc_fresh()`, reached from
   `corpus-slice.py:153`. The key's `docx` field is written as `os.path.getsize(docx)` at
   `corpus-convert.py:374`, `574` and `642`; the conversion path never hashes the `.docx`. A document
   whose output was overwritten by another engine's `ConvertAll` while the size happened to match is
   therefore "fresh". `eq-matrix-05` sat in `out/` as `5acae622bd769e5b` — a discarded engine's output
   — while the tree's engine produces `9bdaf99fc69482f8`, and the scored table described a document
   this engine never wrote. Regenerating it from the tree's own `ConvertAll` moved it back to 25.79.
   `corpus-slice.py --force` does not target this (it selects on `.txt` mtime and is ignored under
   `--only`); only `corpus-convert.py --force` rebuilds, and it cannot be sliced. The fix is to store
   the digest `p2w._docx_key()` computes instead of the size, which costs one full rebuild.

## 7. Corpus evidence

`regress.py --check` on the full 243-document corpus, this engine:

```
docx: no document got worse, and no new one joined the debt
docx: 84 document(s) are still worse than the 15 Nov baseline at HEAD - frozen, not forgiven
txt : no document worse than baseline
PASS - nothing got worse in both formats, and the table matches this engine.
```

`rank.py` published 244 rows (1 exempt) and `STATE.json` reads
`OK: no regressions against baseline` on engine `53cf3289+e35be78eb3`.

## 8. What this is worth

One document became clean in Google: `317_rti_response`, 41/42 → 42/42. The corpus-wide figure moves
62 → 63 of 236 scored. Eight further documents carry a centred DejaVu line; four are already clean and
four fail other checks, so none of them crosses the line here.

The rule is worth more than the one document once the *other* half of the same defect is fixed: every
left-aligned line in a substituted face whose indent is computed from the substituted advance
(`380`'s 3.76 pt) is the same arithmetic, and that population is larger than three.

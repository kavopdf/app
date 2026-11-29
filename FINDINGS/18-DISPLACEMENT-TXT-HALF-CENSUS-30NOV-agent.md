# The .txt half of `18_displacement`: 111 documents fail the class, **2** of them fail the .txt, and neither .txt defect is a displacement

**30 Nov 2026, agent slot · repo `kavopdf/app` @ `1df167e9` · engine built in this slot:
`f4ce54f257d15f1c` (docx) / `94a1bbbf417eb7d0` (txt)** — the same two fingerprints the committed
store is stamped with, so every number below is on the engine the store describes.

Read/measure only. Nothing under `app/` touched, no measurement instrument edited, nothing
committed, nothing pushed, nothing deleted. The only writes are this file, the conversion outputs
under `/scratch/work/p2w/`, and the two bookkeeping files `round.py --heartbeat` and `report.py`
rewrite on their own (`REPORT.md`, `LAST-MESSAGE.md` were restored to HEAD afterwards — see §8).

---

## 0. The pod was not prepared — what that cost, and why the numbers are still comparable

The brief says the pod is prepared (JDK at `/scratch/work/.p2w-jdk/jdk`, corpus at
`/scratch/work/p2w/corpus`, engine compiled at `tools/engine-verify/out/`). **It was not.** At the
start of this slot `/scratch/work` was empty — no clone, no JDK, no corpus, no build:

```
$ ls /scratch/work            -> (empty)
$ ls /scratch/work/.p2w-jdk   -> No such file or directory
$ ls /scratch/work/p2w/corpus -> No such file or directory
$ ls tools/engine-verify/out  -> No such file or directory
```

So the three prep steps were run individually — **not** `install-gate.sh` and **not**
`pod-prep.sh`, both of which the brief forbids and neither of which was run:

```
$ git clone --depth 1 https://github.com/kavopdf/app.git CS      # the named repo, into the named path
$ bash tools/p2w-bench/jdk-fetch.sh      -> java at /scratch/work/.p2w-jdk/jdk/bin/java
$ bash tools/p2w-bench/corpus-fetch.sh   -> corpus: 214 PDFs, 213 scored in RANKING.csv, 0 missing
$ bash tools/p2w-bench/build-engine.sh   -> engine built - ConvertAll ready (34s)
```

The build was checked against the store before anything was measured:

```
$ python3 -c "import regress; print(regress.engine_fingerprint('docx'), regress.engine_fingerprint('txt'))"
f4ce54f257d15f1c 94a1bbbf417eb7d0
```

`benchmarks/gverify/` is stamped `f4ce54f257d15f1c` on 206 of its 214 rows and
`tools/p2w-bench/txt/ENGINE-STAMP.json` reads `{"txt": "94a1bbbf417eb7d0", "docx": "f4ce54f257d15f1c"}`.
Same engine, so the "before" store and this slot's "measured here" agree by construction and by
measurement — §3 shows them agreeing to the digit.

---

## 1. How many documents fail `18_displacement` — **111**

Not 8, and not 7. The "8 residual" in
`FINDINGS/18-DISPLACEMENT-RESIDUAL-8-REMEASURED-AND-GATE-WHOLE-29NOV-2345.md` is a hand-picked
subset of eight that an earlier run carried forward; the class itself is far larger, and the number
was never re-derived from the store in that file. Deriving it now:

```
$ python3 tools/p2w-bench/gverify.py --report
  214 verified | 48 pass every check offered | 158 fail at least one | 8 refused (page count)
  failures by check - fix the class, not the document:
    18_displacement                111 docs
```

and the same query run row by row over `benchmarks/gverify/*.json`:

```
total records: 214
engines: {'f4ce54f257d15f1c': 206, 'a05b20eb05fe0fc8': 7, 'a4d8fca469bba636': 1}
status:  {'ok': 206, 'page_count_refused': 8}
fail 18_displacement: 111
solo 18 (fails nothing else): 26
```

`classpick.py --leverage` prints the same 26 for the solo shape and prices the check at **53.2 clean
documents**, the largest prize in the table:

```
$ python3 tools/p2w-bench/classpick.py --leverage
  18_displacement                53.2
  the shapes - a set of checks one document fails, most common first:
     26  18_displacement
     12  18_displacement, 59_shape_anchor
      8  18_displacement, 60_text_column_right_edge
```

**The 111 is out of the 206 rows that could be compared.** Eight rows are `page_count_refused` — a
document that drew the wrong number of pages cannot be compared line by line, so `18_displacement`
is **not measured** on those eight, here or in the store.

The 26 solo documents, by name (the population `18_displacement` alone is holding back):

```
16_right_aligned_amounts_txtpos   22_invoice_four_columns_txtpos  30_mixed_font_sizes_one_baseline_txtpos
303_discharge_summary             306_clinical_protocol_synopsis    320_balance_sheet_statutory
325_demat_holdings_statement      341_shipping_manifest             342_packing_list
351_omr_answer_sheet              362_price_list_dense               403_crossword_puzzle
70_magazine_drop_cap_photo_caption 71_invoice_space_aligned_no_rules 72_bank_statement_no_rules_right_amounts
73_marksheet_subject_marks_grade  79_inr_indian_digit_grouping_table eway-bill
gst-invoice-3line-items           landscape-page-inside-portrait-document
marksheet-subject-left-marks-right marksheet-university-consolidated price-list-2col-dense-right-aligned
table-inside-two-column-page      table-with-no-header-row           two-tables-stacked-with-no-gap
```

---

## 2. What the .txt side actually shows — 109 clean, **2** failing

The comparison the repo provides for the .txt half is `verify_txt.py <source.pdf> <output.txt>`
(`TOOLBOX.md` § "verify_txt.py — does the .txt describe the same document as the source PDF?"), and
`verify_txt.py --list-checks` is the denominator — 12 live checks, `t05_completeness` retired,
`t04_structure` demoted:

```
$ python3 tools/p2w-bench/verify_txt.py --list-checks
t01_word_accuracy        the source's words survive, 99 % of them
t02_position             a line's x survives as its leading spaces
t03_symbols              every character the page DRAWS survives, read from the glyphs
t04_structure            line count against drawn-line count (demoted, not primary)
t06_encoding             the bytes decode as the UTF-8 the writer declares
t07_symbol_counts        each symbol arrives as many times as the page drew it
t08_line_order           lines arrive in the order the page drew them
t09_page_furniture       one copy of each running head per page it belongs to
t10_page_completeness    every page of the source contributes a line
t11_page_breaks          N pages carry N-1 U+000C separators
t12_word_invention       the .txt carries no character the source never drew
t13_amount_columns       amount columns stay right-aligned
```

All 111 documents were converted in this slot — both outputs come from one `PdfToWord.Result`, so the
`.txt` cannot describe a different document from the `.docx` — and then verified:

```
$ java -cp "out:libs/aar/classes.jar:libs/aar/assets:libs/bcprov.jar:libs/bcpkix.jar:libs/bcutil.jar" \
       ConvertAll /scratch/work/p2w/corpus-18d /scratch/work/p2w/out18d
done: 111 files, 0 failed

$ for each: python3 tools/p2w-bench/verify_txt.py <corpus>/<doc>.pdf <out18d>/<doc>.txt --json ...
ran 111 in 78.7 s
FAILING: 2
600_reviewed_invoice_with_annotations | 8/12 applicable, 7 passed, 4 abstained  FAIL
     t12_word_invention         source=785        txt=83
601_fillable_admission_form          | 7/12 applicable, 6 passed, 5 abstained  FAIL
     t01_word_accuracy          source=100        txt=97.6
```

Per-check tally over the 111 — this is the table that answers the question:

| check | applicable | failed | abstained |
|---|---:|---:|---:|
| `t01_word_accuracy` | 111 | **1** | 0 |
| `t02_position` | 111 | **0** | 0 |
| `t03_symbols` | 68 | 0 | 43 |
| `t04_structure` | 111 | 0 | 0 |
| `t06_encoding` | 111 | 0 | 0 |
| `t07_symbol_counts` | 68 | 0 | 43 |
| `t08_line_order` | 111 | 0 | 0 |
| `t09_page_furniture` | 8 | 0 | 103 |
| `t10_page_completeness` | 111 | 0 | 0 |
| `t11_page_breaks` | 18 | 0 | 93 |
| `t12_word_invention` | 110 | **1** | 1 |
| `t13_amount_columns` | 48 | 0 | 63 |

`t02_position` is the only check in the .txt universe that asks a *placement* question, and it is the
nearest thing the .txt has to `18_displacement`. **It passes on 111 of 111.** So do `t04`, `t06`,
`t08`, `t10`, and `t11` where it applies (18 of the 111 are multi-page; all 18 carry the right
number of separators). The `.txt` does not reproduce the displacement construct on any document that
fails it.

---

## 3. The two documents whose .txt also fails — the exact defect, with the proof

### 3.1 `600_reviewed_invoice_with_annotations` — the annotation's `/Contents` is emitted as text, twice

`verify_txt.py` says `t12_word_invention source=785 txt=83`: 83 non-space characters in the `.txt`
that the page never drew, and — measured — **0** characters missing. The `.txt` is a strict
superset of the page, and the surplus is exactly the three text-bearing PDF annotations:

```
$ python3 -c "... Counter diff over _src_text(pdf) and the .txt ..."
===== 600_reviewed_invoice_with_annotations src 785 txt 4141
 INVENTED: 83 {R:1,a:5,t:6,e:6,f:3,o:5,r:4,H:1,S:1,N:1,8:1,5:2,3:2,6:1,c:2,n:5,i:6,m:2,d:3,
              w:1,h:2,P:2,O:2,'.':3,C:1,k:1,g:1,s:2,4:2,7:1,1:1,Q:1,u:1,y:1,l:1,2:2,0:1}
 MISSING : 0 {}
```

The first three lines of the `.txt` are the annotations, hoisted above the page body:

```
  0|Rate for HSN 8536 confirmed with PO.
  1|Checked against PO 4471. Quantity on line 3 raised from 20 to 25.
  2|Approved
  3|          TAX INVOICE
  ...
 72|          Checked against PO 4471. Quantity on line 3 raised from 20 to 25.
 74|                                                                                APPROVED
```

The source PDF carries six annotations, three of which have a `/Contents`:

```
$ python3 -c "pymupdf: page.annots()"
 page 1: annots=6 widgets=0
   annot (8,  'Highlight') ''
   annot (9,  'Underline') ''
   annot (11, 'StrikeOut') ''
   annot (0,  'Text')      'Rate for HSN 8536 confirmed with PO.'
   annot (2,  'FreeText')  'Checked against PO 4471. Quantity on line 3 raised from 20 to 25.'
   annot (13, 'Stamp')     'Approved'
```

and the arithmetic closes to the character:

| .txt line | non-space chars | in the page's drawn text? | surplus |
|---|---:|---|---:|
| 0 `Rate for HSN 8536 confirmed with PO.` | 30 | **no** — annotation only | **30** |
| 1 `Checked against PO 4471. … to 25.` | 53 | yes, once — the `.txt` carries it **twice** | **53** |
| 2 `Approved` | 8 | yes, once — the `.txt` carries it once | 0 |
| | | | **83** |

**The defect, stated exactly:** `TxtWriter` emits the `/Contents` of every text-bearing annotation at
the head of the document, so `Rate for HSN 8536 confirmed with PO.` (30 characters) is invented
outright and `Checked against PO 4471. Quantity on line 3 raised from 20 to 25.` (53 characters)
appears twice — once from the annotation, once from the FreeText box that is also drawn on the page.
The Stamp's `Approved` happens to match a copy the page already draws, so it adds nothing.
`t01` passes (100/100) and `t02` passes (53 source lines → 100 % within 2 chars), which is why the
single failing check is `t12`.

**This is not `18_displacement`.** Nothing here is displaced; it is extra text, at the wrong end of
the document, and it is a writer fault with a named site (`TxtWriter`, annotation handling) — the
`.docx` for this document fails seven checks (`05_chars_extra`, `18_displacement`,
`28_clipped_at_edge`, `32_stroke_lines`, `45_char_accuracy`, `47_margins`, `62_table_columns`,
37/44) and the `.txt` fails one, and they are different faults.

### 3.2 `601_fillable_admission_form` — two ZapfDingbats ticks from checkbox appearance streams are dropped

`verify_txt.py` says `t01_word_accuracy source=100 txt=97.6`. Measured at the word level:

```
$ python3 -c "... _words(_src_text) vs _words(.txt) ..."
src words 82 txt words 80
LOST words: {'3': 2}
EXTRA words: {}
601 words src 82 txt 80 -> 97.6%
```

Two words of 82, both the token `3`, missing and nothing extra — `80/82 = 97.56 %`, which is the
97.6 the check prints. The two `3`s are not digits. They are ZapfDingbats `0x33`, which is the check
mark `U+2713`, drawn inside the appearance streams of the two *checked* checkboxes:

```
$ python3 -c "pymupdf: spans containing '3', and the widget rects"
SPAN '3' font= ZapfDingbats size= 9.0 bbox= [48.9, 326.5, 55.7, 335.5]
SPAN '3' font= ZapfDingbats size= 9.0 bbox= [48.9, 346.5, 55.7, 355.5]
widget enclosed_1 value Yes rect [48.0, 327.0, 57.0, 336.0]
widget enclosed_2 value Yes rect [48.0, 347.0, 57.0, 356.0]
widget enclosed_3 value Off rect [48.0, 367.0, 57.0, 376.0]
widget enclosed_4 value Off rect [48.0, 387.0, 57.0, 396.0]
```

Each span's bbox sits inside its checkbox's rect to a tenth of a point, and the two `Off` boxes
contribute no glyph — so the source's two ticks are exactly the two words the `.txt` loses. The
`.txt` line list confirms the ticks are simply absent (the `Documents enclosed` block lists the four
item names with no marks against the first two):

```
 31|            Class X marksheet
 33|            Class XII marksheet
 35|            Transfer certificate
 37|            Caste certificate (if applicable)
```

**The defect, stated exactly:** a checkbox's tick lives in the widget's `/AP` appearance stream, not
in the page content stream, and `TxtWriter` does not carry widget-appearance text — so a form whose
only "filled" content is a tick loses that tick. Two characters, both `U+2713`, `t01` fails at
97.6 % against a 99 % floor, everything else in the `.txt` passes (`t02` 95 % within 2 chars,
`t04` 23→21 lines, `t08` 20/20, `t10` 1/1).

**This is not `18_displacement` either.** Nothing is displaced; two glyphs are missing from the end
of the reading order. It is a writer fault at a different site (widget `/AP`, not page content).

---

## 4. The other three .txt failures in the corpus — for contrast, they are not in the class

Only 5 documents in the whole corpus fail the .txt at HEAD. Three of them **do not fail
`18_displacement` at all**, which is the cleanest evidence that the .txt debt and the displacement
debt are separate populations. All three were converted and verified in this slot:

```
$ python3 tools/p2w-bench/verify_txt.py ... (each)
041122-Account_Opening_Form.txt          10/12 applicable, 7 passed, 2 abstained  FAIL
    t06_encoding               source=47477      txt=127
    t09_page_furniture         source=29         txt=125
    t12_word_invention         source=48845      txt=14
Account_Opening_Form_Fillable_filled.txt 10/12 applicable, 7 passed, 2 abstained  FAIL
    t06_encoding               source=47562      txt=127
    t09_page_furniture         source=29         txt=125
    t12_word_invention         source=48944      txt=14
Prakashan_Print_Fidelity_Handbook.txt    11/12 applicable, 7 passed, 1 abstained  FAIL
    t01_word_accuracy          source=100        txt=98.5
    t03_symbols                source=421        txt=390
    t07_symbol_counts          source=1171       txt=1120
    t12_word_invention         source=23240      txt=88
```

These reproduce `tools/p2w-bench/txt/RANKING-TXT.csv` (214 rows, 5 failing) and
`txt/STATE-TXT.json` (`scored 214, clean 209, failing 5`) **exactly** — same five documents, same
failing check ids. Two independent instruments, one answer.

So the whole .txt half of the corpus is **8 failing check-instances over 5 documents**, and they are
at least four distinct writer faults: annotation text (600), widget appearance glyphs (601), an
encoding/declaration fault on a real-world form and its filled twin (the `t06 47477 / 127` pair —
the `.txt` carries 127 bytes that do not strictly decode as UTF-8 while the page drew 47 477
characters), running-head duplication on the same two (`t09 29 / 125` — 125 copies of 29 running
heads), and symbol coverage on a 10-page handbook (`t03` 421 drawn / 390 delivered).

---

## 5. Three .txt defects named in the brief are **closed at HEAD** — measured, not assumed

The brief points at `TXT-SPLITS-A-LETTER-SPACED-LINE-INTO-ONE-LINE-PER-GLYPH-28NOV-relay.md` and
`TXT-READER-DROPS-THE-PAGE-SEPARATOR-27NOV-fixer.md`. Neither is live on this engine:

| candidate defect | measurement | verdict |
|---|---|---|
| letter-spaced line split one line per glyph | `39_small_caps_letter_spacing` → `9/12 applicable, 9 passed, 3 abstained  PASS`; `t04_structure` fails **0 of 111** | **closed** |
| reader drops the page separator | the writer now emits `\f`: **18 of 111** `.txt` files carry `U+000C`, and those are exactly the 18 multi-page documents; `t11_page_breaks` fails **0 of 18** applicable | **closed** |
| `305_vaccination_certificate` `t08_line_order` (listed OPEN in `txt/DEFECT-CLASSES-TXT.md`) | `7/12 applicable, 7 passed, 5 abstained  PASS` | **closed; that .md is stale** |

`txt/DEFECT-CLASSES-TXT.md` also still reads "214 of 214 — 208 clean, 6 failing" and lists
`305_vaccination_certificate`. The live `RANKING-TXT.csv` and this slot's measurement both say
**209 clean, 5 failing**. The `.md` is a stale projection of the `.csv`, and the `.csv` is right.

---

## 6. Verdict

**The `.txt` half of `18_displacement` is not one construct, and it is not the displacement
construct at all. It is several separate `TxtWriter` defects, and for this class it is almost
entirely already fixed.**

The numbers that carry the verdict:

1. **111 documents fail `18_displacement`; 109 of them have a completely clean `.txt`.** Every check
   in the .txt universe passes on those 109, including `t02_position` — the one placement check — and
   `t04`, `t08`, `t10`, and `t11` where applicable. A `.txt` has no vertical geometry to displace:
   it is a sequence of lines. The construct that fails `18_displacement` (a row's height declared on
   a different rung than the renderer lays it, per `18-DISPLACEMENT-RULED-PERROW-BORDER-29NOV.md`)
   has no `.txt` expression, and the instrument agrees: 0 of 111 fail the placement check.
2. **2 documents fail both, and the two faults are unrelated to each other and to the construct.**
   `600` invents 83 characters by emitting annotation `/Contents`; `601` loses 2 characters because a
   checkbox tick lives in a widget `/AP` stream the writer does not read. Different sites, different
   directions (surplus vs missing), different checks (`t12` vs `t01`).
3. **Fixing the .txt half moves zero documents.** Both documents that fail both still fail
   `18_displacement` in the `.docx` — `600` fails 7 checks, `601` fails 5 — so clearing their `.txt`
   verdicts would take the corpus from 5 `.txt` failures to 3 and change **no document's** clean
   status. The .txt half is not where the class's debt lives.

**Is the .txt half fixable in this slot?** It is not *broken* for this class in any way that pays.
The two repairs it does need are small and localisable — one annotation-emission site and one
widget-appearance site in `TxtWriter` — but they are two separate writer defects, they serve
documents blocked by four other checks, and landing either would still need the same corpus-wide
measurement the `.docx` side needs. **Recommendation: do not spend a slot on the .txt half for
`18_displacement`.** The class's 53.2 clean documents are on the `.docx` side, and the two Google-
proven patches already in the tree (`FINDINGS/18-DISPLACEMENT-RULED-PERROW-BORDER-29NOV.patch`,
2 CLEAN predicted and Google-measured on `303` and `342`) are where the prize is.

---

## 7. What was not measured

- **The 8 `page_count_refused` rows.** `18_displacement` is not measured on them, here or in the
  store; they are excluded from the 111 and from the 111-document `.txt` census.
- **The `.docx` half was not re-measured.** It is read from `benchmarks/gverify/*.json`
  (engine `f4ce54f257d15f1c`, 206 rows), not re-rendered in Google this slot. The `.txt` half **was**
  re-measured from source, and it reproduced the store to the digit.
- **`report.py`'s `.docx` headline was not audited** beyond the class counts; only the numbers this
  finding uses were checked against their second source.
- **No fix was attempted and no patch was applied.** Read/measure only.
- The "8 residual" set in the 29 Nov file: the query that produced exactly those eight was not
  found in the repo, and it was not needed — the store-wide count is 111. Of the eight, the seven
  that file calls genuine are a subset of the 111; `31_times_body_arial_headings` is clean in the
  store, as that file already corrected.

## 8. Files this slot wrote, and the two it restored

- New: this file, `FINDINGS/18-DISPLACEMENT-TXT-HALF-CENSUS-30NOV-agent.md` (and a copy in
  `/scratch/output/`).
- Working outputs under `/scratch/work/p2w/`: `corpus-18d/`, `out18d/` (111 `.docx` + `.txt`),
  `corpus-txtother/`, `out-txtother/`, `corpus-ctl/`, `out-ctl/`, `/scratch/work/txtjson/`
  (per-document `verify_txt` JSON).
- `round.py --heartbeat` rewrote `ROUND.json`, `RUN.json`, `TIMELINE.jsonl`, `RUN-LOG.md`,
  `TRACE.md`; `report.py` rewrote `REPORT.md` and `LAST-MESSAGE.md`. The brief says not to touch the
  last two, so both were returned to HEAD with `git checkout --` immediately after. Nothing was
  committed or pushed; `app/` is untouched.

### Reproduce

```
bash tools/p2w-bench/jdk-fetch.sh && bash tools/p2w-bench/corpus-fetch.sh && bash tools/p2w-bench/build-engine.sh
python3 tools/p2w-bench/gverify.py --report                       # 18_displacement 111 docs
python3 tools/p2w-bench/classpick.py --leverage                   # 26 solo, worth 53.2
# stage the 111 from benchmarks/gverify/*.json, then:
java -cp "out:libs/aar/classes.jar:libs/aar/assets:libs/bcprov.jar:libs/bcpkix.jar:libs/bcutil.jar" \
     ConvertAll /scratch/work/p2w/corpus-18d /scratch/work/p2w/out18d
python3 tools/p2w-bench/verify_txt.py <pdf> <txt> --json <out>   # per document; 2 of 111 FAIL
```

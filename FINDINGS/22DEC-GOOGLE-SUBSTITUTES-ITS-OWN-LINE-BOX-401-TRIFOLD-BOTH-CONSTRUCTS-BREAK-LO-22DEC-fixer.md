# THE ACCUMULATING DRIFT ON 401_TRIFOLD_BROCHURE IS GOOGLE SUBSTITUTING ITS OWN LINE BOX - AND BOTH CONSTRUCTS THAT FIX IT BREAK LIBREOFFICE

**22 Dec 2026, fixer slot. Stage B, row 1 `open:401_trifold_brochure`.**
Engine in the tree `64b0ff96fafdab9b`, corpus 244 of 244 converted, `regress.py --check` PASS
before and after. Google refused 0, LibreOffice refused 0, `pending.py` 167 rows.

---

## 1. What the row actually is, measured, not remembered

`benchmarks/gverify/401_trifold_brochure.json` carries `docxml 793a1794...`. The `.docx` the tree
builds hashes **the same** `word/document.xml` (`793a1794...`, checked with sha256 over the zip
entry), so the verdict is true of the build in the tree even though it was measured on
`a252139c6eb989ca`. **7 of 42 checks fail:** `04_chars_missing`, `17_matched_runs`,
`18_displacement`, `23_line_pitch`, `45_char_accuracy`, `59_shape_anchor`,
`60_text_column_right_edge`.

`benchmarks/gverify-lo/401_trifold_brochure.json` is on **this** engine and reads **41 of 42**, with
only `18_displacement` failing. Google is 35 of 42. **The two renderers disagree by six checks on the
same bytes, and Google is the worse one, so Google is the number that matters.**

The source is one landscape sheet (841.89 x 595.28 pt), three panels, one 180°-rotated contact block
that the engine puts in 5 floating text boxes. `w:pgSz` 16838x11906 tw landscape, all four
`w:pgMar` zero.

## 2. LibreOffice is already exact on this document

Rendered `out/401_trifold_brochure.docx` with `soffice --headless --convert-to pdf` and matched
span baselines to the source PDF with PyMuPDF: **all 19 flow runs land at dy = 0.00 pt.** Only the 5
rotated-textbox runs are off, by 5.42 pt (four) and 7.52 pt (`CONTACT US`). That textbox offset is a
separate defect and it is not what this row is about.

## 3. The drift is one arithmetic, and it matches to a tenth of a point

The Google verdict's `out_runs` give dy for all 19 matched runs, and dy grows down the page. The
per-paragraph excess is **not** proportional to the pitch and **not** proportional to position; it is
`natural_line_height - declared_hairline`:

| paragraph | size | `w:before` | `w:line` | page pitch | Google advance | excess | verdict's measured |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Located 40 km...`, `1.8 lakh...`, `8 docks...` | 8.5 | 11.4 | 0.6 | 12.0 | 11.4 + 1.20x8.5 = 21.60 | **+9.60** | **9.60** |
| `Clear height` ... `Sprinklers` (`atLeast` 13 pt rows) | 7.5 | 10.0 | 0.5 | 13.0 | 10.0 + 1.215x7.5 = 19.11 | **+6.11** | **6.11** |

So: **LibreOffice honours `lineRule="exact"` and advances by `before + line/20`; Google does not
implement `exact`, lays its own box at the face's natural line height, and charges `w:before` on top.**
That is the same mechanism `DocxWriter.java:247` already names in prose ("Google Docs does not
implement `lineRule="exact"`"). What the file did not carry is the **magnitude**: the engine's
`HAIRLINE_EM = 0.069` compensation assumes Google's floor is `0.069 * size`, and on this document
Google charges **1.20 * size** instead - seventeen times the floor.

## 4. Attempt 1 - `-Dp2w.lineRule=auto`, already in the tree. REFUTED on LibreOffice.

| arm | LO mean abs dy | LO max | flow runs | pages |
|---|---:|---:|---|---:|
| HEAD | **1.22** | 7.52 | 19 at 0.00 | 1 |
| `lineRule=auto autoScope=single autoEm=1.15` | **2.26** | 7.52 | -0.90 to -4.30 | 1 |

Every flow run moves **up**. `MERIDIAN` -4.30, `WHY CHAKAN` -2.30, the 7.5 pt spec rows -0.90. The
auto construct cannot land: it makes LibreOffice worse on the document it was meant to fix.

## 5. Attempt 2 - a NEW construct, `-Dp2w.lineBox=natural`. REFUTED as implemented.

The identity is sound and it is why this is **not** the 18 Dec `p2w.pitchinline` arm (that one wrote
`before=0, line=the whole pitch`, which made Google advance by `natural` instead of the pitch and
displaced seven documents):

```
before' = before + line/20 - natural        line' = 20 * natural, lineRule="exact"
LO/Word: before' + line'/20 = before + line/20 = the page's pitch   (invariant for ANY natural)
Google : before' + natural  = before + line/20 = the page's pitch   (exact, no drift)
```

Measured, two builds, both with LibreOffice:

| arm | LO mean abs dy | what moved |
|---|---:|---|
| HEAD | **1.22** | - |
| B1: page-first correction only where `pageFirst` is set | 2.80 | `MERIDIAN` -4.60 (predicted -(1-0.8)x(480-13)/20 = **-4.67**) |
| B2: correction on every paragraph | 7.13 | the seven 7.5 pt rows move **+10.00** |

**The diagnosis, and it is the finding:** the engine places a **flow** paragraph's first line
absolutely at `before + LINE_BASE * box` - which is exactly what `pageFirst` corrects for - but it
places a **table-cell** paragraph's line at `before` alone. `spacing()` is not told which of the two
it is writing, so no single page-first term can serve both: B1 leaves the cell paragraphs short by
`(1-LB)(natural-line)` and B2 over-corrects them by `LB(natural-line)`. Measured B2 excess on the
7.5 pt rows is +10.00, and `(natural - line)` there is 8.5 pt, so the observed shift is consistent
with a cell line being placed at `before + box` rather than `before + LB*box`.

**What would land it:** pass the cell/flow placement to `spacing()` as one boolean and apply the
correction only on the flow side. That is a one-flag change to the engine and it is measurable with
the same three-arm harness below.

The engine edit was **reverted** to `64b0ff96fafdab9b` (`git checkout --
app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`) before any commit: a gated-off property
still moves the engine hash and would have blinded all 244 verdicts, which is the failure OWNERSHIP
4b is written about. `regress.py --check` PASS after the revert.

## 6. The harness, so the next run does not rebuild it

```bash
cd tools/engine-verify
CP="out:libs/aar/classes.jar:libs/aar/assets:libs/bcprov.jar:libs/bcpkix.jar:libs/bcutil.jar"
/scratch/work/.p2w-jdk/jdk/bin/java -cp "$CP" ConvertOne <pdf> <outdir>     # HEAD
/scratch/work/.p2w-jdk/jdk/bin/java -D<prop> -cp "$CP" ConvertOne <pdf> <outdir>
soffice --headless --convert-to pdf <outdir>/<stem>.docx --outdir <outdir>
```
Then match `pymupdf` span `origin[1]` by span text against the source PDF. This measures the
secondary renderer exactly and costs nothing. **It does not measure Google** - the primary renderer
on this row - and every number in sections 4 and 5 is therefore a LibreOffice number. The Google
side of both arms is unmeasured and is the next run's first measurement, not a claim.

## 7. Two pipeline defects found while getting here, one fixed

**Fixed in this run, `769e19d24`:**

* `pending.py` `_apply_skip()` returned a 2-tuple on its early path and a 3-tuple on its main path
  while the text path unpacks three. Reproduced by stubbing `_skipped_ids()` to the empty set:
  `ValueError: not enough values to unpack (expected 3, got 2)`. That is the state at the end of
  Stage B, so **the tool that defines the work would have crashed exactly when its answer mattered.**
* `classpick.py` refused with `26 item(s) you can close` while `pending.py` printed
  `PENDING (167)`. Verified against `snapshot.status()`: 68 frozen, **26 open, 141 deferred** (rows
  added after the 07 Dec snapshot). Neither counter was wrong; the refusal printed one number for a
  two-number fact. It now prints both.

**Found, partly fixed, and the first reading of it was wrong - corrected here.**

First reading: `ATTEMPTS.json` is keyed by class and `pending.py:1993` looks a row up as
`open:401_trifold_brochure`, a key that "cannot exist". **That was wrong.** Verified after this run's
own attempts were recorded: the file holds **87 row-id keys** (`open:364_event_ticket`,
`open:374_org_chart`, ...), so the lookup and the key space are both right.

The real defect is narrower and it is still real: `401_trifold_brochure` had **no row-id record at
all** while its **five** prior attempts sat under the **class** keys it fails (`00_page_count`,
`18_displacement`) - attempts recorded before the row-id convention and never carried across. So the
row printed `attempts: 0 of 3`, and a run that reads that re-runs an approach already refuted five
times, which is the waste OWNERSHIP 4h(2) names.

Partly fixed in this run: when no row-id record exists, `pending.py` no longer prints a `0` that is
not a measurement - it says there is no per-document record and points at the class rows. The
remaining work is carrying class-recorded attempts onto the document row, which is a data migration
and was not attempted here.

## 8. What was NOT done, plainly

No document became clean in Google this run. Two arms were built, converted and measured, and both
were refuted on the secondary renderer before the primary could be measured. The row stays open at
attempt 2 of 3.

---

## 9. Row 2, diagnosed but NOT attempted - the .txt half

`pending.py` row 2 is `txt:Prakashan_Print_Fidelity_Handbook`, 2 of 3 attempts,
`tools/p2w-bench/txt/RANKING-TXT.csv` line 162: 11 applicable, 7 passed, 4 failed -
`t01_word_accuracy t03_symbols t07_symbol_counts t12_word_invention`.

Measured by diffing the PDF text layer against the writer's `.txt` as word multisets:

    pdf tokens 4005    txt tokens 4051
    missing (pdf not txt)  70    extra (txt not pdf) 116

**Almost all of that is tokenisation, not loss.** The PDF text layer keeps a combining mark inside
the token (`నమ¬స్కారం`, `ನಮಸ್ಕಾರ`, `ਸ4ਤਿ`) where the writer splits it (`నమ` + `స్కారం`), and leader
runs of dots come out at a different length. Two things are **real character loss**, and both are
general:

1. **U+00AC (NOT SIGN) is dropped.** The PDF contains it **2** times, the `.txt` **0**. It sits inside
   Indic words in the text layer and the writer does not emit it. `NBSP` survives intact (38 of 38),
   so this is specific to `U+00AC`, not to "non-ASCII".
2. **Leader-dot runs are 2 characters short.** The eight longest runs in the PDF are 75, 72, 67, 66,
   56, 56, 52, 39 characters; in the `.txt` they are **73, 70, 65, 64, 54, 54, 50, 37** - every one
   exactly **2** short. Total dots are 783 in the PDF and 782 in the `.txt`, so the missing dots are
   not simply dropped, they are moved: the run is re-derived rather than copied.

This is a `.txt` writer defect (`TxtWriter.java`), **not** the docx engine, and it is not fixed here:
a change to it needs the `.txt` rebuild plus `tools/p2w-bench/txt-gate/regress-txt-gate.sh` over all
244, and this slot's remaining time went on the docx row and the three tool fixes. It is recorded so
the next run starts from the two numbers above instead of re-deriving them.

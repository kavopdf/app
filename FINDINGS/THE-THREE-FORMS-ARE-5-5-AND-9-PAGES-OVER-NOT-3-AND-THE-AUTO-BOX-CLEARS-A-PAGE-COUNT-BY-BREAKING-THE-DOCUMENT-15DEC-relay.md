# The three forms are 5, 5 and 9 pages over — not 3 — and the auto box clears a page count by breaking the document

**15 Dec 2026 · relay fixer slot (claim 16:22 IST) · STAGE A · `[page-count]` rows · engine in
tree `574f5e4b1eddaf85` · one record correction landed (`69ec5770d`), one arm measured and reverted**

## The numbers this run started on, from the tools

```
gverify.py --report : 244 verified | 13 pass every check offered | 222 fail at least one | 9 refused (page count)
                      on the engine in the tree (574f5e4b1eddaf85): google 244 of 244, libreoffice 244 of 244
                      refused (page count), both gates: google 9 of 244, libreoffice 5 of 244
gverify.py --matrix : LibreOffice 68 pass every check offered | Google Docs 13
pending.py          : PENDING (201) - 226 closeable, 5 blocked on a Google measurement, 22 with no verdict
round.py --phase    : fix
```

Both refusal counts above zero, so Stage A, and `[page-count]` the only row. **Every one of the
nine Google page-count rows is `skipped` in `ATTEMPTS.json` at 5 of 5** — the skip rule has
exhausted the class. The only page-count rows with an attempt left are the three LibreOffice-only
ones (`legal-indian-court-03` 2/3, `script-tamil-01` 2/3, `78_mixed_english_devanagari_line` 3/3),
and none of those can move the Google number that decides the stage. That is the state of Stage A
on this date, and it is why this run spent its engine time on a re-measurement rather than a new arm.

## 1. THE STORE WAS WRONG BY 2, 2 AND 6 PAGES — LANDED

`benchmarks/gverify/*.json` recorded:

    document                                  source   store
    041122-Account_Opening_Form                    9      12
    Account_Opening_Form_Fillable_filled           9      12
    Prakashan_Print_Fidelity_Handbook             10      12

Measured this run on the tree's own bytes, engine `574f5e4b1eddaf85`, **three times under three
unique suffixes** (`gpage.py` a3x, a3y, a3z; release `p2w-relay15dec-a3`; each render carrying its
own `docx_content_sha256`):

    041122-Account_Opening_Form                   14
    Account_Opening_Form_Fillable_filled          14
    Prakashan_Print_Fidelity_Handbook             19

The six other Google refusals were re-rendered the same way (release `p2w-relay15dec-a4`, suffix
a4x) and **every one still reads 2**, so exactly these three rows were wrong.

**How it got wrong.** A 13 Dec run corrected 14/14/19 *down* to 12/12/13, on the argument that
14/14/19 were "the numbers the box-charge variant renders (the arm reverted on 13 Dec)" and that
12/12/13 were HEAD's. A 15 Dec 03:47 run measured 14/14/19 again, twice, and could not settle it.
It is settled: on the current tree engine the numbers are 14/14/19, and `pagecount-fix.py` (which
the 13 Dec run used) was the instrument that wrote the wrong ones.

**Why it matters more than a digit.** Every page-count arm on these three documents has been
chosen against "12 vs 9", i.e. 3 pages of overrun. The overrun is **5, 5 and 9**. An arm scoped to
recover 3 pages was scoped to a quarter of `Prakashan`'s real deficit. Corrected with provenance
by `pagecount-fix.py`, committed as `69ec5770d`.

**The tool that wrote it was also broken.** `pagecount-fix.py` stamped every correction
`pages_measured_at = "2026-12-13"` — a literal, the day the tool was written — so the record that
exists to say *when* a number was verified said the wrong day for ever. It now takes
`--measured-at` and defaults to today. Same class of defect as the numbers themselves: a value
that does not describe the thing it is printed against.

## 2. THE ONE-SHEET AUTO BOX CLEARS THREE GOOGLE REFUSALS BY BREAKING THE THREE DOCUMENTS

Built as the default (`p2w.lineRule=auto` + `autoScope=single` + `autoBox=advance`), engine
`a524ad5e61de709c`, all 244 converted, six one-sheet refusals rendered through Google (release
`p2w-relay15dec-auto1`, suffix `aut1`):

| document | HEAD | arm |
|---|---:|---:|
| `300_prescription_rx` | 2 | **1** |
| `price-list-right-aligned-amounts` | 2 | **1** |
| `script-devanagari-heavy-08` | 2 | **1** |
| `330_cad_drawing_sheet` | 2 | 2 |
| `eq-matrix-05` | 2 | 2 |
| `itr-computation-with-slab-table` | 2 | 2 |

Google 9 refusals -> 6. It rewrites **210 of 244** `word/document.xml`. It is the arm the 12 Dec
full-corpus run measured at **15 documents worse**, `script-devanagari-heavy-08` share@5
**1.69 -> 93.21**.

**Those two results are one result, and that is the finding.** Two of the three refusals the arm
"clears" are `script-devanagari-heavy-08` and the script family, and it clears them by writing
`w:line="13"` with `w:lineRule="exact"` — a 0.65 pt line box under an 11 pt Devanagari run. Google
does not honour a box below the run's natural line, so it raises the box and the page gets shorter
only because the *text* is being crushed. A page count won that way is the refusal silenced, not
closed, and the pixel leg is the only thing in this pipeline that can see it. The gate did its job.

Reverted: **0 of 244** `word/document.xml` differ from HEAD; `regress.py --check` PASS.

## 3. ONE MEASUREMENT THAT CORRECTS A CONSTANT IN THE TREE

A sub-agent built a purpose-made probe and rendered it through Google (`Skia/PDF m161 Google Docs
Renderer`), measuring the pitch between consecutive paragraphs:

| L (twips) | declared pt (L/20) | drawn pt (Google) | ratio |
|---:|---:|---:|---:|
| 288 | 14.40 | 14.0684 | 0.9770 |
| 576 | 28.80 | 28.1367 | 0.9770 |
| 1152 | 57.60 | 56.2735 | 0.9770 |
| 1728 | 86.40 | 84.4101 | 0.9770 |
| 2304 | 115.20 | 112.5469 | 0.9770 |
| 2880 | 144.00 | 140.6836 | 0.9770 |

Flat at **0.977 x declared** over 14.4 to 144 pt for a paragraph that carries a run — and a
**floor** where the declared box is below the run's own natural line (24 pt run, L=288: 28.1367
drawn, ratio 1.9539). LibreOffice on the same declarations is 1.0000 throughout.

So **neither** constant in the tree is the law: `DocxWriter.java:8437` says 21.6 % and an earlier
run measured 2.29x. Both are artefacts of the document the constant was fitted on, not of the
declaration. The honest limit of the measurement: 0.977 was measured on paragraphs **with a run**,
and the engine's spacer is an **empty** paragraph with a 1 pt mark, which this pod could not put in
front of Google (the only writable public host was a `git push`, which the task forbade). So the
21.6 % figure remains unverified rather than refuted, and the arm at `:8437` should be re-derived
before another run trusts either number.

## What the next run should know

1. **The three forms are 5, 5 and 9 pages over, not 3.** Any arm aimed at them must find 5-9
   pages, not 3. The store now says so.
2. **The auto box is still not landable, and it is not a page-count fix even where it moves the
   count.** It clears a page count by crushing the type. Do not spend a run on it again.
3. **Stage A has no unskipped Google page-count row.** Nine of nine are at 5/5. The next run either
   re-opens one with `skip.py --reset` and a genuinely different approach, or works the three
   LibreOffice-only rows, which cannot move the Google number.
4. **`attempt.py` refuses a class that is `skipped` and refuses a row id it does not know.** The
   brief says to pass `page-count:<doc>`; `attempt.py --class` accepts only names in
   `benchmarks/DEFECT-CLASSES.md`, and `--force` does not bypass the skip check. This run recorded
   its attempt against `00_page_count` with `--force`. That mismatch between the brief's
   instruction and the tool is a defect and is not fixed here.
5. **The Google/LO gap on the three forms — 14/14/19 against 10/10/10 — is 4, 4 and 9 pages on the
   same bytes.** That is the largest unexplained renderer disagreement in the corpus and no arm
   has been aimed at it directly.

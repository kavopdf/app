# 29 Dec — two sub-agent answers, no engine attempt landed

Read-only investigations, two sub-agents this run. Neither changed the tree; the numbers below were
measured by them (arithmetic reproduced from bytes + font metrics; census over the tree's docx).

## 1. 413/414/415: the +15.8 pt is the declared hairline box, reproduced to 0.01 pt

Stored verdict detail (`benchmarks/gverify/<name>.json`, top-level `displacement`): out_runs dy
+9.82 pt (run 1) and +21.82 pt (run 2), size 11.0 Arial, runs_matched 2, n_out 2, budget 2,
every_run_out true, worst_over_tolerance 5.67.

| term | value |
|---|---|
| `w:pgMar w:top` (413 / 414 / 415) | 2030 / 5630 / 5230 tw = 101.50 / 281.50 / 261.50 pt |
| source first baseline | 102.0 / 282.0 / 262.0 |
| declared box `w:line="13"` exact | 0.6485 pt = `hairlinePt(11)` (`DocxWriter.java:6931`, `HAIRLINE_EM` :288) |
| Google's laid box at 11 pt (Liberation Sans hhea) | 12.649 pt = 1.14990 em |
| Google's baseline inside it | 10.318 pt from box top (0.81571) |
| line 1 | 101.50 + 10.318 = 111.818 vs 102.0 → **+9.82** |
| line 2 pitch | 787 tw (39.35) + 12.649 = 52.0 vs the page's 40.0 → **+12.00** → +21.82 |

The top margin and `w:before` are each right FOR a 0.6485 pt box. The one wrong term is the declared
box: it sits below Google's 1.15 em floor, so Google lays 1.15 em. The general fix is two coupled
edits (raise the box, pay Δ out of `w:before`; and pay 0.8Δ out of `w:pgMar/@w:top` for a first
paragraph whose `w:before="0"`, which `foldTopGapIntoMargin` (`DocxWriter.java:4013`) never folds).

**Blast radius** (census in `FINDINGS/29DEC-18DIS-SHAPE-A-CENSUS-44-DOCS-29DEC-agent.md`): the shape
(first `w:p` with `w:before="0"`, `w:lineRule="exact"`, `1 < w:line <= 15` tw, `w:top > 0`) is **44
documents**; 42 of the 44 already fail 18_displacement; these three are the only ones failing only
18. The wider construct (any hairline-exact text paragraph) is 99 of 244 documents, 8244 paragraphs,
median flow shortening 272 pt - the page-count-refusal population.

**Already refuted in the general form**: attempt 7 (22 Dec), attempts 8/9 (`linebox.py` tier-2: 415
measured 41/42 -> 42/42 in Google, but LO lost a check on 29 documents), attempt 54 (29 Dec: 3 clean
gained, 1 Google check lost, 2 LO lost, regress refused). Verdict: not worth another general attempt.

## 2. The two remaining .txt failures are model-side, not TxtWriter

- `eq-inline-01`: 19 lost tokens / 27 missing characters are three whole drawn lines (`= u2`,
  `+ 2as, which is`, `m/k, so a sti\x1ber`) dropped by `PdfToWord`'s row-mate claim (a claimed mate is
  only attached by `addRowMates()`, which never runs for an owner that continued the paragraph above).
  The 24 Dec mate-attach arm recovered all 19 tokens (t01 92.3 -> 100) but failed `t04_structure`
  (33 -> 36 lines against a segment ceiling of 34 = 23 segs x 1.5) and the docx ratchet
  (w:drawing 16 vs mark 15); reverted. Current tree: t04 = 32 lines vs ceiling 34, so a mate attach
  (+3 lines) would fail t04 again unless `toLines`' fragmentation is fixed with it.
- `Prakashan_Print_Fidelity_Handbook`: t01 98.58, 57 of 4001 source words lost; character deficit is
  the 12 characters (`4`x4, `E`x2, `7`x2, `H`, `I`, `1`, `.`) that are CID codes of glyphs whose
  /ToUnicode is partial, printed as characters by the source census. Recovering the true characters
  from the font's own cmap (measured) makes t07 and t12 fail as well: 8 passed, down from 10. The
  .txt is not missing text; the cap at `verify_txt.py:2874` needs a zero character deficit to forgive
  the boundary disagreements, and the deficit is a source-side decode artefact.

# Agent 18dA-01 — the 18_displacement census, and the 46-vs-111 discrepancy

**30 Nov 2026, deployed 01:56, reported 02:20.** This is the sub-agent's return, written down under its
own id so the next run can find it. Its brief: root-cause `18_displacement` across the whole class, name
the construct worth the most documents, the engine site, and the smallest change.

## 1. The population is 111, not 46 — and the brief's shape table is the docx side

Two stores give two numbers and they must not be mixed:

| source | documents failing `18_displacement` | population |
|---|---:|---|
| `benchmarks/gverify/*.json` (Google, engine `f4ce54f2`) | **111** | 206 scored |
| `tools/p2w-bench/RESULTS.jsonl` / the 24 Nov docx class | 102 | 190 |
| the shape table quoted in the brief | ~46 | 214 |

The brief's ~46 is the docx-side table. **The live Google store says 111**, and the shape structure
reproduces exactly on it: 26 fail `18_displacement` alone, 12 also `59_shape_anchor`, 8 also
`60_text_column_right_edge`, 3 `27_text_off_page`, 3 `53_embedded_faces`.

Magnitude on the failing 111: median |med_dy| **3.0 pt**, p90 25.9, worst 650. The 95 passing
documents: median |med_dy| 0.7, worst 5.0. So the class is genuinely out, not a tolerance artefact.

## 2. Three constructs, counted over every emitted `word/document.xml`

| construct | in the 111 failing | in the 103 passing |
|---|---:|---:|
| `w:before > 0` on the first paragraph after a page break | 16 (14.4 %) | 4 (3.9 %) |
| a table spacer with a positive `w:before` (spent) | 91 (82.0 %) | 34 (33.0 %) |
| `w:trHeight … hRule="atLeast"` | 95 (85.6 %) | 34 (33.0 %) |

## 3. Two of those three were measured by this run and did not behave as the census predicted

- **The spacer** (`SPACER_SPEND_FRAC`, `DocxWriter.java:58`) — the agent proposed 0.70 → 1.00 on the
  arithmetic that `before + line` is unchanged and only Google's 21.6 % draw moves. **It is already
  refuted in the repo**: the constant's own comment at `:6170-6178` records that spending the whole gap
  overshot `mobile-bill` by 4.7 pt and `electricity-bill` by 5.9 pt, and 70 % is the measured point
  where both come out clean. Do not raise it without those two documents in the test set.
- **`hRule="atLeast"`** — measured this run on `303_discharge_summary`: `atLeast` → `exact` changes
  **nothing**, the check's numbers are byte-identical. It is the declared `val` that is read, 15 twips
  long. See `18_displacement-ATLEAST-ROW-DRAWS-15-TWIPS-LONG-TWO-CLEAN-ONE-WRECKED-0230-fixer.md`.

## 4. What the agent could not do, and why that matters

No Google credentials in its sandbox: every Google number above is a **stored** per-document record from
`benchmarks/gverify/`, not a fresh render. Its own before/after on the LibreOffice proxy never ran. A
Google measurement is a parent-run operation — `probe-docx.sh`, 15 s a document. **An agent brief must
not ask for one.**

## 5. Its three open questions, answered by the run that followed

- *Which store sizes this class?* The Google store (111). `RANKING.csv` is the docx side.
- *Is `regress.py` meant to block a Google-only change?* Moot — `regress.py --check` **PASSES at HEAD**
  on engine `94a1bbbf417eb7d0`. The gate is not what refuses a docx change; the evidence is.
- *Should `p2w.spacerSpend` default to 1.00?* **No.** See 3.

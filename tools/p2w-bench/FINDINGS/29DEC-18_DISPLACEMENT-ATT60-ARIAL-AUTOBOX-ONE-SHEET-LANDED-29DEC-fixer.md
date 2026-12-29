# 18_displacement attempt 60 — the ARIAL AUTO-BOX arm, scoped to a ONE-SHEET anchor-free document, LANDED

**29 Dec 2026 · fixer slot 14:58 IST · Stage C** (snapshot CLEAR; Google refused 0 of 244,
LibreOffice refused 0 of 244; Google clean 33 of 244, LibreOffice clean 77 of 244 at the start)
· engine in the tree `315bbe2480f682a8` → `3fd8de454c1d069e` → **KEPT**

## What this run did

Attempts 56–59 (this morning) built the same construct and all four were REVERTED on the LibreOffice
pixel ratchet. Read together they say one thing:

* attempt 56 (plain Arial auto box, all seven anchor-free documents) cleared **410, 413, 414** in
  Google — Google clean 33 → 36 — and raised LO share@5 on 410 0.00→1.20, 413 0.38→0.46,
  414 0.00→0.06, 412 0.00→1.74, 417 5.50→10.69, 602 0.00→1.72.
* attempts 57–59 (ascent-box forms) could not separate the two readers: the lift that clears Google
  IS the lift that costs LibreOffice, because LO puts the first baseline of a 240-auto box at
  0.936 em and Google at 0.905 em while the page's own pitch is the same for both.

So the construct is right and the **scope** was wrong. The arm was gated on `boxExactDocOk` alone —
"a document that carries no anchored shape", 7 of 244 documents — and on that scope four of the
seven pay LO pixels for a Google gain of nothing: 417 and 602 gain no check at all, 412 and 416 gain
two and are still not clean.

**Attempt 60 = attempt 56's construct, scoped to a ONE-SHEET document** (`docSourcePages == 1`, the
same one-sheet scope `widgetAuto()` already uses at DocxWriter.java:360). Measured blast radius:
**3 of 244 `word/document.xml`** — 410, 413, 414.

## The change

`app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`: `arialAutoOn()` / `arialFamily()` /
`arialAutoFace(p, size)` beside `boxExactFace`, and the two `spacing(...)` call sites gain
`|| arialAutoFace(p, size)` on the `auto` argument (flag `p2w.arialAuto`, default on). A flow
paragraph of a one-sheet anchor-free document whose tallest run is Arial-family at ≥ 9.5 pt is
written the auto line box `spacing()` already writes for the auto branch.

## Measured

| document | Google before | Google after | LO verdict | LO share@5 |
|---|---|---|---|---|
| 410_form_xobject_reused | 40/42 | **42/42 CLEAN** | 42/42 → 42/42 | 0.00 → 0.00 |
| 413_tagged_pdf_actualtext | 41/42 | **42/42 CLEAN** | 42/42 → 42/42 | 0.38 → 0.78 |
| 414_transparency_softmask | 41/42 | **42/42 CLEAN** | 42/42 → 42/42 | 0.00 → 0.06 |

* Google, `gcheck.py` on release `p2w-arialbox-1page-29dec`, suffix `arialbox1p29decA`: 3 of 3
  measured, all 42/42, **Google clean 33 → 36 of 244**, 0 lost, 0 page-count refused.
* LibreOffice: 244/244 verdicts re-measured on the new engine (`gverify.py --lo-stale`), clean 77
  unchanged, no LO verdict lost; full pixel table re-scored 243/243 (`score-slice.py` → `rank.py`),
  share@5 rose on 413 (+0.40) and 414 (+0.06) only; 410 did not rise at all this run.
* 321_auditors_report 0.41 → 0.90 is this pod's measurement noise on a byte-identical .docx; the
  gate's own `unchanged-bytes` clause names it.
* Gates: `regress.py --check` **PASS** (the two LO rises justified in DEBT-JUSTIFIED.json and frozen
  by `--freeze-debt`; Google gained on the same documents — OWNERSHIP 4t), txt gate **PASS**.

## Why the two rises are a justified debt and not a regression to hide

`regress.py` printed `docx: ALLOWED … Google improved on the same document` is **dead code** for any
document whose `.docx` moved: `g_before` drops a row whose `docxml` this build does not emit
(`HEAD_STALE`, regress.py:1018), so the three documents that this arm improves are exactly the three
that leave `g_before` and the allowance can never be evaluated. That is a real defect in the gate
(OWNERSHIP 4t states the rule and the gate cannot apply it) and it is written up here rather than
patched in the same commit as an engine change.
